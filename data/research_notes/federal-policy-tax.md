# Federal Policy and Tax Credits in the US Energy Market

*Current as of 2026-11-01. Method note: the session's shared WebSearch budget ran out on the first batch and refilled only briefly, so most of these notes rest on direct fetches of primary documents (OBBBA enrolled text, IRS notices, Federal Register and govinfo PDFs, the D.C. Circuit opinion) plus publisher feeds and articles (Norton Rose Fulbright, Crux, Rhodium, Canary, Utility Dive, Heatmap, pv magazine, POWER, RTO Insider). Tags: "[search summary only]" = seen in a web-search summary, not read at source. "[via sibling]" = figure taken from another note in this folder because my tools could not open the primary (EIA returns 403). "[my arithmetic]" = computed here. Blocked or unreadable: EIA, USITC, JCT, SEIA, S&P Global, Sierra Club PDFs, michigan.gov, doi.gov. Semantic Scholar returned 429. Some Heatmap pieces sit behind a subscription prompt, so a reader may need an account to reopen them. Research limits are listed under Gaps in each section.*

## How does this actually work, step by step, including a worked numeric example where one helps?

### Takeaway
A project's federal treatment is set by a handful of dated gates: technology, begin-construction date, placed-in-service date, three foreign-entity tests, then monetization at about 91 to 93 cents on the dollar. Layered on top are trade duties paid by the importer of record, permit choke points the executive controls, and two non-tax federal levers (DOE 202(c) orders and DOE loans). For wind and solar the key lines are July 4, 2026 (begin construction) and December 31, 2027 (placed in service). Storage, nuclear and geothermal keep credits into the 2030s but face stricter supply-chain tests.

### Cited Findings

#### Credit matrix (statute plus latest rate data)

| Credit | Latest value | OBBBA change | Cut-off | Foreign-entity exposure |
|---|---|---|---|---|
| §45Y PTC | 2026: 0.6¢/kWh base, 3.1¢/kWh alternative; inflation factor 2.0570 — [91 FR, Sept. 4, 2026](https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf) | Wind and solar terminated if placed in service after Dec. 31, 2027, for facilities beginning construction after July 4, 2026 — [OBBBA §70512(a), (l)(4)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) | Other tech: "applicable year" is 2032; phase-out 100% for 2033 starts, then 75%, 50%, 0% — [26 USC 45Y(d)](https://www.law.cornell.edu/uscode/text/26/45Y) | Ownership, effective control, material assistance — [§70512(b)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| §48E ITC | 30% of eligible basis with prevailing wage and apprenticeship, up to 70% with adders — [Crux](https://www.cruxclimate.com/blog/understanding-basis-risk-what-tax-credit-buyers-and-investors-need-to-know) | Same wind and solar termination; storage expressly carved out — [§70513(a)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) | Follows 45Y schedule for non-wind/solar — [Crux](https://www.cruxclimate.com/blog/tech-neutral-tax-credits) | All three tests, plus 100% recapture if a payment to a specified foreign entity occurs within 10 years of service, for credits allowed in tax years beginning more than 2 years after enactment — [§70513](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| §45X manufacturing | Examples: $3/kg polysilicon, $12/m² wafers, 7¢/W modules — [Crux](https://www.cruxclimate.com/blog/45x-tax-credit) | Wind components end after 2027; critical minerals phase 75/50/25/0% for 2031/32/33/34+; met coal ends after 2029; integrated components need 65% US-origin primary components — [§70514](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) | Solar, battery, inverter: 75% in 2030, 50% in 2031, 25% in 2032 — [Crux](https://www.cruxclimate.com/blog/45x-tax-credit) | All three tests, for taxable years beginning after July 4, 2025 — [§70514(c)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| §45Q carbon capture | $85/t and $180/t for direct air capture with wage rules — [Crux](https://www.cruxclimate.com/blog/treasury-expands-the-ss45q-safe-harbor-for-carbon-capture); base $17 and $36, indexed from 2027 on a 2025 base — [§70522(b)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) | Parity across storage, EOR and utilization for equipment placed in service after enactment — [§70522(d)(2)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) | No OBBBA change to the 45Q construction deadline appears in §70522; Crux says it was "extended", which I could not find in the text | Taxpayer status only (SFE and FIE without the effective-control limb) — [§70522(a)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| §45V hydrogen | $0.60/kg times applicable percentage, before the wage multiplier — [26 USC 45V](https://www.law.cornell.edu/uscode/text/26/45V) | Construction deadline moved from 2033 to Jan. 1, 2028 — [§70511](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) | Construction must begin before Jan. 1, 2028 | None added in §70511 text |
| §45Z clean fuel | Up to $1.00/gal — [Crux](https://www.cruxclimate.com/blog/ss45z-clean-fuel-production-credits-what-tax-credit-buyers-need-to-know); baseline 50 kg CO2e/mmBTU — [Notice 2026-53](https://www.irs.gov/pub/irs-drop/n-26-53.pdf) | Extended to Dec. 31, 2029; US, Mexico or Canada feedstock only after 2025; no negative rates except manure; indirect land use excluded; SAF special rate gone for fuel produced after 2025 — [§70521](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) | Fuel sold by Dec. 31, 2029 | SFE now; FIE for tax years beginning after July 4, 2027, "without regard to clause (i)(II)"; no material assistance — [§70521(k)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| §45U existing nuclear | Not extracted | SFE now, FIE two years later (without effective-control limb) — [§70510](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) | Not re-read | Same |
| Retail and buildings | n/a | 25E ended Sept. 30, 2025; 25D for expenditures after Dec. 31, 2025; 30C and 45L ended June 30, 2026; 179D for construction beginning after June 30, 2026 — [§§70501-70508](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) | Ended | n/a |

#### The begin-construction path for wind and solar, step by step
1. **Classify.** An "applicable facility" is one using wind or solar to produce electricity; storage placed in service at such a facility is not caught — [§70513(a)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
2. **Find the deadline.** Credit termination applies to facilities beginning construction "after July 4, 2026"; the notice's working test is "before July 5, 2026". That resolves the July 3/4/5 confusion in secondary sources — [Notice 2025-42 §§1, 3.02](https://www.irs.gov/pub/irs-drop/n-25-42.pdf).
3. **Pick the method.** Physical work of a significant nature. The test "focuses on the nature of the work performed, not the amount or the cost", and has "no fixed minimum amount". Off-site manufacturing of components, racks, inverters and transformers can count, if under a binding written contract entered before manufacture. On-site examples: for wind, starting excavation for the foundation, setting anchor bolts or pouring concrete pads; for solar, installing racks. Preliminary activities do not count, even if capitalized — [Notice 2025-42 §§3.02-3.04](https://www.irs.gov/pub/irs-drop/n-25-42.pdf).
4. **The five percent safe harbor is gone for most projects.** It survives only for low output solar, "not greater than 1.5 megawatt (MW) (as measured in alternating current)" — [Notice 2025-42 §6](https://www.irs.gov/pub/irs-drop/n-25-42.pdf).
5. **Grandfathering.** The notice applies only to facilities that did not begin construction, under prior guidance, before Sept. 2, 2025 — [Notice 2025-42 §7](https://www.irs.gov/pub/irs-drop/n-25-42.pdf).
6. **Continuity.** The Continuity Safe Harbor is met if the facility is in service by the end of a calendar year no more than four calendar years after the year construction began, so a 2026 start has to the end of 2030 and a 2025 start to the end of 2029. Excusable-disruption rules do not extend the safe harbor — [Notice 2025-42 §4.04](https://www.irs.gov/pub/irs-drop/n-25-42.pdf); [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion).
7. **Separate clock for foreign-entity rules.** Beginning of construction for FEOC is set under Notices 2013-29 and 2018-59 "as in effect on January 1, 2025" — [§7701(a)(51)(J)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). Notice 2025-42 is expressly inapplicable to the material assistance rules — [Notice 2026-15, fn. 14](https://www.irs.gov/pub/irs-drop/n-26-15.pdf).

#### The foreign-entity (FEOC/PFE) test, step by step
1. **Taxpayer status.** A prohibited foreign entity is a specified foreign entity (SFE) or foreign-influenced entity (FIE). Status is tested on the last day of the taxable year — [§7701(a)(51)(A)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
2. **FIE triggers.** An SFE can directly appoint a covered officer, a single SFE owns at least 25%, SFEs together own at least 40%, or at least 15% of the entity's debt was issued to SFEs — [§7701(a)(51)(D)(i)(I)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
3. **Effective control.** A prior-year payment to an SFE under an arrangement giving it effective control. Until guidance issues, that means an "unrestricted contractual right" to set production quantity or timing, choose the output's buyer, restrict data or site access, or exclusively operate or maintain. IP licences trigger it through rights such as royalties beyond year 10, or failure to hand over the know-how needed to produce without the licensor — [§7701(a)(51)(D)(ii)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
4. **Public-company rule.** Entities regularly traded on qualifying exchanges, or 80%-owned by one, get a narrower FIE ownership test, not an exemption. The 25% and 40% limits count only SFEs that must report their holding under SEC Rule 13d-3, one SFE with authority to appoint a covered officer is enough, and the debt limit is 15% of publicly traded debt — [26 USC 7701(a)(51)(E)(iii)](https://www.law.cornell.edu/uscode/text/26/7701), read 2026-12-28. Corrected 2026-12-28: this note first said the tests do not apply.
5. **Material assistance cost ratio (MACR).** (Total Direct Costs − PFE Total Direct Costs) ÷ Total Direct Costs, computed separately per facility — [Notice 2026-15 §3.01](https://www.irs.gov/pub/irs-drop/n-26-15.pdf). Below the threshold, the credit is fully disallowed; "partial eligibility is not available" — [JD Supra summary](https://www.jdsupra.com/legalnews/irs-issues-new-guidance-on-foreign-4607541/).

| MACR must be at least | 2026 | 2027 | 2028 | 2029 | Later |
|---|---|---|---|---|---|
| Qualified facility (by construction start) | 40% | 45% | 50% | 55% | 60% |
| Energy storage (by construction start) | 55% | 60% | 65% | 70% | 75% |
| Solar components (by year sold) | 50% | 60% | 70% | 80% | 85% |
| Wind components (by year sold) | 85% | 90% | n/a | n/a | n/a |
| Inverters (by year sold) | 50% | 55% | 60% | 65% | 70% |

Source for the table: [§7701(a)(52)(B)-(C)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).

6. **Interim safe harbors.** Identification (use the 2023-2025 domestic content tables to define the product list), Cost Percentage (use assigned percentages, the listed items being "exclusive and exhaustive") and Certification (supplier statement in lieu of cost data) — [Notice 2026-15 §4](https://www.irs.gov/pub/irs-drop/n-26-15.pdf). Certifications are signed under penalties of perjury and kept at least 6 years — [§7701(a)(52)(D)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
7. **Reliance window.** Section 3 and 5.01 guidance can be used for construction starting on or before 60 days after proposed regulations publish; section 4 safe harbors on or before 60 days after new tables publish — [Notice 2026-15 §8.01](https://www.irs.gov/pub/irs-drop/n-26-15.pdf).
8. **Enforcement.** Six-year assessment period for MACR errors, and a 1% (not 10%) substantial-understatement threshold for MACR-driven disallowance — [Notice 2026-15 §2.03](https://www.irs.gov/pub/irs-drop/n-26-15.pdf); [§70512(i)-(j)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). Credits may not be transferred to an SFE — [§6418(g)(5)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).

#### Monetization
- Three routes: direct transfer, tax equity (including hybrids that sell credits to a third party), and preferred equity — [Crux, BESS](https://www.cruxclimate.com/blog/battery-energy-storage-system-tax-credits); [Crux, H1 2026](https://www.cruxclimate.com/blog/takeaways-from-clean-energy-finance-h12026).
- Transfers need facility-level IRS registration, cannot be elected retroactively on an amended return, and can go to multiple transferees — [Crux on 45Z proposal](https://www.cruxclimate.com/blog/new-proposed-45z-regulations).
- If eligible basis is overstated, the IRS can claw back from the buyer — [Crux](https://www.cruxclimate.com/blog/understanding-basis-risk-what-tax-credit-buyers-and-investors-need-to-know). 45Q recapture liability generally follows the credit to the buyer — [Crux](https://www.cruxclimate.com/blog/ss45q-carbon-capture-tax-credits-what-tax-credit-buyers-need-to-know-2026).
- Market practice now: no-fault indemnities in 94% of deals, change-in-law clauses in 55%, and 71% of capped deals set the cap above 100% of purchase price — [Crux, Aug. 2026](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026). Insurance generally excludes PFE risk, and a growing share of policies price at 5%+ — [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers).

#### Trade stack, by legal tool
- **AD/CVD:** company- or country-specific rates set by Commerce after an ITC injury finding. A final Commerce determination still needs an affirmative ITC determination before orders issue — [India CVD final](https://www.govinfo.gov/content/pkg/FR-2026-09-16/pdf/2026-18947.pdf).
- **Section 232:** national-security action by proclamation. Plans can include negotiation, with other action if no agreement within 180 days — [Proclamation 11074 ¶14](https://www.govinfo.gov/content/pkg/FR-2026-10-28/pdf/2026-22049.pdf).
- **Section 301:** country-based, indefinite. The July 24, 2026 forced-labor tariffs of 10% or 12.5% exclude goods subject to Section 232, USMCA-qualifying goods and critical minerals — [Crane](https://www.craneww.com/knowledge-center/trade-advisory-notices/new-section-301-forced-labor-tariffs-take-effect-as-section-122-duties-expire/); [Wipfli](https://www.wipfli.com/insights/articles/tariff-update-new-section-301-tariffs-section-232-and-more).
- **Who is liable:** the importer of record named in the contract, which can be the developer, contractor or supplier — [NRF, Solar Stockpiling](https://www.projectfinance.law/publications/solar-stockpiling). Lenders treat a 1% to 2% capex hit as contingency, beyond that sponsor support or letters of credit — [NRF](https://www.projectfinance.law/publications/a-market-in-motion).

#### DOE 202(c), step by step
- Authority: FPA §202(c), 16 USC 824a(c), lets the Secretary direct operation during war or an "emergency". A 2015 amendment added override of environmental limits with 90-day renewal limits — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log).
- Use before 2025: 20 events from 2000 through June 2025, 11 weather-related, per CRS — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log).
- New pattern: DOE orders a retiring unit to stay available for 90 days, then reissues. Costs flow to FERC cost-allocation proceedings — [D.C. Circuit opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf).
- Court test now: "The plain meaning of the text limits section 202(c) emergency authority to address an identified risk of a substantial energy supply shortfall that calls for immediate action." Long-term adequacy risks "generally do not necessitate immediate action by DOE" — [Michigan v. DOE](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf).

#### Federal permitting choke points
- Federal touch points reach private-land projects: ESA, Clean Water Act 404, NHPA 106, NEPA via federal funding or crossings, and FAA obstruction review with a Pentagon check for tall structures — [Crux](https://www.cruxclimate.com/blog/federal-permitting-clean-energy-projects); [Heatmap](https://heatmap.news/plus/the-fight/spotlight/trump-wind-farms-permitting-american-clean-power).
- NEPA baseline: *Seven County* (May 29, 2025) gives agencies substantial deference, and CEQ removed all its NEPA regulations effective Jan. 8, 2026 — [opinion via sibling](https://www.law.cornell.edu/supremecourt/text/23-975); [91 FR 618 via sibling](https://www.govinfo.gov/content/pkg/FR-2026-01-08/html/2026-00178.htm).
- Interior's "capacity density" metric is nameplate times capacity factor divided by project acres, which disfavors wind and solar — [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/5/wind-and-solar-energy-developers-should-review-preliminary-ruling-blocking-restrictions/).

#### DOE loans (LPO, now Office of Energy Dominance Financing)
- Two products: direct loans from the Federal Financing Bank with a 100% DOE guarantee, or partial guarantees up to 90%. Direct loans cap at 80% of eligible costs, in practice 40-60%, and typically $500M or more — [Mayer Brown, Aug. 4, 2026](https://www.mayerbrown.com/en/insights/publications/2026/08/does-office-of-energy-dominance-financing-what-energy-critical-minerals-developers-need-to-know).
- Pricing: Treasury curve at each disbursement plus 0.375% plus a risk-based charge. Tenor up to 30 years. Tax credits are allowed; other federal grants or loans are not — [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/08/does-office-of-energy-dominance-financing-what-energy-critical-minerals-developers-need-to-know).
- Section 1706 (the Energy Dominance Financing program) needs no innovation or emissions test. It got $1B of credit subsidy to support up to $250B of loans through Sept. 30, 2028 — [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/08/does-office-of-energy-dominance-financing-what-energy-critical-minerals-developers-need-to-know).
- Steps: conditional commitment, then satisfaction of "technical, legal, environmental, and financial conditions", then financial close — [POWER, Oct. 2026](https://www.powermag.com/vistra-in-line-for-doe-loan-package-to-uprate-nuclear-plants-in-ohio-and-pennsylvania/).

#### Worked example 1: which rules apply to which project

| Project | Construction start | Placed-in-service limit | MACR test? | Method |
|---|---|---|---|---|
| A: solar | Oct. 2025, physical work | End-2029 continuity safe harbor | No (began before 2026) | Physical work |
| B: solar, 100 MW | June 30, 2026, physical work | End-2030 | Yes, 40% | Physical work; 5% unavailable |
| C: solar | Aug. 2026 | Dec. 31, 2027 hard stop | Yes, 40% | Must be in service by end-2027 |
| D: 1.2 MW solar | Mar. 2026, 5% spend | End-2030 | Yes, 40% | Low output 5% allowed |
| E: storage, 2026 start | Any 2026 date | Follows general phase-out | Yes, 55% | No wind/solar termination |

Basis: [Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf); [§70513](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm); [§7701(a)(52)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). Illustrative projects are mine.

#### Worked example 2: value and monetization of a 100 MW solar project (illustrative)
- Assume $150M eligible basis. Crux's "$10-14M" for a 6-10% cost hit on a typical 100 MW project implies about $140-167M — [Crux](https://www.cruxclimate.com/blog/federal-permitting-clean-energy-projects) [my arithmetic].
- ITC at 30%: $45.0M. Sold at the H1 2026 average of $0.913: $41.1M cash. Buyer's gross gain is $3.9M, or 9.5% on money out. A non-PFE legacy credit at +1.5¢ would add $675,000 — price inputs from [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers) [my arithmetic].
- PTC alternative at an assumed 25% capacity factor: 219,000 MWh × $31/MWh = $6.79M a year in 2026 dollars, 10 years. Discounted flat at 8%, about $45.6M, so close to the ITC on these assumptions before indexation — rate from [91 FR](https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf) [my arithmetic]. Developers model both because the election cannot be changed — [Crux](https://www.cruxclimate.com/blog/tech-neutral-tax-credits).
- Wage rules matter: without them the same project earns 0.6¢, not 3.1¢, per kWh — [91 FR](https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf).

#### Worked example 3: MACR
- IRS example: $3,000 Total Direct Costs ($2,400 modules, $600 tracker and inverter), $1,080 PFE. ($3,000 − $1,080) ÷ $3,000 = 64%, above 40%, so eligible — [Notice 2026-15 §4.04(4)](https://www.irs.gov/pub/irs-drop/n-26-15.pdf).
- At $1,900 of PFE cost the ratio is 36.7% and the whole credit is lost: on example 2's numbers a $45M swing from a change in supplier mix [my arithmetic].
- The same 64% would pass storage thresholds for 2026 and 2027 starts but fail from 2028 (65%) — [§7701(a)(52)(B)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) [my arithmetic].

#### Worked example 4: Section 232 minimum import price (illustrative)
- Minimums: $21/kg polysilicon, $100/kg ingots or wafers, 22¢/W cells, 38¢/W modules, plus 15% on derivatives, from Dec. 4, 2026 — [NRF](https://www.projectfinance.law/publications/polysilicon-tariffs).
- Assume an imported module entered at 25¢/W with paperwork (assumption, not a market quote). Specific duty is the 13¢/W gap; 15% ad valorem on 25¢ is 3.75¢/W if entered value is the base (my reading). Landed about 41.75¢/W before any AD/CVD. On a 100 MW-dc buy, 16.75¢/W is $16.75M [my arithmetic].
- Without paperwork the specific duty equals the full minimum price, and materially inaccurate paperwork can bring a permanent import ban on the importer and affiliates — [EY](https://taxnews.ey.com/news/2026-1695).
- For scale, First Solar's recent US bookings averaged about 36¢/W — [pv magazine, Oct. 30, 2026](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/).

#### Worked example 5: a 202(c) renewal
- Campbell's reported run-rate of $642,000 a day means about $57.8M per 90-day order — [Earthjustice, Sept. 11, 2026](https://earthjustice.org/press/2026/trump-administration-loses-first-court-case-challenging-doe-orders-for-coal-plants) [my arithmetic]. That is an advocate's reading of company filings.

### Inferences
- The July 4 date ended a race and opened a five-year execution queue. The live constraints are now continuity evidence, MACR compliance on 2026 starts, and interconnection.
- Project B is the hardest profile in the market: it needed Notice 2025-42 physical work to beat July 4, and also carries MACR because it started after 2025. A 2025 start avoids MACR entirely, which is why 2025-vintage construction positions likely carry a premium.
- The MACR cliff turns supply-chain paperwork into binary credit risk, which explains why insurers treat PFE as total-loss exposure and pricing moves on it more than on seller rating.
- Because EDF cannot combine with other federal loans or grants but can combine with tax credits, tax credits and EDF debt are complements for utilities.

### Gaps
- I did not extract the battery-component and critical-mineral MACR schedules, or the full 45X rate table.
- The 5-year MACRS change (§70509 strikes one subclause of §168(e)(3)(B)(vi)) was read in the statute, but I did not confirm what remains for 45Y/48E property.
- The §48E lease restriction refers to §25D(d)(1) and (4) property; my understanding is that means solar water heating and small wind, not rooftop PV, but I did not re-read §25D — [§70513(c)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
- NRF describes the minimum-price gap against "first arm's-length sale price"; EY describes it against "entered value". I did not read the proclamation annex, so the base is unconfirmed.
- Direct-pay (§6417) volumes were not found.

## Who are the players, what are their incentives, and who pays whom?

### Takeaway
Taxpayers fund credits through forgone revenue, and corporate buyers capture a discount of 7 to 9 cents on the dollar in exchange for bearing tax risk. Utility and regional ratepayers fund 202(c) orders through FERC-approved allocations, US importers fund tariffs at the border, and the Treasury funds offshore lease buyouts and low-cost EDF debt. The sharpest conflicts sit between the White House and Interior on one side and developers, states and courts on the other.

### Cited Findings

#### Players and incentives

| Player | Incentive | Latest marker |
|---|---|---|
| Treasury and IRS | Implement OBBBA; EO 14315 pressed for tighter construction rules — [Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf) | PFE ownership and effective-control guidance outstanding — [Crux](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026) |
| White House, Interior, Pentagon | Favor dispatchable power; use permits and national security against wind | Secretary found wind "unreliable and intermittent" — [Proclamation 11074](https://www.govinfo.gov/content/pkg/FR-2026-10-28/pdf/2026-22049.pdf) |
| DOE | Keep plants open; finance gas, nuclear, grid | Says coal support saves about $50B — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us) |
| Commerce and USTR | Rebuild supply chains, raise trade leverage | Partner can get adjustments by matching a minimum price — [NRF](https://www.projectfinance.law/publications/polysilicon-tariffs) |
| FCC | Covered-list authority over foreign inverters | Revised definition to include wired links — [NRF](https://www.projectfinance.law/publications/updated-foreign-inverter-ban) |
| Developers | Lock credits, clear FEOC, get contractors | Returns now "low double digits" — [NRF](https://www.projectfinance.law/publications/a-market-in-motion) |
| Corporate tax buyers | Buy tax at a discount, avoid PFE | About $280B annual liability, $45-60B absorption — [Crux](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026) |
| Banks and tax equity | Yield, but cautious on §48E | Active consideration of 45Y/48E rose from 10% to 27%; about 70% selective — [Crux](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026) |
| Preferred equity | Higher risk appetite, less ownership exposure to PFE | $3.0B in 2025 to about $7.4B in 2026 — [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers) |
| Insurers | Wait for guidance | "Chicken-and-egg problem" on PFE opinions — Gary Blitz, [Crux](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026) |
| Domestic manufacturers | Tariff shelter plus 45X | First Solar: 58% gross margin in Q3 — [pv magazine](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/) |
| Importers and foreign suppliers | Find non-covered origins | Ethiopia circumvention inquiry opened July 17 — [pv magazine](https://pv-magazine-usa.com/2026/10/29/us-customs-releases-toyos-ethiopian-cells-as-duty-probe-continues/) |
| Utilities | Rate base, recover forced-run cost | NIPSCO seeks $38M; Schahfer repair and operation could top $1B through 2027 — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/); [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map) |
| States and AGs | Protect planning authority and bills | Michigan, Illinois, Minnesota won *Michigan v. DOE* — [opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf) |
| Courts | Check agencies, post-*Loper Bright* | Independent reading of authority — [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid) |
| Senate negotiators | Trade certainty for streamlining | Text Sept. 30 from EPW and ENR leaders — [Crux](https://www.cruxclimate.com/blog/bipartisan-american-affordability-and-jobs-act-what-the-bill-would-change-for-clean-energy-permitting) |

#### Who pays whom
- **Taxpayers to credit users:** Crux forecasts total monetization approaching $70B in 2026, up from $63B in 2025 — [Crux](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026). Supply stays above $75B a year through 2030, with storage and 45X nearly two-thirds of it by then — [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers).
- **Corporate buyers to developers:** transfers tracking $47.5-49.0B in 2026 against $42.0B in 2025 — [Crux](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026). At about 92¢, that is about $3.8B a year of discount kept by buyers and intermediaries [my arithmetic].
- **Lenders:** full-year lending exceeds $142B; bridge lending hit $12B in H1 — [Crux](https://www.cruxclimate.com/blog/takeaways-from-clean-energy-finance-h12026).
- **Importers to Customs, then to project budgets:** "Equipment suppliers are not stepping up and taking big tariff risk, nor are the developers, nor are the electricity offtakers" — risk goes into returns and capital cost — Kevin Smith, [NRF](https://www.projectfinance.law/publications/a-market-in-motion).
- **Ratepayers to retained plants:** MISO stakeholders report costs "seeking to be recovered from consumers across the northern portion of MISO's footprint" — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/). A generic PJM framework allocates 202(c) costs regionwide — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log). Kentucky interests are in court over paying for Eddystone — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map).
- **Treasury to lessees:** nearly $4B in offshore lease payouts, per state AGs: Bluepoint $765M, Invenergy $653M plus $111M, tied to reinvestment in LNG, gas or other energy — [Canary, Sept. 23, 2026](https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals).
- **Federal Financing Bank to utilities:** $26.5B to Southern subsidiaries and $5.1B to Alliant — [DOE listing](https://www.energy.gov/collection/filter/643); [Alabama Reporter](https://www.alreporter.com/2026/02/26/doe-announces-26-5b-energy-loan-package-benefiting-alabama-georgia-customers) [search summary only].
- **Coal support, taxpayers to plants:** $950M in DOE funds across 24 plants, per EDF — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us).

### Inferences
- The tax credit system is a capital-market product. Treasury's guidance timing moves price directly, so its delay is itself a policy lever.
- Tariff incidence is diffuse by design. The cost lands in PPA prices and required returns, which makes it politically hard to trace.
- 202(c) moves a federal policy choice onto regional ratepayers, which is why red-state regulators and Republican AGs appear among the critics (a South Dakota commissioner, Kentucky's AG).
- Lease buyouts are the first clear case of the federal government paying to remove capacity from a pipeline, using a fund critics say was not meant for voluntary deals — [Canary](https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals).

### Gaps
- JCT and CBO scores were inaccessible (403 and search budget), so I report no official cost for the IRA credits or for the OBBBA repeal. Treat this as the largest missing number in these notes.
- No public data on the split of the transfer discount between buyers, brokers and insurers.
- Total EDF disbursed balances were not found.

## What changed between 2024 and November 2026? Report the latest figures, rulings, auction results, prices and policy status with exact dates.

### Takeaway
Between 2024 and now, the tax regime moved from open-ended technology-neutral credits to a dated exit for wind and solar plus a foreign-entity overlay, and federal permitting turned from routine to a weapon that courts have repeatedly checked. Yet deployment and capital did not fall: a record 86 GW was planned for 2026, Q2 2026 was the largest transfer quarter on record at $14.9B, and more than 170 GW of wind and solar was safe-harbored. The newest moves are the D.C. Circuit's Sept. 11 vacatur, the Dec. 4 polysilicon price floor, the wind Section 232 action that imposes no new tariff, and a Senate permitting vote set for Nov. 9.

### Cited Findings

#### Current status as of Nov. 1, 2026

| Topic | Status | Source |
|---|---|---|
| Wind and solar construction deadline | Passed July 4, 2026 | [Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf) |
| Safe-harbored capacity | More than 170 GW (Crux); estimates 100-250 GW | [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers); [NRF](https://www.projectfinance.law/publications/a-market-in-motion) |
| PFE ownership and effective control | Not issued. Statutory deadline Dec. 31, 2026. IRS proposed rules through Oct. 21 show no PFE rule; IRS notices 2026-44 to 2026-65 that I could open show none | [§7701(a)(51)(D)(iii)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm); [FR API list](https://www.federalregister.gov/api/v1/documents.json?conditions%5Bagencies%5D%5B%5D=internal-revenue-service&conditions%5Btype%5D%5B%5D=PRORULE&conditions%5Bpublication_date%5D%5Bgte%5D=2026-01-01&per_page=100&order=newest&fields%5B%5D=title&fields%5B%5D=publication_date) |
| New MACR tables | Not issued. Due Dec. 31, 2026 | [§7701(a)(52)(D)(iii)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| 45Z | Proposed rule Feb. 4, 2026; no final found. Notice 2026-53 sets manure rates and the 2026 table | [FR](https://www.govinfo.gov/content/pkg/FR-2026-02-04/pdf/2026-02246.pdf); [Notice 2026-53](https://www.irs.gov/pub/irs-drop/n-26-53.pdf) |
| 45Q | Notice 2026-50 (Aug. 14) extends certification safe harbor to EOR and recapture, until further guidance | [Notice 2026-50](https://www.irs.gov/pub/irs-drop/n-26-50.pdf); [Crux](https://www.cruxclimate.com/blog/treasury-expands-the-ss45q-safe-harbor-for-carbon-capture) |
| 45U gross receipts | Guidance expected "this summer"; none found | [Crux](https://www.cruxclimate.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market) |
| 202(c) | First Campbell order vacated. DOE keeps reissuing. Seven plants under rolling orders | [Canary, Oct. 28](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us); [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/) |
| Campbell | Sixth order runs to Nov. 14, 2026 | [Michigan AG](https://www.michigan.gov/ag/news/press-releases/2026/08/17/ag-nessel-to-challenge-6th-unlawful-doe-order-forcing-operation-of-jh-campbell-plant) [search summary only] |
| Interior limits | Preliminarily enjoined for plaintiffs and members (Apr. 21); appeal status unconfirmed | [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/5/wind-and-solar-energy-developers-should-review-preliminary-ruling-blocking-restrictions/) |
| Offshore wind | All five construction pauses enjoined; DOJ seeking remand of permits for Revolution, New England Wind, Maryland; Atlantic Shores and SouthCoast under review | [Canary, Oct. 21](https://www.canarymedia.com/articles/offshore-wind/trump-admin-another-attack-offshore-wind); [Insurance Journal](https://www.insurancejournal.com/news/east/2026/02/03/856652.htm) |
| Onshore wind clearance | Pentagon advanced repowerings only, per ACP | [Heatmap, Oct. 28](https://heatmap.news/plus/the-fight/spotlight/trump-wind-farms-permitting-american-clean-power) |
| BAAJA | Law since Dec. 3, 2026, as Public Law 119-155 (updated 2026-12-28). On Nov. 1 a cloture vote was set for Nov. 9 | [National Archives](https://www.archives.gov/federal-register/laws/current.html); [Utility Dive](https://www.utilitydive.com/news/baaja-permitting-reform-interregional-transmission-harder/873041/), on the bill |
| Polysilicon 232 | Effective Dec. 4, 2026 | [EY](https://taxnews.ey.com/news/2026-1695) |
| Wind 232 | Threat found; negotiation ordered; no new duty; 180-day update | [Proclamation 11074](https://www.govinfo.gov/content/pkg/FR-2026-10-28/pdf/2026-22049.pdf) |
| Solar AD/CVD (India, Indonesia, Laos) | Commerce finals Sept. 16; no ITC final or order in the Federal Register as of my check | [91 FR 58633-58658 set](https://www.govinfo.gov/content/pkg/FR-2026-09-16/pdf/2026-18945.pdf) |
| Foreign inverters | FCC covered list; authorized models unaffected | [NRF](https://www.projectfinance.law/publications/foreign-inverter-ban) |
| Bulk-power equipment EO | DOE rules due by Dec. 24, 2026 | [NRF](https://www.projectfinance.law/publications/trump-bans-more-power-equipment) |

#### Latest market figures (dated)

| Metric | Value | Date | Source |
|---|---|---|---|
| Q2 transfer volume | $14.9B, a record | Q2 2026 | [Crux](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026) |
| Average price, 2026 ITC / PTC | $0.913 / $0.930 | H1 2026 | [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers) |
| Historical range ITC / PTC | $0.920-0.925 / $0.940-0.950 | Prior | [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers) |
| PFE discount ITC / PTC | about 1.5¢ / 2¢ | H1 2026 | [Crux](https://www.cruxclimate.com/blog/takeaways-from-clean-energy-finance-h12026) |
| Investment-grade premium | about 1.5¢, down from 3¢ in 2025 | H1 2026 | [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers) |
| 45X weighted average | $0.910 low (Q3-Q4 2025), $0.937 (Q1 2026), $0.925 (Q2 2026) | 2025-26 | [Crux](https://www.cruxclimate.com/blog/45x-tax-credit) |
| 45Z average | $0.913 (2026 vintage), $0.900 (2025) | H1 2026 | [Crux](https://www.cruxclimate.com/blog/ss45z-clean-fuel-production-credits-what-tax-credit-buyers-need-to-know) |
| Legacy §45 | $0.94-0.96 | H1 2026 | [Crux](https://www.cruxclimate.com/blog/ss45z-clean-fuel-production-credits-what-tax-credit-buyers-need-to-know) |
| PFE-exposed volume | just under $4B, about 20% of market | H1 2026 | [Crux](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026) |
| Market mix, solar / wind | 30.0% / 7.5%, from 35% / 23% | H1 2026 vs H1 2025 | [Crux](https://www.cruxclimate.com/blog/takeaways-from-clean-energy-finance-h12026) |
| Tax equity plus preferred | $46.3B forecast, from $39.7B | 2026F | [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers) |
| Clean capex | $74B H1, $180B pace, $155B in 2025 | H1 2026 | [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers) |
| Clean investment, total | $75B, +22% q/q, +4% y/y, 56% retail | Q2 2026 | [Rhodium](https://rhg.com/research/clean-investment-monitor-us-q2-2026-update/) |
| Manufacturing investment | $8B, −24% y/y, ending six straight declines | Q2 2026 | [Rhodium](https://rhg.com/research/clean-investment-monitor-us-q2-2026-update/) |
| New announcements | Solar $12B, storage $11B, wind $300M (record low) | Q2 2026 | [Rhodium](https://rhg.com/research/clean-investment-monitor-us-q2-2026-update/) |
| Cancellations | $17B energy and industry, a record: $7B hydrogen, $6B storage, $3B solar; $1.7B manufacturing | Q2 2026 | [Rhodium](https://rhg.com/research/clean-investment-monitor-us-q2-2026-update/) |
| Planned 2026 additions | 86 GW: solar 43.4, batteries 24, wind 11.8, gas 6.3 (53 GW added in 2025) | Feb. 20, 2026 | [EIA via sibling](https://www.eia.gov/todayinenergy/detail.php?id=67205) [via sibling] |
| Year to date, end-August | Solar +14.7 GW, batteries +10.8, onshore wind +6.2, offshore +0.8 | Aug. 2026 | [EIA Table 6.1 via sibling](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01) [via sibling] |
| Onshore turbine orders | 2.8 GW, highest since end-2023 | Q2 2026 | [Wood Mackenzie via Heatmap](https://heatmap.news/am/eqt-range-merger) |
| Solar PPA prices | Typically $25-35/MWh in CAISO and non-ISO West, $45-80 elsewhere, since 2022 | LBNL 2026 Edition | [LBNL via generation.md](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf) [via sibling] |
| Residential retail price | 18.16¢/kWh, +3.4% y/y | Aug. 2026 | [EIA via sibling](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) [via sibling] |
| Clean energy jobs | 3.52M, down nearly 37,000 | End-2025 | [Canary on E2](https://www.canarymedia.com/articles/clean-energy-jobs/trump-us-employment-falls-data-2025) |
| First Solar | $1.23B sales (−23% y/y), 58% gross margin, 44 GW backlog ($13.5B), FY sales $4.6-4.9B | Q3 2026 | [pv magazine](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/) |

#### 202(c) orders and costs

| Plant | Region | Size | Status |
|---|---|---|---|
| J.H. Campbell, MI | MISO | 1,560 MW (POWER, ArentFox); 1,420 MW (Utility Dive) | First order vacated Sept. 11; rolling orders continue — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log); [Utility Dive](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/) |
| Eddystone 3-4, PA | PJM | 760 MW gas/oil | PJM supported the original order; D.C. Circuit challenge pending — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log); [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid) |
| Centralia 2, WA | WECC | about 730 MW | Ninth Circuit challenge; plant sat idle; state law imposes costs if it restarts — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map) |
| Schahfer 17-18, IN | MISO | about 847 MW | Offline for repairs since Feb. 2026; possible $1B+ through 2027 — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map) |
| Culley 2, IN | MISO | about 103 MW | Owner asked DOE not to renew — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map) |
| Craig 1, CO | WECC | about 446 MW | Two owners sought rehearing; a year's run could cost up to $150M — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map) |
| Stanton 1, FL | Florida (OUC) | Not captured | Order June 2026; EDF estimates $21/month if borne only by OUC customers — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map) |

- Running tallies: more than $620M net across seven orders, late Oct. 2026, per Sierra Club via [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/); $552M at Sept. 14 — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map); about $230M+ in March — [Utility Dive via sibling](https://www.utilitydive.com/news/doe-202c-cost-235m-coal-sierra-club/815045/).
- EDF estimates up to $593M customer cost and up to $860M in health damages for six coal plants through June 2026 — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us).
- Next scheduled retirements are Comanche (CO) and Sherco (MN) in December 2026; more than 20 coal units are slated to close by the end of the term — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map).

#### Tariff and trade rates

| Measure | Rate | Date | Source |
|---|---|---|---|
| India solar AD | 123.04% (adverse facts) | FR Sept. 16, 2026 | [91 FR 58658](https://www.govinfo.gov/content/pkg/FR-2026-09-16/pdf/2026-18945.pdf) |
| India solar CVD | 126.09%, all named and all others | Sept. 16 | [91 FR 58643](https://www.govinfo.gov/content/pkg/FR-2026-09-16/pdf/2026-18947.pdf) |
| Indonesia solar AD | 94.36%, including all others | Sept. 16 | [91 FR 58651](https://www.govinfo.gov/content/pkg/FR-2026-09-16/pdf/2026-18939.pdf) |
| Indonesia solar CVD | 73.20% REC and all others; 173.70% Blue Sky | Sept. 16 | [91 FR 58647](https://www.govinfo.gov/content/pkg/FR-2026-09-16/pdf/2026-18940.pdf) |
| Laos solar AD | 65.43% (65.03% cash deposit) Solarspace and related; Laos-wide assigned Solarspace's margin | Sept. 16 | [91 FR 58633](https://www.govinfo.gov/content/pkg/FR-2026-09-16/pdf/2026-18941.pdf) |
| Laos solar CVD | 82.03% Solarspace and all others; 153.67% VSUN | Sept. 16 | [91 FR 58638](https://www.govinfo.gov/content/pkg/FR-2026-09-16/pdf/2026-18942.pdf) |
| Active anode material AD | 93.50% separate rates, 102.72% China-wide | FR Feb. 17, 2026 | [91 FR 7247](https://www.govinfo.gov/content/pkg/FR-2026-02-17/pdf/2026-02998.pdf) |
| Active anode material CVD | 66.86% all others | Feb. 17 | [91 FR 7261](https://www.govinfo.gov/content/pkg/FR-2026-02-17/pdf/2026-02999.pdf) |
| Polysilicon 232 | $21/kg, $100/kg, 22¢/W, 38¢/W floors; 15% on derivatives; 15% all-in for EU, Japan, Korea, Taiwan, Switzerland, Liechtenstein; 10% UK | Dec. 4 | [NRF](https://www.projectfinance.law/publications/polysilicon-tariffs); [EY](https://taxnews.ey.com/news/2026-1695) |
| Section 301 forced labor | 10% or 12.5%, 60 economies | July 24 | [Crane](https://www.craneww.com/knowledge-center/trade-advisory-notices/new-section-301-forced-labor-tariffs-take-effect-as-section-122-duties-expire/) |
| Section 232 metals and chips | Steel and aluminum 50%, derivatives 25%; copper 50% / 25%; semiconductors 25%; on full customs value since Apr. 6, 2026 | As of Aug. 10, 2026 | [Dentons](https://www.dentons.com/en/-/media/2764645c654b481483e011def8ad1256.ashx) |
| Section 301 China (legacy) | Lists 1-3 at 25%, List 4A at 7.5%; solar cells 50%; lithium-ion EV batteries 25%; natural graphite 25%; 178 exclusions through Nov. 10 | As of Aug. 10, 2026 | [Dentons](https://www.dentons.com/en/-/media/2764645c654b481483e011def8ad1256.ashx) |

- One search summary gave 80 countries for the July 24 Section 301 action. I could not find that figure on the pages I rechecked, so this note uses Crane's 60 — [Crane](https://www.craneww.com/knowledge-center/trade-advisory-notices/new-section-301-forced-labor-tariffs-take-effect-as-section-122-duties-expire/). USTR's own notice was not read.
- Anti-stockpiling: new importers are limited from Sept. 22 to Dec. 4 to 12 kg polysilicon, 7 kg wafers, 2,000 cells and 55 modules a week, with waivers answered within 14 days — [NRF](https://www.projectfinance.law/publications/solar-stockpiling).

#### DOE loan activity

| Date | Borrower | Amount | Stage | Source |
|---|---|---|---|---|
| Oct. 2025 | AEP (transmission, five states) | $1.6B | Closed | [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/08/does-office-of-energy-dominance-financing-what-energy-critical-minerals-developers-need-to-know) |
| Nov. 18, 2025 | Pennsylvania nuclear restart | Amount not in listing | Closed | [DOE](https://www.energy.gov/collection/filter/643) |
| Jan. 22, 2026 | Portfolio review | More than $83B restructured, revised or eliminated of $104B; about $9.5B wind and solar eliminated; more than $289B authority | Policy | [DOE](https://www.energy.gov/articles/energy-department-reins-over-83-billion-biden-era-loans-and-conditional-commitments) |
| Feb. 2026 | Southern subsidiaries | $26.5B | Closed | [Alabama Reporter](https://www.alreporter.com/2026/02/26/doe-announces-26-5b-energy-loan-package-benefiting-alabama-georgia-customers) [search summary only] |
| June 23, 2026 | Westinghouse AP1000 components, up to 10 reactors | $17.5B guarantees | Conditional | [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/08/does-office-of-energy-dominance-financing-what-energy-critical-minerals-developers-need-to-know) |
| July 8, 2026 | AEP Texas | up to $3.26B | Closed | [DOE](https://www.energy.gov/collection/filter/643) |
| Oct. 5, 2026 | Vistra uprates, 433 MW | up to $4.2B | Conditional | [POWER](https://www.powermag.com/vistra-in-line-for-doe-loan-package-to-uprate-nuclear-plants-in-ohio-and-pennsylvania/) |
| Oct. 27, 2026 | Constellation uprates, 1.1 GW at 15 reactors | up to $5B | Conditional | [Canary](https://www.canarymedia.com/articles/nuclear/doe-5b-loan-constellation-energy) |
| Oct. 28, 2026 | Alliant Energy (Iowa, Wisconsin) | $5.1B | Closed | [DOE](https://www.energy.gov/collection/filter/643) |

#### Auctions and federal lease activity
- No new federal wind lease activity was found. A Jan. 20, 2025 memorandum withdrew OCS areas from wind leasing — [IMM Q2 2026 via index](https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec1.pdf). The direction of travel is reversal: Bluepoint's $765M bid from the 2022 record auction is being refunded — [Canary](https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals).

#### History: 2024 through mid-2026
- **April 2024:** Vogtle 3-4 complete, with $12B of DOE financing — [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/08/does-office-of-energy-dominance-financing-what-energy-critical-minerals-developers-need-to-know).
- **H1 2024:** Change-in-law clauses appeared in only 12% of transfer agreements, a baseline for how far terms have since moved toward buyers — [Crux](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026).
- **Jan. 20, 2025:** Wind Memo suspends new wind approvals — [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/5/wind-and-solar-energy-developers-should-review-preliminary-ruling-blocking-restrictions/).
- **May 2025:** First retirement-deferral orders: Campbell (May 23), Eddystone (May 30) — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log).
- **July 4, 2025:** OBBBA signed, Public Law 119-21. **July 7:** EO 14315 — [Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf).
- **July 15 to Sept. 18, 2025:** Interior three-level review memo, IPaC ban, Secretarial Order 3438, Corps memo — [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/5/wind-and-solar-energy-developers-should-review-preliminary-ruling-blocking-restrictions/).
- **Aug. 2025:** Notice 2025-42, effective Sept. 2; released Aug. 15 per firm alerts [search summary only] — [Notice](https://www.irs.gov/pub/irs-drop/n-25-42.pdf). EPA ends the $7B Solar for All program — [Canary](https://www.canarymedia.com/articles/politics/solar-for-all-court-ruling).
- **Oct. 28, 2025:** DOE interim final rule implements EDF changes — [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/08/does-office-of-energy-dominance-financing-what-energy-critical-minerals-developers-need-to-know).
- **Dec. 2025:** SPEED Act passes the House 221-196 — [Axios via sibling](https://www.axios.com/2025/12/18/house-bill-speed-act-senate-energy-prices) [search summary only]. Judge Saris rules on the Wind Memo in *New York v. Trump*, on appeal to the First Circuit — [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/5/wind-and-solar-energy-developers-should-review-preliminary-ruling-blocking-restrictions/).
- **Dec. 22, 2025:** Interior pauses five offshore leases citing radar — [Insurance Journal](https://www.insurancejournal.com/news/east/2026/02/03/856652.htm). Injunctions follow Jan. 12 (Revolution), Jan. 15 (Empire), Jan. 16 (Coastal Virginia), Jan. 27 (Vineyard), Feb. 2 (Sunrise) — [Maritime Executive](https://maritime-executive.com/article/vineyard-wind-gets-fourth-preliminary-injunction-against-stop-work-order) [search summary only]; [Insurance Journal](https://www.insurancejournal.com/news/east/2026/02/03/856652.htm).
- **Dec. 31, 2025:** Last day to start construction free of MACR — [§70512(l)(2)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). **Feb. 12, 2026:** Notice 2026-15, 95 pages — [Crux](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026); [Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf).
- **Feb. 20, 2026:** *Learning Resources*, 6-3, IEEPA does not authorize tariffs. Section 122 10% surcharge follows, effective Feb. 24 — [Thomson Reuters](https://www.thomsonreuters.com/en-us/help/onesource-global-trade/regulatory-insights/2026/february-20th/supreme-court-rejects-ieepa-as-a-tariff-statute) [search summary only]; [Honigman](https://www.honigman.com/alert-3240) [search summary only].
- **Feb. 2026:** Section 201 solar safeguard expires — [EY](https://taxnews.ey.com/news/2026-1695).
- **Mar. 2026:** EPA final 2026-27 RFS (Crux gives both Mar. 26 and 27): BBD 9.07B and 9.20B gallons — [Crux](https://www.cruxclimate.com/blog/ss45z-clean-fuel-production-credits-what-tax-credit-buyers-need-to-know); [Crux](https://www.cruxclimate.com/blog/clean-fuels-final-renewable-fuel-standard-volumes).
- **Apr. 21, 2026:** *RENEW Northeast* injunction against five agency actions; 57.2 GW said to be at risk — [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/5/wind-and-solar-energy-developers-should-review-preliminary-ruling-blocking-restrictions/); [pv-tech](https://www.pv-tech.org/us-judge-temporarily-lifts-de-facto-solar-wind-federal-land-projects-blockade/) [search summary only].
- **May 13, 2026:** EDF Program Guidance replaces prior solicitations — [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/08/does-office-of-energy-dominance-financing-what-energy-critical-minerals-developers-need-to-know).
- **July 24, 2026:** Section 122 expires; Section 301 replaces it — [Wipfli](https://www.wipfli.com/insights/articles/tariff-update-new-section-301-tariffs-section-232-and-more).
- **July 27-28, 2026:** FCC adds foreign inverters to covered list — [NRF](https://www.projectfinance.law/publications/foreign-inverter-ban). A later update ties "not foreign" status to a 65% US-content test (75% from 2029) or 45X eligibility — [NRF](https://www.projectfinance.law/publications/updated-foreign-inverter-ban).
- **Aug. 6, 2026:** Polysilicon proclamation — [Wiley](https://www.wiley.law/alert-Trump-Administration-Imposes-Section-232-Tariffs-and-Minimum-Import-Prices-on-Polysilicon-and-its-Derivatives).
- **Aug. 26, 2026:** Emergency EO on foreign bulk-power equipment tied to 24 countries — [NRF](https://www.projectfinance.law/publications/trump-bans-more-power-equipment).

#### Recent: September-October 2026
- **Sept. 11:** D.C. Circuit vacates the first Campbell order. Vacatur "will not be disruptive because the Order under review has already expired" — [opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf). Challenges to extension orders were held in abeyance — [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid).
- **Mid-Sept.:** D.R.I. Judge McElroy rules EPA unlawfully ended Solar for All — [Canary](https://www.canarymedia.com/articles/politics/solar-for-all-court-ruling).
- **Sept. 30:** BAAJA text released — [Crux](https://www.cruxclimate.com/blog/bipartisan-american-affordability-and-jobs-act-what-the-bill-would-change-for-clean-energy-permitting).
- **Oct. 9 and 20:** The government asks courts to remand the Revolution Wind and New England Wind approvals — [Canary](https://www.canarymedia.com/articles/offshore-wind/trump-reevaluate-permit-revolution-wind-orsted); [Canary](https://www.canarymedia.com/articles/offshore-wind/trump-admin-another-attack-offshore-wind).
- **Oct. 16:** Fifth Circuit says Texas has a "free lane" to limit foreign-linked grid access — [Utility Dive](https://www.utilitydive.com/news/chinese-linked-solar-developer-loses-appeal-to-connect-to-texas-grid/873178/).
- **Oct. 22:** Proclamation 11074 on wind — [91 FR 68001](https://www.govinfo.gov/content/pkg/FR-2026-10-28/pdf/2026-22049.pdf).
- **Dec. 3 (added 2026-12-28):** BAAJA approved as Public Law 119-155 — [National Archives](https://www.archives.gov/federal-register/laws/current.html).

### Inferences
- The two trends coexist because of lag. Today's record deployment is the product of projects financed under the earlier regime; forward indicators (wind announcements at a record low, First Solar's slower bookings, the Q2 cancellation record) describe 2028 and after.
- Average transfer prices fell in Q2 partly on mix: Q1 volume was about $5B and H1 about $20B, implied by Crux's figures [my arithmetic]. Falling prices did not signal weak demand, and the forecast implies H2 of about $27.5-29B [my arithmetic].
- The $17B cancellation record is less about wind and solar than it looks: $7B of it is one hydrogen project.
- The D.C. Circuit won a legal point but has not yet changed operations. The next Campbell renewal decision will show whether DOE treats the case as narrow.
- Section 232 has become the durable replacement for IEEPA in energy goods, and Section 301 the general replacement. A Section 232 listing takes a good out of the forced-labor Section 301 duty, so that layer is replaced and not added. AD/CVD and legacy China 301 rates are separate questions.
- The wind proclamation looks mild but keeps a tariff option open and puts a presidential national-security finding on the record.

### Gaps
- I could not confirm whether DOE sought rehearing or en banc review. The general 45-day period for the government would have ended about Oct. 26 [my arithmetic on the appellate rule, not verified on the docket].
- Eddystone's current order number and end date were not confirmed. S&P's piece (403) reportedly covers it; 90-day spacing suggests about Nov. 20 [my arithmetic].
- The "major Court of Federal Claims ruling in June" on cost basis is cited by Crux but not named; I could not identify it — [Crux](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026).
- The government's mid-June deadline to appeal *RENEW Northeast* has passed, but I found no source on whether it appealed. First Circuit outcome in *New York v. Trump* also unconfirmed.
- No SEIA, ACP or LevelTen Q3 2026 figures. EIA data come through sibling notes.
- ITC final vote on India, Indonesia and Laos: hearing was Sept. 9, posthearing briefs Sept. 16 — [91 FR, May 13, 2026](https://www.govinfo.gov/content/pkg/FR-2026-05-13/pdf/2026-09531.pdf) — but USITC's site returned 403 and I found no final notice, so the result is unconfirmed.
- Campbell's size differs across sources: 1,560 MW, 1,420 MW, and 1,311 MW in an S&P snippet [search summary only]. Likely nameplate vs. net or owned share, not explained.
- ArentFox Schiff says DOE extended Campbell four times over 450 days; Earthjustice says the order was reissued six times. The likely reconciliation is six orders in total, with four extensions before the court's record closed, but this is unconfirmed.

## What are the live disagreements, and what is the strongest evidence on each side?

### Takeaway
The main fights are over whether wind and solar need the credits, whether 202(c) has any legal life left, whether BAAJA's "project certainty" title protects clean energy or arms an executive, and whether tariffs build an industry or just raise costs. In each the evidence is stronger than the rhetoric on both sides, and practitioners often disagree with their own trade groups' public positions.

### Cited Findings

#### 1. Do wind and solar need the credits?
- **Yes, prices must rise.** Rabobank's in-house estimate: "at least 30% to 50%" — Greg Hutton, [NRF, Aug. 21, 2026](https://www.projectfinance.law/publications/a-market-in-motion). Cypress Creek: a $60/MWh MISO price with 40% credits becomes $85-90 without — Kevin Smith, [same](https://www.projectfinance.law/publications/a-market-in-motion).
- **No, or less than that.** Pattern's CEO: "Not that much", with weighted average cost of capital "probably overstated by more than 150 basis points" due to financing complexity — [same](https://www.projectfinance.law/publications/a-market-in-motion). Lazard's 2026 LCOE+ finds renewables "the most cost-competitive form of new-build generation on an unsubsidized basis", while noting storage costs rose — [Lazard](https://www.lazard.com/research-insights/levelized-cost-of-energyplus-lcoeplus/). Smith puts new gas at $120-150/MWh — [NRF](https://www.projectfinance.law/publications/a-market-in-motion).
- **Telling detail:** all five panelists agreed the phase-down will strengthen the industry and should not be reversed. Smith added that Democrats may push credits as an affordability issue — [same](https://www.projectfinance.law/publications/a-market-in-motion).
- **Against complacency:** Declan Flanagan warned that wind capex is "the highest I have ever seen" and that consumers face resets above $100/MWh from all sources — [same](https://www.projectfinance.law/publications/a-market-in-motion).

#### 2. Has OBBBA slowed the build?
- **Not yet.** 86 GW planned for 2026, 93% solar, wind and storage — [NRF](https://www.projectfinance.law/publications/a-market-in-motion). $75B of Q2 clean investment — [Rhodium](https://rhg.com/research/clean-investment-monitor-us-q2-2026-update/). Crux projects additions above 110 GW in 2027 and 98 GW in 2030 — [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers).
- **Yes, forward.** Developers hold back module procurement for 2029-30 — [pv magazine](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/). Wind announcements fell 96% q/q to a record low, and $17B was canceled — [Rhodium](https://rhg.com/research/clean-investment-monitor-us-q2-2026-update/). PPAs signed in 2027 may start to reflect cliff nervousness — Smith, [NRF](https://www.projectfinance.law/publications/a-market-in-motion).
- **Local constraint cuts both ways:** about 24% of counties restrict utility-scale solar and wind — [NRF](https://www.projectfinance.law/publications/construction-challenges). Tax policy may not be the binding constraint.

#### 3. 202(c): emergency tool or planning override?
- **DOE and supporters.** DOE cites avoided build of about $50B — [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us). America's Power says Campbell ran above 650 MW every day from Jan. 21 to Feb. 1, 2026, and that Sierra Club's net cost omits reliability value — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/). PJM publicly supported the Eddystone order — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log). FERC and NERC credited 202(c) orders in part during the January 2026 cold event — [T&D World via sibling](https://www.tdworld.com/reliability-and-resiliency/news/55407322/ferc-nerc-review-finds-bulk-power-system-improvements-during-winter-2026-arctic-cold-period).
- **Challengers.** The court: DOE's view "would empower it to pick its preferred power sources" and "invites frequent federal interventions" — [Utility Dive](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/). "The federal government generally lacks statutory authority to address long-term reliability risks" — [opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf). MISO's Advisory Committee opposed the orders except for the Affiliate Sector, and Schahfer sat offline for most of its run — [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/). Two Craig owners and Culley's owner opposed their own orders — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log); [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map).
- **Open question:** whether a better record can survive. The ruling turned on what DOE relied on: "fragments" of two documents and a MISO presentation — [Utility Dive](https://www.utilitydive.com/news/appeals-court-vacates-doe-emergency-order-michigan-power-plant/830189/). The vacated order was the first; later orders cite more operational data — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log).

#### 4. BAAJA "project certainty": shield or weapon?
- **What the law does (updated 2026-12-28).** For projects that have secured all necessary federal permits, it bars revoking, suspending or altering permits in effect on or after Nov. 6, 2026. The exceptions are court orders, material breaches or violations, fraud, urgent threats shown by new information, holder requests, and action "pursuant to any applicable law or regulation" — [enrolled text, § 1401(b)(1)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm). The agency carries the burden of proof. A holder who wins gets the permit back, legal fees and delay costs, and 25-50% of costs to date on a showing of bad faith — [§ 1401(b)(4)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm). An applicant can sue over a pattern of disparate treatment after Dec. 3, 2026, measured against the ten most recent years, for 50-100% of expected construction costs, across 46 named project types and others that a court certifies. These suits can start on June 1, 2027, or Sept. 9, 2027 where an environmental review document is required (my date arithmetic) — [§ 1402](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm). Permit decisions that need no such document are due within a year — [§ 1403(b)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm).
- **What the bill did, as reported before passage.** Barred revoking, suspending or altering permits in effect on or after Sept. 16, 2026, with exceptions. Recovery of legal fees, delay costs and 25-50% of costs to date; disparate-treatment suits with damages of 50-100% of expected construction costs, across 46 project types — [Crux](https://www.cruxclimate.com/blog/bipartisan-american-affordability-and-jobs-act-what-the-bill-would-change-for-clean-energy-permitting).
- **For, before passage.** ACORE's Ray Long: "stop trying to make this bill perfect" — [Heatmap](https://heatmap.news/politics/baaja-permitting-certainty). C2ES-commissioned modeling finds about $7B in delivered-cost savings by 2035, about 100 GW more wind, solar and storage, and nearly 40 GW of interregional capacity — [Canary](https://www.canarymedia.com/articles/transmission/senate-permitting-bill-power-lines). Columbia finds up to eight years cut from an 18-year delayed transmission timeline — [Canary](https://www.canarymedia.com/articles/politics/permitting-bill-offshore-wind). Advanced Energy United, SEIA and three other groups urged passage — [same](https://www.canarymedia.com/articles/politics/permitting-bill-offshore-wind).
- **Against, before passage.** John Podesta: "a loaded Howitzer" for Trump, praising transmission reforms but calling the anti-revocation language "one of the worst provisions" — [Heatmap](https://heatmap.news/politics/john-podesta-bipartisan-american-affordability-jobs-act). SELC says "operation at full capacity" could block future pollution rules. Litigators note the five-year baseline for disparate treatment would be dominated by Trump-era obstruction, and could expose a future Democratic administration to suits over gas denials — [Heatmap](https://heatmap.news/politics/baaja-permitting-certainty).
- **Good-faith dispute.** The White House points to wind projects advancing; ACP says only repowerings moved, with two "projects" being single turbines — [Heatmap](https://heatmap.news/plus/the-fight/spotlight/trump-wind-farms-permitting-american-clean-power). Whitehouse on the New England Wind filing: "This is how you blow up a permitting deal" — [Canary](https://www.canarymedia.com/articles/politics/permitting-bill-offshore-wind).
- **Transmission gap.** Center for Public Enterprise says it "gets transmission right" but lacks a forcing function, and argues "there is no money" in the House proposals — [Utility Dive](https://www.utilitydive.com/news/baaja-permitting-reform-interregional-transmission-harder/873041/).

#### 5. Do tariffs and FEOC build an industry?
- **Yes.** First Solar: Section 232 is "a structural change", with nearly 80% of its footprint in the US by 2027 — [pv magazine](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/). Q2 solar manufacturing announcements hit about $8B — [Rhodium](https://rhg.com/research/clean-investment-monitor-us-q2-2026-update/). Fluence: "We found the mine" on FEOC-compliant batteries — [NRF](https://www.projectfinance.law/publications/battery-gold-rush). SEG says it is profitable with or without 45X — [pv magazine](https://pv-magazine-usa.com/2026/10/30/u-s-solar-manufacturers-speak-on-executing-profitability-and-scale-as-domestic-capacity-crosses-100-gw/).
- **No, or not durably.** All five NRF panelists disagreed that the build-out is permanent; Flanagan called it "transient" — [NRF](https://www.projectfinance.law/publications/a-market-in-motion). First Solar's own sales fell 23% y/y and it cut guidance — [pv magazine](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/). Q2 manufacturing investment was down 24% y/y — [Rhodium](https://rhg.com/research/clean-investment-monitor-us-q2-2026-update/). Finlay Colville says the issue is sustained profitability and policy certainty — [pv magazine](https://pv-magazine-usa.com/2026/10/30/u-s-solar-manufacturers-speak-on-executing-profitability-and-scale-as-domestic-capacity-crosses-100-gw/).

#### 6. How strict will FEOC be, and who is caught?
- **Worry.** Pattern's CEO: "The biggest FEOC issue to me right now is the fear that US banks could be viewed as prohibited foreign entities" — [NRF](https://www.projectfinance.law/publications/a-market-in-motion). Aon's Blitz: disappointment that foreign influence and effective control were not addressed first — [Crux](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026).
- **Manageable.** "FEOC is uncertain but navigable" — Cassidy DeLine, [NRF](https://www.projectfinance.law/publications/a-market-in-motion). Just under $4B of PFE-exposed deals closed in H1, and market participants price the risk directly — [Crux](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026). KPMG's Ayyagari says Treasury moved first on MACR because projects starting construction this year needed it — [same](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026).
- **Stakes for diligence.** "If all you have is a signed PDF and nothing else, that is a very hard position to defend under audit" — Josh Morris, [same](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026).

#### 7. Is wind a national-security problem?
- **Administration.** Commerce found risks to cybersecurity, radar, air safety and grid reliability — [Proclamation 11074](https://www.govinfo.gov/content/pkg/FR-2026-10-28/pdf/2026-22049.pdf).
- **Courts and developers.** All five developers won relief from the Dec. 22 pause, which rested on radar concerns. Judge Lamberth: "Every court to review this question has now found that the loss of specialized vessels and resulting delays amounts to irreparable harm." That is a finding on harm; the merits continue — [Insurance Journal](https://www.insurancejournal.com/news/east/2026/02/03/856652.htm). Pattern's CEO: "The honest truth is the government does not want to see any more wind and solar" — [NRF](https://www.projectfinance.law/publications/a-market-in-motion). Industry also concedes the politics: "We absolutely started it," on the Keystone and LNG fights — [same](https://www.projectfinance.law/publications/a-market-in-motion).

#### 8. Is EDF's pivot good lending?
- **DOE.** Biden-era loans were rushed; about $85B came after Election Day; $9.5B of wind and solar replaced by gas and nuclear uprates — [DOE](https://www.energy.gov/articles/energy-department-reins-over-83-billion-biden-era-loans-and-conditional-commitments).
- **Skeptics on nuclear economics.** Smith: "around $200 a MWh around the clock" without heavy support; Rabobank has not seen an SMR financing memo — [NRF](https://www.projectfinance.law/publications/a-market-in-motion). Uprates look different: Constellation's 1.1 GW would match about one AP1000 "at significantly lower cost" — [Canary](https://www.canarymedia.com/articles/nuclear/doe-5b-loan-constellation-energy).

#### 9. Do biofuel credits cut emissions?
- **Market and Congress.** OBBBA excludes indirect land use from 45Z rates, and 45Z volume is booming — [§70521(c)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm); [Crux](https://www.cruxclimate.com/blog/ss45z-clean-fuel-production-credits-what-tax-credit-buyers-need-to-know).
- **Haas.** A paper by the blog's author with Tzu-Hui Chen and Rich Sexton finds soybean BBD worse for the climate than diesel after induced deforestation in Indonesia and Malaysia — [Energy Institute blog, Aug. 17, 2026](https://energyathaas.wordpress.com/2026/08/17/how-to-prevent-biofuels-from-causing-deforestation/).

#### 10. Are offshore lease buyouts legal?
- **States.** New York with seven states, and California separately, argue OCSLA consultation was skipped and the Judgment Fund was misused — [Canary](https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals).
- **Developers.** Invenergy says the deals avoid a protracted fight and free funds for projects that can be built sooner — [same](https://www.canarymedia.com/articles/offshore-wind/new-york-california-fight-trump-offshore-wind-deals).

### Inferences
- On credits, the real gap between Rabobank and Pattern is about financing cost versus capex. If complexity falls after 2030, some of the credit's value returns as lower WACC. That is a testable claim but not yet visible in data.
- On 202(c), the case that matters next is the first order with a stronger record, likely Eddystone, where the RTO supported the order. If DOE wins anywhere, it will be there.
- BAAJA's certainty title had become the price of Democratic votes and also the main reason for Democratic defections by Nov. 1, 2026 — [Heatmap](https://heatmap.news/politics/baaja-permitting-certainty). Updated 2026-12-28: the enacted text protects operation at "normal capacity", where critics had attacked "full capacity", and compares permit decisions with ten years, not five — [enrolled text, §§ 1401(b)(1) and 1402(b)(3)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm). The open question is how courts read the exception for action under any applicable law.
- As of Nov. 1, 2026, executive actions in October (DOJ remands, the wind proclamation) raised the odds that Democrats would demand statutory limits in exchange for votes.
- FEOC's market discount should narrow when guidance arrives even if the guidance is strict, since Crux reports participants want rules they can underwrite more than particular content — [Crux](https://www.cruxclimate.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market).

### Gaps
- No modeling by Princeton REPEAT, Energy Innovation or Rhodium on OBBBA's retail price effect was read in this pass (search unavailable), so debate 1 relies on practitioner estimates and Lazard's summary.
- Rabobank's 30-50% and Cypress Creek's figures are spoken estimates without published methods.
- DOE's $50B claim and Sierra Club's and EDF's tallies are advocacy or agency estimates. I could not inspect methods (Sierra Club PDF returned 403).
- No independent review of Commerce's Section 232 wind report; only the proclamation's summary was read.
- The tribal case against BAAJA's NHPA changes was seen only in secondary mentions. The enacted changes to section 106 review are in § 2301(b), for example a narrower definition of an undertaking and of its adverse effects — [enrolled text](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm).

## What do newcomers commonly get wrong?

### Takeaway
Most errors come from treating one date as the whole rule, reading "safe harbor", "order" or "commitment" as final, or confusing separate legal tools. The commonest are thinking credits ended on July 4, thinking storage escaped FEOC, and thinking the D.C. Circuit ended 202(c).

### Cited Findings
1. **"The credits ended on July 4, 2026."** Only for wind and solar that had not begun construction, and even those keep credits if in service by Dec. 31, 2027 — [§70512](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). Storage, nuclear and geothermal keep credits into the 2030s — [Crux](https://www.cruxclimate.com/blog/tech-neutral-tax-credits).
2. **"July 4 is the placed-in-service date."** It is a construction-start date. After that, four calendar years of continuity generally apply — [Notice 2025-42](https://www.irs.gov/pub/irs-drop/n-25-42.pdf).
3. **"Storage dodged the policy."** It avoided termination but faces the strictest project MACR: 55% for 2026 starts, against 40% for generation — [§7701(a)(52)(B)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
4. **"Five percent spend still works."** Only for low output solar for the termination test. Yet FEOC construction timing uses the older notices, so the two tests can diverge — [Notice 2025-42 §6](https://www.irs.gov/pub/irs-drop/n-25-42.pdf); [Notice 2026-15 fn. 14](https://www.irs.gov/pub/irs-drop/n-26-15.pdf).
5. **"The FEOC date applies to credits generated in 2026."** MACR for 45Y/48E turns on construction beginning after Dec. 31, 2025, not on the vintage; ownership tests turn on tax years — [§70512(l)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). Even Crux's shorthand blurs this — [Crux](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026).
6. **"MACR is a sliding scale."** It is a cliff — [JD Supra](https://www.jdsupra.com/legalnews/irs-issues-new-guidance-on-foreign-4607541/).
7. **"Effective control applies to every credit."** It does not reach 45Q, whose FIE test applies "without regard to clause (i)(II)" — [§70522(a)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm). For 45Z, the statute's FIE test has the same exclusion, though Crux describes effective control arriving after July 4, 2027 — [§70521(k)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm); [Crux](https://www.cruxclimate.com/blog/ss45z-clean-fuel-production-credits-what-tax-credit-buyers-need-to-know). My reading is that the statute controls; a tax adviser should confirm.
8. **"A US-headquartered company can't be a PFE."** "An entity does not need to be headquartered outside the United States" — [JD Supra](https://www.jdsupra.com/legalnews/irs-issues-new-guidance-on-foreign-4607541/).
9. **"Transferability was repealed."** It survives, except for sales to SFEs — [§6418(g)(5)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm).
10. **"Falling transfer prices mean weak demand."** Q2's fall reflected broader, lower-quality supply in a record quarter — [Crux](https://www.cruxclimate.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market).
11. **"Tax credit insurance covers the risk."** It generally excludes PFE risk — [Crux](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026).
12. **"A wind tariff was imposed in October."** Proclamation 11074 orders negotiation; steel, aluminum and copper duties on components already applied — [Proclamation 11074](https://www.govinfo.gov/content/pkg/FR-2026-10-28/pdf/2026-22049.pdf).
13. **"IEEPA's defeat ended tariffs on energy goods."** It moved them to Sections 122, then 301 and 232, none of which *Learning Resources* disturbed — [Wipfli](https://www.wipfli.com/insights/articles/tariff-update-new-section-301-tariffs-section-232-and-more).
14. **"The polysilicon tariff is on polysilicon."** Raw polysilicon gets the price floor; the 15% applies to ingots and derivatives — [EY](https://taxnews.ey.com/news/2026-1695).
15. **"Tariff rates add up across every tool."** Section 232 goods are excluded from the Section 301 forced-labor duty, though AD/CVD is separate — [Wipfli](https://www.wipfli.com/insights/articles/tariff-update-new-section-301-tariffs-section-232-and-more); [Crane](https://www.craneww.com/knowledge-center/trade-advisory-notices/new-section-301-forced-labor-tariffs-take-effect-as-section-122-duties-expire/).
16. **"Commerce's final AD/CVD rates are in force."** Final orders need an affirmative ITC determination — [India CVD](https://www.govinfo.gov/content/pkg/FR-2026-09-16/pdf/2026-18947.pdf).
17. **"The inverter ban stops installed or authorized inverters."** It does not touch previously authorized models or installed units — [NRF](https://www.projectfinance.law/publications/foreign-inverter-ban).
18. **"The D.C. Circuit ended 202(c) orders."** It vacated one expired order, and extension challenges were held in abeyance. DOE has continued issuing orders — [opinion](https://media.cadc.uscourts.gov/opinions/docs/2026/09/25-1159.pdf); [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-pro-coal-policies-costing-us).
19. **"202(c) is only for coal."** Eddystone is gas and oil, and other orders were weather dispatches — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log).
20. **"The injunction freed all wind and solar permits."** *RENEW Northeast* covers plaintiffs and their members, not the Wind Memo — [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/5/wind-and-solar-energy-developers-should-review-preliminary-ruling-blocking-restrictions/).
21. **"An operating project is safe from permit review."** Interior is seeking remand of Revolution Wind's approval though it has generated power since March — [Canary](https://www.canarymedia.com/articles/offshore-wind/trump-reevaluate-permit-revolution-wind-orsted).
22. **"A DOE commitment is a loan."** Conditional commitments still have to meet conditions; Constellation stressed its announcement "does not, by itself, represent a final Constellation decision" — [POWER](https://www.powermag.com/vistra-in-line-for-doe-loan-package-to-uprate-nuclear-plants-in-ohio-and-pennsylvania/); [Canary](https://www.canarymedia.com/articles/nuclear/doe-5b-loan-constellation-energy).
23. **"LPO died."** It was renamed and has more than $289B of authority — [DOE](https://www.energy.gov/articles/energy-department-reins-over-83-billion-biden-era-loans-and-conditional-commitments).
24. **"45X ended with the rest."** Solar, battery and inverter credits run to 2032 — [Crux](https://www.cruxclimate.com/blog/45x-tax-credit).
25. **"Planned capacity is built capacity."** EIA's 86 GW was an owner-reported plan from a December 2025 inventory — [EIA via sibling](https://www.eia.gov/todayinenergy/detail.php?id=67205) [via sibling].

### Inferences
- A quick test of competence: can someone place a project on the construction-start, MACR and placed-in-service lines without help? Most errors dissolve once those three are kept separate.
- Secondary sources carry small errors on this topic, including one that wrote "Notice 2060-50" and describes a 45Q construction extension absent from §70522. Check dates and section numbers against primary text.

### Gaps
- Nothing here is tax advice. Items 5 and 7 rest on my reading of the statute against a market source.
- Whether the IRS will treat a 2026-start project's FEOC construction date identically to its termination date is not settled in the notices read.

## Which leading indicators, data releases and calendar events do practitioners track?

### Takeaway
As of Nov. 1, 2026, the next 60 days were unusually dense: the Nov. 9 BAAJA vote (it became law on Dec. 3), the Nov. 14 Campbell expiry, the Dec. 4 polysilicon floor, the Dec. 24 DOE equipment rules and the Dec. 31 Treasury deadline. The best single indicator for credit pricing is any PFE guidance; for build rates, it is 2029-30 procurement and actual versus planned MW.

### Cited Findings

#### Calendar

| Date | Event | Why it matters | Source |
|---|---|---|---|
| Nov. 3, 2026 | Midterm elections | Shapes BAAJA and any credit revival | [Crux](https://www.cruxclimate.com/blog/bipartisan-american-affordability-and-jobs-act-what-the-bill-would-change-for-clean-energy-permitting) (date is the calendar election day) |
| Nov. 9 | Cloture on BAAJA motion to proceed (scheduled) | First floor test | [Utility Dive](https://www.utilitydive.com/news/baaja-permitting-reform-interregional-transmission-harder/873041/); [Heatmap](https://heatmap.news/politics/baaja-permitting-certainty) |
| Nov. 10 | US-China truce and 178 Section 301 exclusions expire unless renewed | Batteries, components, critical-mineral countermeasures | [Dentons, Aug. 10, 2026](https://www.dentons.com/en/-/media/2764645c654b481483e011def8ad1256.ashx); TariffLens says exclusions lapse 11:59 p.m. Nov. 9 — [TariffLens](https://www.tarifflens.ai/blog/section-122-tariff-expiration-july-2026-what-comes-next) |
| Nov. 14 | Campbell sixth order ends | First renewal decision after the ruling on Campbell's own order | [Michigan AG](https://www.michigan.gov/ag/news/press-releases/2026/08/17/ag-nessel-to-challenge-6th-unlawful-doe-order-forcing-operation-of-jh-campbell-plant) [search summary only] |
| Nov. 2026 | Next Electric Power Monthly (Nov. 24) | Actuals, planned capacity, retail prices | [EIA via sibling](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_3) [via sibling] |
| Dec. 3 | BAAJA approved as Public Law 119-155 (added 2026-12-28) | Protects fully permitted projects, for permits in effect on or after Nov. 6 (§ 1401) | [National Archives](https://www.archives.gov/federal-register/laws/current.html); [enrolled text](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm) |
| Dec. 4 | Polysilicon price floors and 15% tariff | Module pricing, stockpile end | [NRF](https://www.projectfinance.law/publications/polysilicon-tariffs) |
| Mid-Dec. | Ethiopia circumvention preliminary | Next origin to close | [pv magazine](https://pv-magazine-usa.com/2026/10/29/us-customs-releases-toyos-ethiopian-cells-as-duty-probe-continues/) |
| Dec. 2026 | Comanche and Sherco scheduled retirements | Next 202(c) candidates | [Canary](https://www.canarymedia.com/articles/fossil-fuels/trump-coal-plant-orders-retiring-map) |
| Dec. 24 | DOE bulk-power equipment rules | White list, licensing, possible legacy conditions | [NRF](https://www.projectfinance.law/publications/trump-bans-more-power-equipment) |
| Dec. 31 | Treasury deadline on FIE and MACR tables | Market's main unlock | [§7701(a)(51)-(52)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Jan. 1, 2027 | MACR steps: 45%, 60% for storage; solar components 60% | Compliance step-up | [§7701(a)(52)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| About Apr. 20, 2027 | 180-day update on wind negotiations | Possible tariff step | [Proclamation 11074](https://www.govinfo.gov/content/pkg/FR-2026-10-28/pdf/2026-22049.pdf) [my arithmetic] |
| H1 2027 | First Solar's "binary" Malaysia decision | Read on 232 effects | [pv magazine](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/) |
| June 1 and Sept. 9, 2027 | First dates for disparate-treatment suits under BAAJA, without and with an environmental review document (added 2026-12-28) | First court test of the certainty title | [Enrolled text, § 1402(c)(6)](https://www.govinfo.gov/content/pkg/BILLS-119hr2347enr/html/BILLS-119hr2347enr.htm) [my arithmetic] |
| Dec. 31, 2027 | Wind and solar hard stop; 45X wind ends | Bulge of completion-risk deals | [§§70512-70514](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Jan. 1, 2028 | 45V start deadline | Hydrogen rush or collapse | [§70511](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Sept. 30, 2028 | EDF section 1706 authority ends | Loan timing | [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/08/does-office-of-energy-dominance-financing-what-energy-critical-minerals-developers-need-to-know) |
| Jan. 20, 2029 | Onshoring plan construction-start limit | 232 tariff relief | [EY](https://taxnews.ey.com/news/2026-1695) |
| Dec. 31, 2029 | 45Z ends; 2025-start solar deadline | Fuels and first continuity wall | [§70521](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| End-2030 | 2026-start wind and solar deadline | "The big transition year" | Flanagan, [NRF](https://www.projectfinance.law/publications/a-market-in-motion) |

#### Tax credit indicators
- **PFE guidance tea leaves.** "That's the main thing on everyone's mind" — Josh Price, [Crux](https://www.cruxclimate.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market). Check the Federal Register, IRS drop folder and the 2026-27 Priority Guidance Plan — [Notice 2026-23](https://www.irs.gov/pub/irs-drop/n-26-23.pdf).
- **PFE premium and share.** Crux expects PFE-exposed deals to reach at least 25% of the market in H2 — [Crux](https://www.cruxclimate.com/blog/takeaways-from-clean-energy-finance-h12026). It expects the premium to widen as legacy supply shrinks — [Crux](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026).
- **Insurance.** Watch for the first broad PFE coverage, starting likely with large public sponsors — [Crux](https://www.cruxclimate.com/blog/feoc-pfe-state-of-play-2q-2026).
- **Bridge lender appetite.** About 15% of lenders would bridge 45Z and 24% 45X, against deep pools for solar and storage — [Crux](https://www.cruxclimate.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market).
- **45Z catalysts.** Final rule, GREET updates, D4 and D3 RINs, small refinery decisions — [Crux](https://www.cruxclimate.com/blog/ss45z-clean-fuel-production-credits-what-tax-credit-buyers-need-to-know). Notice 2026-53 adds the 2026 rate table — [Notice 2026-53](https://www.irs.gov/pub/irs-drop/n-26-53.pdf).
- **Energy community updates.** Annual list changes affect adders — [Notice 2026-39](https://www.irs.gov/pub/irs-drop/n-26-39.pdf).
- **45Q utilization.** GAO found IRS lifecycle pre-approval can delay claims — [Crux, citing GAO Aug. 2026](https://www.cruxclimate.com/blog/ss45q-carbon-capture-tax-credits-what-tax-credit-buyers-need-to-know-2026).

#### Deployment and capital indicators
- EIA Table 6.1 and Form 860M for actuals against plans, and EIA's retirement tables — [EIA via sibling](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=table_6_01) [via sibling].
- Rhodium's quarterly Clean Investment Monitor, especially cancellations by segment — [Rhodium](https://rhg.com/research/clean-investment-monitor-us-q2-2026-update/).
- Crux market intelligence: annual and mid-year reports plus quarterly updates; Crux's August report was the most useful single source here — [Crux](https://www.cruxclimate.com/blog/2026-mid-year-market-intelligence-report-5-takeaways-for-clean-energy-developers).
- Wood Mackenzie turbine orders as a safe-harbor read — [Heatmap](https://heatmap.news/am/eqt-range-merger).
- First Solar bookings and pricing each quarter, as the cleanest read on domestic module value — [pv magazine](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/).
- Utility capital plans, for whether regulated buyers keep building renewables: Xcel's $70B plan has 9.2 GW renewables, 2.3 GW storage and 3.3 GW gas — [Utility Dive, Oct. 30, 2026](https://www.utilitydive.com/news/xcel-energy-renewables-wind-earnings/873273/).
- PPA pricing: LBNL's annual reports. LevelTen's quarterly index was not available to me — [LBNL via generation.md](https://emp.lbl.gov/sites/default/files/2026-10/Utility%20Scale%20Solar%202026%20Edition%20Slides.pdf) [via sibling].
- Construction bottlenecks: transformers, EPC bids, labor poached by data centers at two to three times the pay — [NRF](https://www.projectfinance.law/publications/construction-challenges).

#### Trade indicators
- ITC vote and Commerce orders on India, Indonesia and Laos — [91 FR, May 13, 2026](https://www.govinfo.gov/content/pkg/FR-2026-05-13/pdf/2026-09531.pdf).
- CBP detentions and the UFLPA Entity List — [pv magazine](https://pv-magazine-usa.com/2026/10/29/us-customs-releases-toyos-ethiopian-cells-as-duty-probe-continues/).
- Enforcement of 232 floors and anti-stockpiling waivers; Widmar cites this uncertainty as a reason developers are holding back — [pv magazine](https://pv-magazine-usa.com/2026/10/30/first-solar-posts-58-gross-margin-in-q3-trims-2026-sales-guidance-amid-post-tariff-market-shift/).
- USTR's industrial excess-capacity Section 301 action, which may stack on the forced-labor duty — [Wipfli](https://www.wipfli.com/insights/articles/tariff-update-new-section-301-tariffs-section-232-and-more).
- FCC covered-list FAQ and conditional approvals, with a transition period "probably 18-24 months" per the FCC's informal answer — [NRF](https://www.projectfinance.law/publications/foreign-inverter-ban).

#### 202(c), permits and loans
- POWER's order log and Sierra Club's calculator for counts and costs — [POWER](https://www.powermag.com/doe-has-issued-more-than-40-section-202c-emergency-orders-since-may-2025-heres-an-updated-log); [RTO Insider](https://www.rtoinsider.com/149296-miso-members-denounce-doe-emergency-coal-orders/).
- FERC cost-allocation dockets, Ninth Circuit Centralia, D.C. Circuit Eddystone and Indiana cases — [ArentFox Schiff](https://www.afslaw.com/perspectives/energy-cleantech-counsel/dc-circuit-decision-emphasizes-limits-does-emergency-grid).
- FAA determinations database for wind, including whether new projects rather than repowerings clear — [Heatmap](https://heatmap.news/plus/the-fight/spotlight/trump-wind-farms-permitting-american-clean-power).
- Judge Lamberth's ruling on Interior's Revolution Wind remand request, which experts said could run into early next year — [Canary](https://www.canarymedia.com/articles/offshore-wind/trump-reevaluate-permit-revolution-wind-orsted).
- First Circuit in *New York v. Trump*, and the *RENEW Northeast* record — [McGuireWoods](https://www.mcguirewoods.com/client-resources/alerts/2026/5/wind-and-solar-energy-developers-should-review-preliminary-ruling-blocking-restrictions/).
- EDF closings versus conditional commitments on DOE's loan page — [DOE](https://www.energy.gov/collection/filter/643).
- Hydrogen hub awards: MACH2 calls its award "active" but partners are cautious; ARCH2 has gone quiet — [Canary](https://www.canarymedia.com/articles/hydrogen/whats-up-with-pennsylvanias-hydrogen-hubs).
- Solar for All compliance after the D.R.I. ruling — [Canary](https://www.canarymedia.com/articles/politics/solar-for-all-court-ruling).

### Inferences
- Three signals to rank first: (1) how DOE words the next Campbell order, (2) whether Treasury's PFE package defines debt and effective control narrowly, and (3) whether Pentagon clearances move from repowerings to new wind. Together they tell you whether the administration is bending to courts and Congress.
- Updated 2026-12-28: BAAJA became law on Dec. 3, 2026, so it did not stall like 2024's EPRA, which never got a floor vote — [National Archives](https://www.archives.gov/federal-register/laws/current.html); [Canary](https://www.canarymedia.com/articles/electrification/senate-permitting-reform-holdup). The next signals are the first permit disputes under § 1401 and the first disparate-treatment suits under § 1402.
- Toyo's Ethiopian cells sit under several regimes at once: a circumvention inquiry, forced-labor detentions, and Ethiopia's place on the Aug. 26 EO's country list, though the EO targets grid equipment and not cells as such. Origin-shifting is running out of room.
- A December cluster of Treasury, DOE and Commerce actions could reprice 2027 procurement in a few weeks. Developers holding 2026-start safe harbors face the least near-term risk and the most FEOC paperwork.

### Gaps
- I could not confirm Treasury's 2026-27 Priority Guidance Plan text or any target date for PFE guidance beyond Crux's expectation of late Q3 or Q4 — [Crux](https://www.cruxclimate.com/blog/market-update-what-happened-in-the-2q2026-tax-credit-market).
- Notice numbers 2026-45 to 47, 56, 59, 64 and 66+ could not be retrieved, so a PFE notice released there cannot be ruled out. Treat "not issued" as "not found as of Nov. 1".
- The release date of Notice 2026-53 was not captured.
- DOE's own 202(c) order page could not be located at the URL tried, so current order numbers after April 2026 are not listed here.
- FERC's dates for Consumers' cost-recovery dockets (July 30, 2026, per a search summary) were not read at source.
