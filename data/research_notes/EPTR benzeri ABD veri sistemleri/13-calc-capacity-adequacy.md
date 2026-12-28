# Capacity markets and resource adequacy: how every number is calculated

State of knowledge as of 2026-11-01. Written for someone who knows PTF, SMF and eptr2 and little about US market systems. The Turkish reference is [00-baseline-eptr2.md](00-baseline-eptr2.md).

**Evidence tags.** **[P]** primary source read in this session (operator document, tariff, FERC order, statute, Official Gazette text). **[L]** live test: a request I made, or a number I recomputed from primary data files on 2026-11-01. **[S]** secondary, or a primary page I saw only through a search-result summary. **[S-IMM]** an official market monitor report: independent and detailed, but secondary to the tariff under the brief's ranking. "Illustrative" means the inputs are mine and only the rule is sourced. Lines under Inferences are my reasoning, not sourced fact. The "Across markets" lines restate facts tagged and sourced in that market's own section.

**What the evidence covers, plainly.**
- PJM, MISO and ISO-NE rest on primary documents, and much of PJM is reproduced from PJM's own files.
- `nyiso.com`, `cpuc.ca.gov` and `caiso.com` (every subdomain I tried) failed DNS from this machine on three separate tests through the session, for both the shell and the context-mode fetcher. `03-caiso-west.md` traces CAISO's case to its name servers not answering from this network. NYISO's rules still rest on a primary text, its Market Services Tariff on the eTariff viewer host, which I found only because `04-nyiso-isone-southeast.md` named it. Its market results rest on the monitor. California rests only on search summaries of documents I could not open, so its formulas are thin.
- ERCOT's site, PUCT's sites and `ferc.gov` returned 403 to automated requests. ERCOT is covered through its monitor, the enrolled statute and a published copy of the rule.
- SPP's tariff was not reachable beyond one old page, so its reserve margin and deficiency formula are unconfirmed.
- WebSearch's session budget (shared by all agents) ran out almost immediately. Only 5 searches returned; the other attempts were refused. I did not work around that, did not use proxies or archives, did not log in, and did not use the browser tools, since the brief names HTTP routes and Playwright writes into this repository.

**Code.** Every worked example ran in Python. Solvers are SciPy `brentq` for root-finding and `linprog` (HiGHS) for optimization. Run from a scratch directory with `uv run --no-project --with scipy --with numpy --with pandas --with openpyxl python <script>`. The code and its output appear under the question each script serves: `d_pjm_rpm.py` under PJM, `a`, `b`, `c` under ELCC, and `e_other_markets.py` under the third question, which also serves the ERCOT, ISO-NE and Turkey examples.

Live requests, 2026-11-01, no credentials:

| Request | Result |
|---|---|
| `GET https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf` | 200, 910,644 bytes |
| `GET https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf` | 200, 1,817,471 bytes, Revision 63, 282 pages |
| `GET https://www.pjm.com/directory/merged-tariffs/oatt.pdf` | 308 to `/pjmfiles/directory/merged-tariffs/oatt.pdf`, then 200, 145,770,911 bytes, 6,605 pages |
| `GET https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-info-for-loss-of-load-hours.xlsx` | 200, 1.84 MB, 15,684 rows, 20 columns |
| `GET https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-hourly-load-scenarios.xlsx` | 200, 44.41 MB, 8,760 rows by 416 scenarios |
| `GET https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip` | 200, holds r35 clean, r35 redline, r34 |
| `GET https://www.misoenergy.org/api/documents/getbyname/2026%20PRA%20Results%20Posting.pdf` | HTTP 200 whose JSON body says `statusCode: 404`, so HTTP status alone misleads |
| `GET https://www.misoenergy.org/api/find/Optics_Models_Find_RemoteHostedContentItem/_search` | 200, one probe with no query: an unauthenticated document index reporting 22,271 hits. Not used further |
| `GET https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_13_14.pdf` | 404. `mr1_sec_1_12.pdf` at the same path still 200 |
| `GET https://statutes.capitol.texas.gov/Docs/UT/htm/UT.39.htm` | 200, but a shell page without the statute text in its HTML |
| `GET https://capitol.texas.gov/tlodocs/88R/billtext/html/HB01500F.htm` | 200, enrolled HB 1500 text |
| `GET https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf` | 200, 3,307,467 bytes, 1,094 pages |
| `GET https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508` | 200, rule text |
| `GET https://www.nyiso.com/installed-capacity-market`, `https://www.nyiso.com/documents/20142/2923301/icap_mnl.pdf`, `https://www.cpuc.ca.gov/industries-and-topics/electrical-energy/electric-power-procurement/resource-adequacy-homepage`, `https://www.sce.com/`; host lookups for `docs.cpuc.ca.gov`, `www.caiso.com`, `oasis.caiso.com` | DNS failure, repeated later in the session |
| `GET https://www.puc.texas.gov/agency/rulesnlaws/subrules/electric/25.508/25.508.pdf`, `https://ftp.puc.texas.gov/public/puct-info/agency/rulesnlaws/subrules/electric/25.508/25.508.pdf`, `https://interchange.puc.texas.gov/Documents/55000_36_1412170.PDF`, `https://www.ercot.com/mktrules/obd`, `https://www.ferc.gov/`, `https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=380.&lawCode=PUC`, `https://www.pge.com/`, `https://www.sdge.com/` | 403 |
| `GET https://www.energy.ca.gov/`, `https://etariff.ferc.gov/TariffBrowser.aspx?tid=1174` | Timed out |
| `GET https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf` and `.../2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf` | 200 when downloaded (14,425,051 and 9,250,005 bytes). Later re-checks at the end of the session got connection refused, so those two links could not be re-confirmed then |

## How does PJM RPM work end to end: VRR curve construction, Net CONE, offer caps and Net ACR, UCAP and ELCC conversion, reliability requirement, the price collar, and the latest auction results?

### Takeaway
PJM converts a 1-in-10 reliability target into a demand curve in UCAP MW, clears capped offers against it with an optimizer, pays every cleared MW the same zonal price, and charges load through a daily obligation. All 35 published VRR curves for 2028/29 and 2029/30 reproduce from the tariff formula to within \$0.007/MW-day and 0.1 MW, and the two latest auctions cleared at the temporary cap and 6,517 and 6,831 MW short, which is why a separate backstop procurement now exists.

### Cited Findings

**The chain in one view, with 2029/30 numbers** **[P]** — [planning parameters](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx), [ELCC class ratings](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/29-30-bra-elcc-class-ratings.pdf)

| Step | Output | 2029/30 value |
|---|---|---|
| Probabilistic study at 0.1 days/year | IRM | 20.4% |
| Fleet accreditation | Pool-wide AUCAP factor | 0.7668 |
| (1 + IRM) × pool factor | FPR | 0.9232 |
| Load forecast × FPR | RTO Reliability Requirement | 171,916 MW → 158,712 MW UCAP |
| Reference CT cost | Gross CONE | \$233,111/MW-yr, \$840.34/MW-day UCAP |
| Revenue simulation | Net E&AS offset | \$137,559/MW-yr ICAP |
| CONE minus offset | Net CONE | \$261.79/MW-day ICAP, \$344.46 UCAP |
| Tariff points 1, 2, 3 | VRR curve | Top point \$594.48, cut to the collar |
| Temporary cap and floor in the tariff | Collar | \$337.83 and \$181.91/MW-day UCAP |
| Auction | Window | 2026-12-09 to 2026-12-15 **[P]** — [auction schedule](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/rpm-auction-schedule.xlsx) |

**Latest results** **[P]** — [2028/2029 BRA report, 2026-07-14](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)

| Delivery year | RTO price, \$/MW-day UCAP | Cleared UCAP | IRM | RPM reserve margin | Value |
|---|---:|---:|---:|---:|---:|
| 2025/26 | 269.92 | 135,684.0 | 17.8% | 18.6% | \$14.7bn |
| 2026/27 | 329.17 | 134,205.3 | 18.6% | 18.9% | \$16.1bn |
| 2027/28 | 333.44 (cap) | 134,478.1 | 20.0% | 14.4% | \$16.4bn |
| 2028/29 | 325.00 (cap) | 138,317.8 | 20.0% | 14.4% | \$16.4bn |

- 2028/29 detail: 138,317.8 MW cleared in RPM, 10,863.8 MW committed by FRR entities, 149,181.6 MW total, "6,831.3 MW UCAP below the RTO Reliability Requirement". All LDAs cleared at \$325.00, the number of constrained LDAs was zero, and 524.7 MW UCAP of new generation and uprates cleared **[P]** — same source.
- "The RTO, as a whole, failed the Market Structure Test (i.e., the Three-Pivotal Supplier Test), resulting in the application of market power mitigation to all Existing Generation Capacity Resources" **[P]** — same source.
- PJM's simulation with no cap or floor: \$554.72 in the RTO, \$776.69 in ComEd, \$29.7bn. Earlier simulations: \$388.57 for 2026/27 and \$529.80 for 2027/28, with DOM at \$542.83 **[P]** — same source.
- Both simulated prices equal Point 1 of their own uncapped curves exactly, by my calculation: \$554.72 for the RTO and \$776.69 for ComEd **[L]**. PJM says the same thing in words: but for the lower temporary cap, the BRA "would have cleared at this cap" of \$555 **[P]** — [FERC order, 196 FERC ¶ 61,245](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf).

**What changed in 2025 and 2026**
- 2025: the collar was filed in ER25-1357 for the 2026/27 and 2027/28 auctions, about \$325 and \$175 per MW-day UCAP **[P]** — [BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf).
- December 2025: the 2027/28 BRA cleared short for the first time. FERC gives 6,623 MW, PJM's shortfall paper 6,517 MW **[P]** — [FERC order](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf), [shortfall paper](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf). The gap is the 106.5 MW of Price Responsive Demand that PJM subtracts from the requirement: 6,517 + 106.5 = 6,623.5 **[L]**.
- January 2026: the White House National Energy Dominance Council and all 13 PJM governors issued a Statement of Principles urging a backstop with 15-year price certainty, and the PJM Board's letter of 2026-01-16 ordered an immediate backstop and asked whether to extend the collar **[P]** — [FERC order](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf), [Board letter](https://www.pjm.com/-/media/DotCom/about-pjm/who-we-are/public-disclosures/2026/20260116-pjm-board-letter-re-results-of-the-cifp-process-large-load-additions.pdf).
- 2026-01-21: FERC approved the periodic-review changes in ER26-455: new CONE values, the 1.15/0.75 curve, and the 67th percentile E&AS rule **[P]** — [planning parameters, Net CONE sheet note](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx), [Manual 18 Rev. 63](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf).
- 2026-04-29: the current Attachment DD §5.10, Docket ER26-1556, effective date on its page header, extends the collar to 2028/29 and 2029/30 at the same ICAP values **[P]** — [OATT](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf).
- 2026-06-27: new §10B adds a Non-Curtailment Charge for DR and PRD outside PAIs from 2028/29, Docket ER26-2319 **[P]** — same source.
- 2026-07-14: the 2028/29 BRA also cleared short, the second auction in a row more than one point below the IRM. The Attachment DD §16 trigger needs three in a row **[P]** — [BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf).
- 2026-09-29: FERC accepted the Reliability Backstop Procurement (RBP), a one-time procurement, suspended it five months to 2027-02-28 subject to refund, and set a paper hearing and a §206 proceeding (ER26-3380, EL26-108) **[P]** — [FERC order](https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9154/20260929-er26-3380-000.pdf).
- 2026-10-29: PJM announced an amended RBP, which it filed on 2026-11-09 as ER27-454 (filing date corrected 2026-12-28 **[P]** — [PJM answer, 2026-12-22, p.1](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf)): launch 2027-03-01, bids close 03-28, target and supply set 04-28, results 05-10, terms up to 15 years, a MW-weighted cap of \$555/MW-day, target about 6,800 MW to be recalculated, costs allocated by Large Load growth from the 2026 actual summer peak to the 2028/29 forecast **[P]** — [PJM Inside Lines](https://insidelines.pjm.com/pjm-files-amended-reliability-backstop-proposal/). Corrected 2026-12-28: the filing sets the initial target at the lesser of the 2028/29 shortfall and the Large Load growth that electric distributors report, so it can come out below 6,831 MW **[P]** — [PJM answer, ER27-454, 2026-12-22, p.4](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20261222-er27-454-000.pdf). Eligible resources must be new and in operation by 2032-06-01 **[P]** — [RBP fact sheet](https://www.pjm.com/-/media/DotCom/about-pjm/newsroom/fact-sheets/reliability-backstop-procurement-fact-sheet.pdf).
- IRAS is Interim Resource Adequacy Service, and the RBP is meant to support it **[P]** — [PJM Inside Lines](https://insidelines.pjm.com/ferc-accepts-pjm-reliability-backstop-proposal/). The 2029/30 VRR points are "subject to adjustment pending FERC acceptance of PJM's IRAS filing in Docket No. ER26-3515" **[P]** — [planning parameters, footnote](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction.xlsx).
- Reference Resource AUCAP factor fell from 79% to 76%, which alone moves the UCAP cap from \$325.00 to \$337.83 with no change in the ICAP cap **[P]** — [parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf).
- PJM WEST is newly modeled for 2029/30, and DOM and ComEd have CETL below CETO: 5,717 against 8,087, and 500 against 696. ComEd's CETL fell 68% **[P]** — same source.

#### Calculation 1.1: Reliability Requirement, IRM and FPR

1. **What it produces.** The target UCAP MW for the RTO and each LDA. Nobody pays it directly. It positions the demand curve, and load pays through the obligation in 1.7.
2. **Formula.** IRM from the study, then FPR, then the requirement:

$$IRM=\left(\frac{ICAP_{portfolio}}{L^{solved}}-1\right)-CBOT$$

$$F_{pool}=\frac{\sum_r AUCAP_r}{\sum_r ICAP_r},\qquad FPR=(1+IRM)\times F_{pool}$$

$$RR_{RTO}=L^{fcst}\times FPR-\sum_{FRR}Oblig+Adj_{EE}-Adj_{PRD}$$

$$RR_{LDA}=UCAP^{int}_{LDA}+CETO_{LDA}-MinInt_{FRR}+Adj_{EE}-Adj_{PRD}$$

   $ICAP_{portfolio}$: installed MW of the assumed fleet. $L^{solved}$: the 50/50 peak that fleet can carry at 0.1 days/year. $CBOT$: Capacity Benefit of Ties, a share of peak set administratively at 1.5%. $L^{fcst}$: 50/50 forecast peak, MW. $Oblig$: FRR entities' UCAP obligation, MW. $Adj_{EE}$: energy efficiency add-back, through 2025/26 only. $Adj_{PRD}$: Price Responsive Demand reduction, MW. $UCAP^{int}_{LDA}$: projected internal capacity, MW. $CETO$: Capacity Emergency Transfer Objective, the imports the LDA needs, MW.
3. **Source.** Manual 18 Rev. 63 (effective 2026-09-24) §2.4.1 and §2.4.2. Manual 20A Rev. 3 (effective 2026-06-24) §2.9 to §2.11. 2026 ELCC/RRS (2026-10-30) Equations 1 to 3 **[P]** — [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf), [Manual 20A](https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf), [ELCC/RRS](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf). The IRM is ICAP terms and the FPR is UCAP terms: "The IRM and FPR represent the same level of required reserves but are expressed in different terms of capacity value" **[P]** — [parameters report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-planning-period-parameters-for-base-residual-auction-report.pdf).
4. **Across markets.** MISO uses a seasonal UCAP PRM from its LOLE study. NYISO's IRM is set by the NYSRC, then locational requirements (LCRs). ISO-NE's is the Installed Capacity Requirement. California sets a PRM by decision. SPP sets a PRM on LREs. ERCOT has no requirement.
5. **Worked example, real 2029/30 parameters [L].**
   - IRM: (203,004 / 166,521 − 1) − 1.5% = 21.91% − 1.5% = 20.41%, published 20.4%.
   - FPR: 1.204 × 0.7668 = 0.92323, published 0.9232.
   - Requirement: 171,915.5 × 0.9232 = **158,712.4 MW UCAP**, posted 158,712.4.
   - Priced at the collar for a year: 158,712.4 × \$337.83 × 365 = **\$19.57bn**. At the floor, \$10.54bn.
   - LDA identity, ComEd: 22,663 = internal + CETO 696, so internal is 21,967 MW.
6. **Published data.** `2029-2030-planning-period-parameters-for-base-residual-auction.xlsx`, sheet `Planning Parameters`, rows `Installed Reserve Margin (IRM)`, `Pool-Wide Accredited UCAP Factor`, `Forecast Pool Requirement (FPR)`, `Preliminary Forecast Peak Load`, `Reliability Requirement`, `Reliability Requirement adjusted for FRR`, `CETO`, `CETL`.
7. **Turkish counterpart.** None. Turkey sets no reserve target in the capacity mechanism. The closest item is EMRA's yearly budget, where Art. 7(2)(a) lists the size of the capacity to be added or preserved as one of six criteria, with no formula **[P]** — [Capacity Regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf). PJM sets MW and lets price follow. Turkey sets TL and lets MW follow.

#### Calculation 1.2: Gross CONE, E&AS offset and Net CONE

1. **What it produces.** The cost anchor of the VRR curve. Net CONE also sets the Non-Performance Charge Rate. Nobody pays it directly.
2. **Formula.**

$$CONE_{a,y}=CONE_{a,y-1}\times(1+\Delta I_{a,y}),\qquad CONE_{5,y}=CONE_{5,y-1}\times(1+\Delta I_{5,y})\times ALF_y$$

$$\Delta I=0.15\,\Delta QCEW_{2371}+0.10\,\Delta PPI_{materials}+0.46\,\Delta PPI_{turbines}+0.29\,\Delta GDPdeflator$$

$$CONE_{RTO}=\frac15\sum_{a=1}^{5}CONE_a,\qquad EAS_{RTO}=P_{67}\{EAS_z\}$$

$$NetCONE^{ICAP}=\frac{CONE_{RTO}-EAS_{RTO}}{365},\qquad NetCONE^{UCAP}=\frac{NetCONE^{ICAP}}{R_{ref}}$$

   $a$: one of five CONE Areas. $ALF$: asset life factor for Area 5 (1.025, 1.054 and 1.088 for 2029/30 to 2031/32). $\Delta I$: 12-month composite index change. $EAS_z$: zonal net energy and ancillary revenue of the reference resource, in \$/MW-yr ICAP, each the average of three simulations on forward prices shaped by three historical years. $P_{67}$: 67th percentile across zones. $R_{ref}$: Accredited UCAP factor of the Reference Resource. The Reference Resource is "a combustion turbine (CT) generating station, configured with a single General Electric Frame 7HA turbine".
3. **Source.** Manual 18 Rev. 63 §3.3.1 to §3.3.3, and Attachment DD §5.10(a)(iv), (v), (v-1) **[P]** — [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf), [OATT](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf). Quote: "the 67th percentile of all of the calculated zonal Net E&AS Revenue Offsets".
4. **Across markets.** MISO: an advanced CT, zonal CONE, E&AS not netted in CONE itself **[P]** — [BPM-011 §6.3, Appendix R](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip). NYISO: since May 2025, a 2-hour battery rather than a CT **[S-IMM]**. ISO-NE: FCA 18 CONE \$14.220 and Net CONE \$9.078/kW-month **[P]**. ERCOT: planning CONE \$140/kW-yr, legacy \$105 for the PNM test **[S-IMM]**.
5. **Worked example, real 2029/30 parameters [L].**
   - Areas: 218,000 × 1.03045 = 224,638; 222,000 × 1.02624 = 227,824; 215,000 × 1.02994 = 221,437; 216,000 × 1.03098 = 222,691; 248,000 × 1.05808 × 1.025 = 268,964.
   - Mean of five: **\$233,111/MW-yr**, posted 233,111.
   - 67th percentile of 21 zonal offsets, linear interpolation: **\$137,559/MW-yr**, posted 137,559.
   - Net CONE: (233,111 − 137,559) / 365 = **\$261.786/MW-day ICAP**, posted 261.786.
   - UCAP: 261.786 / 0.76 = **\$344.46/MW-day**, posted 344.46.
6. **Published data.** Same workbook, sheet `Net CONE`: `Gross CONE, $/MW-Day, UCAP Price`, `Forward Net E&AS Revenue Offset, $/MW-Year, ICAP`, `Net CONE, $/MW-Day, ICAP Price`, `Net CONE, $/MW-Day, UCAP Price`.
7. **Turkish counterpart.** SMB (sabit maliyet bileşeni) is the closest to Gross CONE, DMB to the marginal cost, and TMB = SMB + DMB. TMB − PTF plays the role of a missing-money gap in eq. (3) **[P]** — [Capacity Regulation, Art. 8, 11](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf). Differences: SMB is in TL/MWh, not per MW-year. It is set by source type by Board decision and indexed monthly to exchange rate, PPI and transmission charges. There is no forward revenue simulation, because PTF is observed hour by hour after the fact.

#### Calculation 1.3: The VRR curve and the collar

1. **What it produces.** The demand curve for the auction. It sets the clearing price jointly with supply.
2. **Formula, 2028/29 and 2029/30.** With $CONE$ and $EAS$ in \$/MW-day ICAP:

$$P_1=\frac{\max(1.15\,CONE-0.75\,EAS,\;0.2\,CONE)}{R_{ref}},\qquad Q_1=0.99\,RR$$

$$P_2=0.5\,P_1,\qquad Q_2=1.015\,RR$$

$$P_3=0,\qquad Q_3=1.06\,RR$$

$$\overline P=\min\left(\frac{256.75}{R_{ref}},P_1\right),\qquad \underline P=\frac{138.25}{R_{ref}}$$

$$VRR(Q)=\begin{cases}\overline P & Q\le Q_a\\[4pt] P_1-\dfrac{P_1-P_2}{Q_2-Q_1}(Q-Q_1) & Q_a<Q\le Q_2\\[8pt] P_2\,\dfrac{Q_3-Q}{Q_3-Q_2} & Q_2<Q\le Q_c\\[8pt] \underline P & Q>Q_c\end{cases}$$

   $Q_a$ is where the cap meets the sloped line and $Q_c$ where the floor does. For an LDA, substitute its own $RR$, $CONE$ and $EAS$.
3. **Source.** Attachment DD §5.10(a)(i), page header "Effective Date: 4/29/2026 - Docket #: ER26-1556-000", and Manual 18 Rev. 63 §3.4 **[P]** — [OATT](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf), [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf). Quote: "the lesser of \$256.75/MW-day ICAP divided by the applicable ELCC Class Rating for the Reference Resource or the value of point 1". From 2030/31 the tariff drops the collar.
   Earlier shapes: 2025/26 used the greater of CONE or 1.5 × Net CONE at 98.9%, 0.75 × Net CONE at 101.6%, zero at 106.8%. 2026/27 and 2027/28 used the greater of CONE or 1.75 × Net CONE at 99%, 0.75 × Net CONE at 101.5%, zero at 104.5% **[P]** — same sources.
4. **Across markets.** NYISO uses one straight line through Net CONE and a zero crossing. MISO and ISO-NE scale a convex marginal-reliability curve. PJM's is a piecewise-linear administered shape, not a computed reliability value.
5. **Worked example, real 2029/30 RTO [L].**
   - CONE 233,111 / 365 = 638.660; EAS 137,559 / 365 = 376.874 (ICAP).
   - Point 1: (1.15 × 638.660 − 0.75 × 376.874) / 0.76 = (734.459 − 282.655) / 0.76 = \$594.48 at 0.99 × 158,712.4 = 157,125 MW. The 0.2 × CONE branch gives only 127.732 before the division.
   - Point 2: \$297.24 at 161,093 MW, posted 297.24 at 161,093.
   - Point 3: \$0 at 168,235 MW.
   - Cap: 256.75 / 0.76 = \$337.83, meeting the line at 157,125 + (594.48 − 337.83) / 297.24 × 3,968 = 160,551 MW, posted 160,551.
   - Floor: 138.25 / 0.76 = \$181.91, meeting the line at 161,093 + (297.24 − 181.91) / 297.24 × 7,142 = 163,864 MW, posted 163,864.
   - Price at exactly the requirement: uncapped 594.48 − 0.4 × 297.24 = \$475.58, capped **\$337.83**. So the collar binds at the target itself, not only in deep shortage.
   Across all 35 curves the largest errors are \$0.007/MW-day and 0.1 MW.
6. **Published data.** `Planning Parameters` rows `Point (a) UCAP Price, $/MW-Day` to `Point (d)`, and `Point (a) UCAP Level, MW` to `Point (d)`. Do not read posted point (b) as the kink. If the cap is already below $P_2$, as in EMAAC, the kink is gone and PJM's (b) is the floor intersection, (c) is $Q_3$ at the floor, and (d) is blank. The same labels repeat further down in a PRD block, so a parser that keys on the label alone overwrites them with blanks. That broke my first run.
7. **Turkish counterpart.** None. The nearest administered price rule is the DAM cap, which EPİAŞ's procedure ties to peaker fixed cost, though the cap is in practice a Board number (baseline section 10). PTF forms by surplus maximization with a vertical price cap. The VRR curve is the opposite design: it pays for quantity beyond the target at a falling price.

#### Calculation 1.4: ICAP to Accredited UCAP

1. **What it produces.** The MW a resource may sell. Revenue is UCAP × price, so accreditation is the resource's effective price per installed MW.
2. **Formula.**

$$AUCAP_r=\min\left(CIR_r,\;C_r\times R_c\times PA_r\right)$$

$$PA_r=\frac{\sum_{h,b}\rho_{h,b}\,A_{r,h,b}}{\sum_{h,b}\rho_{h,b}\,A_{c,h,b}}$$

   $C_r$: ICAP for Unlimited resources, Effective Nameplate Capacity for Variable and Limited Duration resources, nominated ICAP for DR (no $PA$). $R_c$: ELCC Class Rating (Calculation 2.2). $PA_r$: ELCC Resource Performance Adjustment. $\rho_{h,b}$: share of system risk in hour $h$ and temperature bin $b$. $A$: average availability of the resource or class. $CIR$: Capacity Interconnection Rights.
3. **Source.** 2026 ELCC/RRS, sections on ELCC Resource Performance Adjustment and Accredited UCAP, Table 23 and footnote 6 **[P]** — [ELCC/RRS](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf). Manual 21B holds the details, which I did not read.
4. **Across markets.** MISO: tiered availability for thermal, ELCC for wind and solar, availability-based direct loss-of-load accreditation expected in 2028. ISO-NE: Qualified Capacity today, MRIC from 2028/29. NYISO: EFORd-style derates times Capacity Accreditation Factors. Turkey: none.
5. **Worked example, illustrative unit, real rating [L].** Gas CC 600 MW ICAP, class 75%, performance adjustment 1.02: 600 × 0.75 × 1.02 = 459.0 MW UCAP. At the 2029/30 cap: 459.0 × \$337.83 × 365 = **\$56.60m/yr**, or \$258.44 per ICAP MW-day.

   The rating turns one UCAP price into very different ICAP prices:

| Class | Rating 2029/30 | \$/ICAP-MW-day at \$337.83 |
|---|---:|---:|
| Nuclear | 96% | 324.32 |
| Coal | 84% | 283.78 |
| Gas CC | 75% | 253.37 |
| Gas CT | 59% | 199.32 |
| 4-hr storage | 57% | 192.56 |
| Onshore wind | 37% | 125.00 |
| Tracking solar | 7% | 23.65 |

6. **Published data.** `29-30-bra-elcc-class-ratings.pdf` (a table of classes), and per-unit values through PJM's member tools. The resource list is in `2029-2030-rpm-existing-resource-list.xlsx`.
7. **Turkish counterpart.** KKO (kapasite kullanım oranı) is a fixed rate by source type, used as a multiplier. Art. 8(7) pays on EAK if it is below installed power, and Art. 5(4) counts capacity as 0 during outages **[P]** — [Capacity Regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf). Difference: KKO is not a reliability value, wind, hydro and solar are simply excluded, and availability is checked after the fact, not priced ahead.

#### Calculation 1.5: Offer caps, ACR and Net ACR

1. **What it produces.** The highest price an existing resource may offer. Without an approved cap an existing unit must offer \$0.
2. **Formula.**

$$ACR=AF\times(AOML+AAE+AFAE+AME+AVE+ATFI+ACC+ACLE)+ARPIR+APIR+CPQR$$

$$MSOC=\max\left(ACR-PPMR,\;CPQR\right)\quad\text{in \$/MW-day UCAP}$$

$$NetACR^{UCAP}=\frac{GrossACR-NetEAS}{f_r},\qquad f_r=R_c\times PA_r$$

   $AF$: Adjustment Factor, 1.10 plus a 10-year Handy-Whitman inflation adjustment. $AOML$: operations and maintenance labor. $AAE$: administrative expenses. $AFAE$: fuel availability, such as firm gas transport and storage. $AME$: maintenance. $AVE$: variable expenses. $ATFI$: taxes, fees and insurance. $ACC$: short-term carrying charges. $ACLE$: corporate level expenses. $ARPIR$: refunds of project investment reimbursements. $APIR$: project investment recovery, $PI\times CRF$. $CPQR$: Capacity Performance Quantifiable Risk. $PPMR$: Projected PJM Market Revenues, a three-year rolling average. All in \$/MW-year before conversion.
3. **Source.** Attachment DD §6.4 (effective 2025-02-21, ER25-785) and §6.8 (effective 2025-03-24, ER25-1022), Manual 18 §5.4 **[P]** — [OATT](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf), [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf). Quote: the cap "shall be the greater of (a) Avoidable Cost Rate for such resource, less the Projected PJM Market Revenues for such resource, or (b) if applicable, the Capacity Performance Quantifiable Risk".

   Default gross ACR, \$/MW-day nameplate **[P]** — [OATT §6.4](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf), [2029/30 file](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-default-gross-acr-values-for-mopr-and-msoc-purposes.xlsx):

| Class | 2026/27 in tariff | 2029/30 posted |
|---|---:|---:|
| Nuclear, single | 591 | 671.68 |
| Nuclear, dual | 537 | 610.31 |
| Coal | 94 | 106.83 |
| Combined Cycle | 113 | 128.43 |
| Combustion Turbine | 52 | 59.10 |
| Steam Oil & Gas | 64 | 72.74 |
| Solar PV | 70 | 79.56 |
| Wind Onshore | 147 | 167.07 |

4. **Across markets.** MISO has IMM reference levels and facility-specific levels. ISO-NE has the Capacity Offer Price Threshold, previously the Dynamic De-List Bid Threshold, \$3.84/kW-month for FCA 18, with a review only above it **[P]**. NYISO has offer floors for new entry and caps on pivotal suppliers, which I did not read. PJM applies the cap when the Three-Pivotal Supplier Test fails, and it failed for the whole RTO in 2028/29.
5. **Worked example, illustrative costs, real default ACR [L].**
   - Default route: gas CC with net E&AS of \$110/MW-day: (128.427 − 110.0) / 0.765 = **\$24.09/MW-day UCAP**.
   - Unit-specific route, \$/MW-yr: AOML 9,000, AAE 2,500, AFAE 6,000, AME 11,000, AVE 1,500, ATFI 2,000, ACC 800, ACLE 700 sum to 33,500. With $AF$ 1.15: 38,525. Adding APIR 3,000 and CPQR 4,000 gives ACR 45,525, or \$124.73/MW-day.
   - Net of \$35,000 market revenue: 10,525 / 365 = \$28.84 ICAP, and / 0.765 = **\$37.69/MW-day UCAP**.
6. **Published data.** Default gross ACR workbooks per delivery year. Unit-specific caps are confidential. The IMM publishes aggregate offer analysis (not read here).
7. **Turkish counterpart.** There are no capacity offers. The nearest is the DGP offer rule: up-offers at or above PTF, and a 50% band for non-hydro plants under Decision 14910 (baseline section 2). Turkey's SMB plays both parts, since it is the cost estimate and the payment, so it needs no separate mitigation.

#### Calculation 1.6: Auction clearing and locational prices

1. **What it produces.** Cleared MW per offer and a Resource Clearing Price per LDA. Resources receive RCP × cleared UCAP × days.
2. **Formula, my reduced form of the tariff text.**

$$\max_{x,d}\;\sum_j P_j d_j-\sum_i o_i x_i$$

$$\text{s.t.}\quad\sum_i x_i-\sum_j d_j=0\quad(\lambda)$$

$$\sum_{i\in L}x_i\ge RR_L-CETL_L\quad(\mu_L),\qquad 0\le x_i\le\overline x_i,\quad 0\le d_j\le\overline d_j$$

$$RCP_L=\lambda+\sum_{L'\supseteq L}\mu_{L'}$$

   $x_i$: cleared MW of offer $i$ at offer price $o_i$. $d_j$: cleared MW on VRR step $j$ at price $P_j$. $CETL$: Capacity Emergency Transfer Limit. $\mu$: the Locational Price Adder. Summer and winter seasonal offers must match, and a minimum-MW offer may produce make-whole.
3. **Source.** Attachment DD §5.12(a), effective 2024-05-31, Docket ER26-1099: "to minimize the cost of satisfying the reliability requirements across the PJM Region, regardless of whether the quantity clearing the Base Residual Auction is above or below the applicable target quantity" **[P]** — [OATT](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf). The LP above is mine, not PJM's published formulation.
4. **Across markets.** MISO publishes its LP (Appendix M, below). ISO-NE moves from a descending clock to a sealed bid for the first ACA. NYISO clears a monthly spot curve.
5. **Worked example, illustrative, solved by HiGHS [L].** Offers: LDA 300 MW at \$50, 200 at \$180, 150 at \$260; rest of RTO 900 at \$40, 400 at \$150, 300 at \$300. VRR steps: 1,000 MW at \$320, 200 at \$250, 200 at \$180, 200 at \$80, 100 at \$10. $RR_L$ 650, CETL 200, so 450 MW must clear inside the LDA.
   - Cleared: LDA 300 + 150, rest of RTO 900 + 50, total 1,400 MW.
   - $\lambda$ = **\$150**, set by the rest-of-RTO offer.
   - $\mu$ = **\$30**, the local \$180 offer is marginal inside the LDA.
   - RCP: rest of RTO \$150, LDA **\$180**.
   Note the clearing is not a merit-order walk: 150 MW of \$180 clears while 350 MW of \$150 stays out.
6. **Published data.** `2028-2029-bra-results.xlsx`, `2028-2029-bra-supply-curves.pdf`, report Table 3: `Offered MW`, `Cleared MW`, `System Marginal Price`, `Locational Price Adder`, `RCP for Capacity Performance Resources`.
7. **Turkish counterpart.** PTF (baseline section 1). Both maximize surplus, and both use shadow-price logic. PTF is a daily MIQP with block paradoxes and one national price in normal operation. RPM is a linear annual clearing with explicit locational constraints. The nearest thing to the LDA adder in Turkey is zone pricing under DUY Art. 58 to 60, which does not normally separate.

#### Calculation 1.7: What load pays

1. **What it produces.** The Locational Reliability Charge paid by each LSE, daily, billed weekly.
2. **Formula.**

$$DailyUCAP_{LSE}=OPL_{LSE}\times SF_z\times FPR$$

$$LRC_{LSE,d}=DailyUCAP_{LSE}\times FZCP_z$$

   $OPL$: Obligation Peak Load, MW, uploaded by the EDC. $SF_z$: Final Zonal RPM Scaling Factor. $FZCP_z$: Final Zonal Capacity Price, \$/MW-day, from the BRA and incremental auctions. Capacity Transfer Rights credit back the locational rent, and had no value in 2028/29 because no LDA separated.
3. **Source.** Manual 18 Rev. 63 §7.5 and §9.2.1: "All LSEs pay a Locational Reliability Charge equal to their Daily Unforced Capacity Obligation in a zone times the applicable Final Zonal Capacity Price" **[P]** — [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf).
4. **Across markets.** MISO: Final PRMR × ACP for what was not self-supplied. NYISO: monthly spot cost of the UCAP obligation. ISO-NE: the capacity load obligation. California and SPP: no central charge, since each load-serving entity meets its own requirement.
5. **Worked example, illustrative LSE [L].** OPL 1,000 MW × 0.9650 × 0.9401 = 907.2 MW. Charge: 907.2 × \$325 = \$294,839/day, **\$107.6m/yr**. At a 60% load factor, that is **\$20.47/MWh**.
6. **Published data.** Zonal scaling factors and capacity prices in each auction's results workbook. LSE charges appear in PJM billing, which needs a member login.
7. **Turkish counterpart.** The capacity budget enters the transmission tariff (Art. 5(3)), so it reaches users as a regulated grid charge, not by a peak obligation. The closer analogy for allocation is YEKDEM's ÖYO share (baseline section 7), which is energy-based. PJM charges by contribution to peak, which rewards peak reduction. Turkey has no such signal.

#### Calculation 1.8: Capacity Resource Deficiency Charge

1. **What it produces.** A daily charge on a seller whose resource no longer has enough UCAP to cover its RPM commitment.
2. **Formula.**

$$Charge_d=DDR\times Shortage_d$$

$$DDR=\begin{cases}WARCP & \text{part caused by a lower AUCAP factor}\\ WARCP+\max(0.2\,WARCP,\;\$20) & \text{the remainder}\end{cases}$$

   $WARCP$: the party's Weighted Average Resource Clearing Price for the resource, \$/MW-day. $Shortage_d$: Daily RPM Commitment Shortage, MW UCAP.
3. **Source.** Manual 18 Rev. 63 §9.1.3, with the AUCAP-factor rule from the 2026/27 Delivery Year (ER25-2002) **[P]** — [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf). Quote: "the higher of 0.2*party's Weighted Average Resource Clearing Price for such resource or \$20/MW-day".
4. **Across markets.** MISO's nearest is the Capacity Replacement Non-Compliance Charge after 31 days of outage. ISO-NE sells CSO through reconfiguration, which ends under CAR-PD.
5. **Worked example, illustrative [L].** WARCP \$325, 50 MW short, 30 MW of it from a lower AUCAP factor: rates \$325 and \$390. 30 × 325 + 20 × 390 = **\$17,550/day**, \$526,500 over 30 days.
6. **Published data.** None public by unit. It appears in member billing. WARCP follows from the auction clearing prices.
7. **Turkish counterpart.** None directly. The nearest is Art. 12 of the Capacity Regulation, which claws back payments made to a plant that did not meet the conditions, with interest **[P]** — [Capacity Regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf). PJM's is a daily rate on a MW gap, Turkey's a refund.

#### Other PJM mechanics

- **Reliability Backstop triggers.** Attachment DD §16.3: three consecutive BRAs more than one point below the IRM, or Base Load commitments below minimum load for three consecutive BRAs. Terms up to 15 years. PJMSettlement is the counterparty **[P]** — [OATT](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf). The 2027/28 BRA tripped the investigation under §16.2 and §16.3(a)(ii) **[P]** — [shortfall paper](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2027-2028/2027-2028-bra-reserve-target-shortfall-report.pdf).
- **Results check [L].** 138,317.8 × \$325 × 365 = \$16.41bn, reported \$16.4bn. Shortfall × price = \$0.81bn, reported \$0.8bn. (149,181.6 / 0.7834) / 165,954 − 1 = 14.7%, reported 14.7%.

#### Code and output: PJM

```python
#!/usr/bin/env python3
"""D. PJM RPM: rebuild every published number we can from the tariff formulas."""
import sys
import warnings
import numpy as np
from openpyxl import load_workbook
from scipy.optimize import linprog

warnings.filterwarnings("ignore")
S = sys.argv[1]


def sheet(path, name):
    wb = load_workbook(path, data_only=True, read_only=False)
    return wb[name]


def rows(ws):
    out = {}
    for r in ws.iter_rows(values_only=True):
        if r[0] is not None:
            out.setdefault(str(r[0]).strip(), list(r[1:]))   # first block only: the PRD block reuses the labels
    return out


def curve(rr, cone, eas, cap, floor):
    """Attachment DD 5.10(a)(i), 2028/29 and 2029/30 rule. cone, eas, cap, floor in UCAP $/MW-day."""
    p1 = max(1.15 * cone - 0.75 * eas, 0.2 * cone)
    q1, q2, q3 = rr * 0.99, rr * 1.015, rr * 1.06
    p2 = 0.5 * p1
    top = min(cap, p1)

    def qat(p):                      # quantity on the sloped lines at price p
        if p >= p2:
            return q1 + (p1 - p) / (p1 - p2) * (q2 - q1)
        return q2 + (p2 - p) / p2 * (q3 - q2)
    # PJM posts the corners of the curve that survive the collar, in order:
    # the cap line ends at a; the kink is kept only if it lies strictly between floor and cap;
    # then the floor intersection, then the end of the original curve at the floor price.
    pts = [(top, q1 if top == p1 else qat(top))]
    if flo_lt := (floor < p2 < top):
        pts.append((p2, q2))
    pts.append((floor, qat(floor)))
    pts.append((floor, q3))
    return p1, pts


for dy, name in [("2029/30", "pjm_pp2930"), ("2028/29", "pjm_pp2829")]:
    print(f"\n=== {dy} planning parameters ===")
    wsP = sheet(f"{S}/dl/{name}/file.xlsx", "Planning Parameters")
    R = rows(wsP)
    get = lambda k: [x for x in R[k] if x is not None]
    irm = get("Installed Reserve Margin (IRM)")[0]
    pool = get("Pool-Wide Accredited UCAP Factor")[0]
    ref = get("Reference Resource AUCAP Factor")[0]
    fpr = get("Forecast Pool Requirement (FPR)")[0]
    peak = get("Preliminary Forecast Peak Load")[0]
    capI = get("Price Cap ($/MW-ICAP)")[0]
    floI = get("Price Floor ($/MW-ICAP)")[0]
    print(f"FPR: (1+{irm}) x {pool} = {(1+irm)*pool:.5f}  posted {fpr}")
    print(f"Reliability Requirement: {peak} x {fpr} = {peak*fpr:,.1f}  posted {get('Reliability Requirement')[0]:,.1f}")
    cap, flo = capI / ref, floI / ref
    print(f"cap {capI}/{ref} = {cap:.2f}; floor {floI}/{ref} = {flo:.2f}")
    # column positions from the LDA header row, so blank cells cannot shift a value
    cols = None
    for r in wsP.iter_rows(values_only=True):
        if r[1] == "RTO" and "MAAC" in [str(x) for x in r]:
            cols = {str(v).strip(): j for j, v in enumerate(r) if v is not None and j > 0}
            break
    hdr = list(cols)
    at = lambda k, l: R[k][cols[l] - 1]
    errs = []
    for l in hdr:
        rr = at("Reliability Requirement adjusted for FRR", l)
        cone, eas = at("Gross CONE, $/MW-Day (UCAP Price)", l), at("E&AS Value, $/MW-Day (UCAP Price)", l)
        p1, pts = curve(rr, cone, eas, cap, flo)
        pa, pb = at("Point (a) UCAP Price, $/MW-Day", l), at("Point (b) UCAP Price, $/MW-Day", l)
        qa, qb, qc = (at(f"Point ({x}) UCAP Level, MW", l) for x in "abc")
        a, b, c = pts[0], pts[1], pts[2]
        errs.append((max(abs(a[0] - pa), abs(b[0] - pb)), max(abs(a[1] - qa), abs(b[1] - qb), abs(c[1] - qc)), l, p1, a, b, pa, pb, qa, qb, qc))
        if l == "RTO":
            print(f"RTO: point1 {p1:.2f} at {rr*.99:,.0f}; a {a[0]:.2f}@{a[1]:,.0f} (posted {pa:.2f}@{qa:,.0f}); "
                  f"b {b[0]:.2f}@{b[1]:,.0f} (posted {pb:.2f}@{qb:,.0f}); c {c[0]:.2f}@{c[1]:,.0f} (posted {qc:,.0f})")
    print(f"curves {len(errs)}: max price error ${max(e[0] for e in errs):.3f}/MW-day; max quantity error {max(e[1] for e in errs):.1f} MW")
    for e in sorted(errs, key=lambda x: -x[1])[:4]:
        print(f"   {e[2]}: price err {e[0]:.3f}, qty err {e[1]:.1f}; p1 {e[3]:.2f}; mine a {e[4][1]:,.1f} b {e[5][0]:.2f}@{e[5][1]:,.1f}; posted a {e[8]:,.1f} b {e[7]:.2f}@{e[9]:,.1f} c {e[10]:,.1f}")

print("\n=== 2029/30 CONE and Net CONE ===")
ws = sheet(f"{S}/dl/pjm_pp2930/file.xlsx", "Net CONE")
area, zone = {}, {}
for r in ws.iter_rows(values_only=True):
    k = str(r[0]).strip() if r[0] else ""
    v = [x for x in r[1:] if x is not None]
    if k.startswith("CONE Area") and len(v) >= 3 and isinstance(v[0], (int, float)):
        area[k] = v
    elif k in {"AE", "DPL", "JCPL", "PE", "PSEG", "RECO", "BGE", "PEPCO", "METED", "PENELEC", "PPL", "AEP", "APS", "ATSI",
               "DAYTON", "DEOK", "DLCO", "DOM", "EKPC", "OVEC", "COMED"}:
        nums = [x for x in v if isinstance(x, (int, float))]
        zone[k] = nums
    elif k == "RTO":
        rto = v
for k, v in area.items():
    print(f"  {k}: {v[0]:,} x {v[1]:.5f} = {v[0]*v[1]:,.0f}  posted {v[2]:,.0f}")
c5 = area["CONE Area 5"]
print(f"  Area 5 with asset-life factor: {c5[0]:,} x {c5[1]:.5f} x 1.025 = {c5[0]*c5[1]*1.025:,.0f}  (posted {c5[2]:,.0f})"
      if abs(c5[0]*c5[1]-c5[2]) > 1 else "")
avg = np.mean([v[2] for v in area.values()])
print(f"  RTO CONE = mean of 5 areas = {avg:,.0f}  posted {rto[1]:,.0f}")
eas_icap = [z[-5] if len(z) >= 5 else None for z in zone.values()]
print("  zones with E&AS:", len(eas_icap))
ez = np.array([z[1] for z in zone.values()], dtype=float)
print(f"  67th percentile of {len(ez)} zonal E&AS (linear interpolation) = {np.percentile(ez, 67):,.0f}; posted RTO {rto[3]:,.0f}")
print(f"  Gross CONE UCAP = {avg:,.0f}/365/{0.76} = {avg/365/.76:.2f}  posted 840.34")
e = rto[3]
print(f"  Net CONE ICAP = ({avg:,.0f}-{e:,.0f})/365 = {(avg-e)/365:.3f}  posted 261.786; UCAP = {(avg-e)/365/.76:.2f}  posted 344.46")

print("\n=== Step-by-step values quoted in the notes ===")
print(f"PRD reconciles the 2027/28 shortfall: 6,517 + 106.5 = {6517+106.5:,.1f}; FERC says 6,623")
print(f"IRM before ties: 203,004/166,521 - 1 = {203004/166521-1:.2%}")
cone_d, eas_d = 233111 / 365, 137559 / 365
print(f"CONE {cone_d:.3f}, EAS {eas_d:.3f} $/MW-day ICAP; 1.15 x CONE {1.15*cone_d:.3f}; 0.75 x EAS {0.75*eas_d:.3f}; 0.2 x CONE {0.2*cone_d:.3f}")
rr_ = 158712.4
p1_ = (1.15 * cone_d - 0.75 * eas_d) / 0.76
p2_ = 0.5 * p1_
print(f"Point 1 {p1_:.2f} at {.99*rr_:,.1f}; Point 2 {p2_:.2f} at {1.015*rr_:,.1f}; Point 3 at {1.06*rr_:,.1f}")
print(f"width Q2-Q1 {(1.015-.99)*rr_:,.1f}; Q3-Q2 {(1.06-1.015)*rr_:,.1f}")
print(f"price at the requirement, uncapped: {p1_ - (rr_-.99*rr_)/((1.015-.99)*rr_)*(p1_-p2_):.2f}")
print(f"literal reading of point 2, dividing twice: {p2_/0.76:.2f}")

print("\n=== Requirement in dollars and LDA identity (2029/30) ===")
print(f"IRM check: (203,004/166,521 - 1) - 1.5% = {(203004/166521-1)-0.015:.4%}")
print(f"RR priced at cap: 158,712.4 x 337.83 x 365 = ${158712.4*337.83*365/1e9:.2f}bn; at floor ${158712.4*181.91*365/1e9:.2f}bn")
print(f"COMED: RR 22,663 = internal UCAP + CETO 696 -> internal {22663-696:,}; CETL 500 < CETO 696: ratio {500/696:.3f}")
print(f"DOM: RR 30,742.5; CETO 8,087; CETL 5,717; ratio {5717/8087:.3f}")

print("\n=== 2028/29 BRA result checks ===")
cleared, frr, rr_ = 138317.8, 10863.8, 156013
print(f"total procured {cleared+frr:,.1f}; shortfall {rr_-cleared-frr:,.1f} (report 6,831.3)")
print(f"value {cleared}*325*365 = ${cleared*325*365/1e9:.2f}bn (report $16.4bn); missing MW x price = ${(rr_-cleared-frr)*325*365/1e9:.2f}bn (report $0.8bn)")
print(f"reserve margin {(cleared+frr)/.7834/165954-1:.1%} (report 14.7%)")
print(f"simulated uncapped RTO price 554.72 vs my point 1: {1.15*776.14-0.75*450.448:.2f}")
print(f"simulated uncapped COMED price 776.69 vs my COMED point 1: {1.15*860.07-0.75*283.19:.2f}")
print(f"value gap uncapped vs actual: {29.7-16.4:.1f}bn (report $13.3bn)")

print("\n=== Accredited UCAP and revenue (illustrative unit) ===")
icap, rating, pa_ = 600, 0.75, 1.02
u = icap * rating * pa_
print(f"Gas CC {icap} MW ICAP x class {rating} x perf adj {pa_} = {u:.1f} MW UCAP")
print(f"2029/30 at cap: {u:.1f} x 337.83 x 365 = ${u*337.83*365/1e6:.2f}m; per ICAP MW-day {u*337.83/icap:.2f}")
print("same MW across classes at 337.83/MW-day UCAP, $/ICAP-MW-day:")
for k, r in [("Nuclear", .96), ("Coal", .84), ("Gas CC", .75), ("Gas CT", .59), ("4-hr storage", .57), ("Onshore wind", .37), ("Tracking solar", .07)]:
    print(f"  {k:15s} rating {r:.0%}  {r*337.83:7.2f}")

print("\n=== Market Seller Offer Cap (illustrative, 2029/30) ===")
gross = 128.427                      # default gross ACR, combined cycle, $/MW-day nameplate
eas_u = 110.0                        # illustrative 3-year net E&AS, $/MW-day nameplate
fac = 0.75 * 1.02
print(f"default route: ({gross} - {eas_u}) / {fac:.3f} = {(gross-eas_u)/fac:.2f} $/MW-day UCAP")
acr = dict(AOML=9000, AAE=2500, AFAE=6000, AME=11000, AVE=1500, ATFI=2000, ACC=800, ACLE=700)
base = sum(acr.values())
adj = 1.10 + 0.05                    # 1.10 plus an illustrative Handy-Whitman escalation
arpir, apir, cpqr = 0, 3000, 4000
A = adj * base + arpir + apir + cpqr
print(f"unit-specific: {adj:.2f} x {base:,} = {adj*base:,.0f}; + {arpir} + {apir:,} + {cpqr:,} = {A:,.0f} $/MW-yr = {A/365:.2f} $/MW-day")
rev = 35000
print(f"net of market revenues {rev:,}: {A-rev:,.0f}/365 = {(A-rev)/365:.2f} $/MW-day ICAP = {(A-rev)/365/fac:.2f} $/MW-day UCAP")

print("\n=== Load side (illustrative LSE, 2028/29) ===")
opl, scal, fpr = 1000, 0.9650, 0.9401
ob = opl * scal * fpr
print(f"daily UCAP obligation {opl} x {scal} x {fpr} = {ob:.1f} MW; charge {ob:.1f} x 325 = ${ob*325:,.0f}/day = ${ob*325*365/1e6:.1f}m/yr")
lf = 0.6
print(f"at a {lf:.0%} load factor that is ${ob*325*365/(opl*8760*lf):.2f}/MWh")

print("\n=== Non-Performance Charge ===")
for dy, nc, cp in [("2028/29", 257.297, 325.00), ("2029/30", 261.786, 337.83)]:
    days = 365
    h = nc * days / 30
    print(f"{dy}: rate = {nc} x {days}/30 = ${h:,.2f}/MW-h = ${h/12:.2f}/MW-interval")
print(f"Elliott check: RTO rate 250.69/interval x 12 = {250.69*12:,.2f}/MWh; implied Net CONE ICAP {250.69*12*30/365:.2f}")
print(f"Elliott: $1,799,604,549 = ${1799604549/1e6:,.1f}m; / 277 intervals = ${1799604549/277/1e6:.2f}m per interval; / 250.69 = {1799604549/277/250.69:,.0f} MW mean final shortfall")
print(f"Elliott charges vs RPM credits: 1.80/3.97 = {1.80/3.97:.0%}; on shortfall units 1.80/2.17 = {1.80/2.17:.0%}")
rate = 257.297 * 365 / 30 / 12
ucap = 500
BR = (118500 + 3000 + 500) / 137000
print(f"\nBR = (118,500 + 3,000 + 500)/137,000 = {BR:.4f}")
exp = ucap * BR
act = 120
sf = exp - act
print(f"expected {ucap} x {BR:.4f} = {exp:.2f} MW; actual {act}; shortfall {sf:.2f}")
print(f"one interval: {sf:.2f} x {rate:.2f} = ${sf*rate:,.0f}")
n = 24 * 12
print(f"{n} intervals: ${sf*rate*n/1e6:.2f}m")
lim = 1.5 * 325 * ucap * 365
print(f"annual limit 1.5 x 325 x {ucap} x 365 = ${lim/1e6:.2f}m; full-year auction revenue ${325*ucap*365/1e6:.2f}m")
print(f"intervals to reach the limit at full outage: {lim/(ucap*BR*rate):,.0f} = {lim/(ucap*BR*rate)/12:.0f} h")
pool = sf * rate * n
print("bonus: 2,000 MW of bonus performance system-wide, unit X over-performs by 150 MW:")
print(f"  share 150/2000 of a pool of $240,000,000: ${150/2000*240e6/1e6:.1f}m")
print(f"Non-Curtailment Charge (DR, non-PAI event, 2028/29 on): 50% x {rate:.2f} = {rate/2:.2f}/MW-interval")
wa = 325.0
ddr = wa + max(.2 * wa, 20)
print(f"\nDaily deficiency rate: remainder {wa} + max(0.2 x {wa}, 20) = {ddr:.2f}; AUCAP-factor portion {wa:.2f}")
print(f"50 MW short, 30 MW from a lower AUCAP factor: 30 x {wa:.2f} + 20 x {ddr:.2f} = ${30*wa+20*ddr:,.0f}/day; 30 days ${(30*wa+20*ddr)*30:,.0f}")

print("\n=== Small clearing LP (illustrative, solved with HiGHS) ===")
# RTO demand steps, an LDA with a local requirement and import limit
offers = [("LDA a", "L", 300, 50), ("LDA b", "L", 200, 180), ("LDA c", "L", 150, 260), ("ROTO a", "R", 900, 40),
          ("ROTO b", "R", 400, 150), ("ROTO c", "R", 300, 300)]
demand = [(1000, 320), (200, 250), (200, 180), (200, 80), (100, 10)]      # RTO VRR steps: MW, $/MW-day
LDA_REQ, CETL = 650, 200
no, nd = len(offers), len(demand)
c = [o[3] for o in offers] + [-d[1] for d in demand]
Aeq = [[1] * no + [-1] * nd]
beq = [0]
Aub = [[-1 if o[1] == "L" else 0 for o in offers] + [0] * nd]
bub = [-(LDA_REQ - CETL)]
bounds = [(0, o[2]) for o in offers] + [(0, d[0]) for d in demand]
res = linprog(c, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method="highs")
sys_price = -res.eqlin.marginals[0] if res.eqlin.marginals[0] < 0 else res.eqlin.marginals[0]
adder = -res.ineqlin.marginals[0]
print("cleared offers:", {offers[i][0]: round(res.x[i], 1) for i in range(no)})
print("cleared demand steps:", [round(x, 1) for x in res.x[no:]])
print(f"system marginal price {sys_price:.2f}; locational price adder {adder:.2f}; LDA price {sys_price+adder:.2f}")
print(f"LDA internal cleared {sum(res.x[i] for i in range(no) if offers[i][1]=='L'):.1f} >= {LDA_REQ}-{CETL}")
print(f"surplus objective {-res.fun:,.0f}")
```

Output **[L]**:

```text

=== 2029/30 planning parameters ===
FPR: (1+0.204) x 0.7668 = 0.92323  posted 0.9232
Reliability Requirement: 171915.5 x 0.9232 = 158,712.4  posted 158,712.4
cap 256.75/0.76 = 337.83; floor 138.25/0.76 = 181.91
RTO: point1 594.48 at 157,125; a 337.83@160,551 (posted 337.83@160,551); b 297.24@161,093 (posted 297.24@161,093); c 181.91@163,864 (posted 163,864)
curves 18: max price error $0.006/MW-day; max quantity error 0.1 MW
   PJM WEST: price err 0.001, qty err 0.1; p1 556.64; mine a 82,060.3 b 278.32@82,494.7; posted a 82,060.2 b 278.32@82,494.7 c 83,761.6
   DAYTON: price err 0.002, qty err 0.1; p1 519.36; mine a 3,836.8 b 259.68@3,865.4; posted a 3,836.7 b 259.68@3,865.4 c 3,916.7
   ATSI-Cleveland: price err 0.001, qty err 0.1; p1 549.90; mine a 5,265.6 b 274.95@5,295.5; posted a 5,265.7 b 274.95@5,295.5 c 5,374.9
   DEOK: price err 0.002, qty err 0.1; p1 528.40; mine a 5,553.8 b 264.20@5,592.1; posted a 5,553.7 b 264.20@5,592.1 c 5,669.3

=== 2028/29 planning parameters ===
FPR: (1+0.2) x 0.7834 = 0.94008  posted 0.9401
Reliability Requirement: 165953.5 x 0.9401 = 156,012.9  posted 156,012.9
cap 256.75/0.79 = 325.00; floor 138.25/0.79 = 175.00
RTO: point1 554.72 at 143,698; a 325.00@146,703 (posted 325.00@146,703); b 277.36@147,326 (posted 277.36@147,326); c 175.00@149,737 (posted 149,737)
curves 17: max price error $0.007/MW-day; max quantity error 0.1 MW
   RTO: price err 0.002, qty err 0.1; p1 554.72; mine a 146,703.1 b 277.36@147,326.3; posted a 146,703.0 b 277.36@147,326.3 c 149,736.8
   PS: price err 0.000, qty err 0.1; p1 750.42; mine a 11,079.2 b 175.00@11,274.4; posted a 11,079.2 b 175.00@11,274.5 c 11,502.2
   EMAAC: price err 0.000, qty err 0.1; p1 708.73; mine a 31,810.7 b 175.00@32,405.5; posted a 31,810.8 b 175.00@32,405.6 c 33,099.5
   COMED: price err 0.000, qty err 0.1; p1 776.69; mine a 23,326.9 b 175.00@23,723.5; posted a 23,327.0 b 175.00@23,723.5 c 24,186.2

=== 2029/30 CONE and Net CONE ===
  CONE Area 1: 218,000 x 1.03045 = 224,638  posted 224,638
  CONE Area 2: 222,000 x 1.02624 = 227,824  posted 227,824
  CONE Area 4: 216,000 x 1.03098 = 222,691  posted 222,691
  CONE Area 3: 215,000 x 1.02994 = 221,437  posted 221,437
  CONE Area 5: 248,000 x 1.05808 = 262,404  posted 268,964
  Area 5 with asset-life factor: 248,000 x 1.05808 x 1.025 = 268,964  (posted 268,964)
  RTO CONE = mean of 5 areas = 233,111  posted 233,111
  zones with E&AS: 21
  67th percentile of 21 zonal E&AS (linear interpolation) = 137,559; posted RTO 137,559
  Gross CONE UCAP = 233,111/365/0.76 = 840.34  posted 840.34
  Net CONE ICAP = (233,111-137,559)/365 = 261.786  posted 261.786; UCAP = 344.46  posted 344.46

=== Step-by-step values quoted in the notes ===
PRD reconciles the 2027/28 shortfall: 6,517 + 106.5 = 6,623.5; FERC says 6,623
IRM before ties: 203,004/166,521 - 1 = 21.91%
CONE 638.660, EAS 376.874 $/MW-day ICAP; 1.15 x CONE 734.459; 0.75 x EAS 282.655; 0.2 x CONE 127.732
Point 1 594.48 at 157,125.3; Point 2 297.24 at 161,093.1; Point 3 at 168,235.1
width Q2-Q1 3,967.8; Q3-Q2 7,142.1
price at the requirement, uncapped: 475.58
literal reading of point 2, dividing twice: 391.10

=== Requirement in dollars and LDA identity (2029/30) ===
IRM check: (203,004/166,521 - 1) - 1.5% = 20.4089%
RR priced at cap: 158,712.4 x 337.83 x 365 = $19.57bn; at floor $10.54bn
COMED: RR 22,663 = internal UCAP + CETO 696 -> internal 21,967; CETL 500 < CETO 696: ratio 0.718
DOM: RR 30,742.5; CETO 8,087; CETL 5,717; ratio 0.707

=== 2028/29 BRA result checks ===
total procured 149,181.6; shortfall 6,831.4 (report 6,831.3)
value 138317.8*325*365 = $16.41bn (report $16.4bn); missing MW x price = $0.81bn (report $0.8bn)
reserve margin 14.7% (report 14.7%)
simulated uncapped RTO price 554.72 vs my point 1: 554.72
simulated uncapped COMED price 776.69 vs my COMED point 1: 776.69
value gap uncapped vs actual: 13.3bn (report $13.3bn)

=== Accredited UCAP and revenue (illustrative unit) ===
Gas CC 600 MW ICAP x class 0.75 x perf adj 1.02 = 459.0 MW UCAP
2029/30 at cap: 459.0 x 337.83 x 365 = $56.60m; per ICAP MW-day 258.44
same MW across classes at 337.83/MW-day UCAP, $/ICAP-MW-day:
  Nuclear         rating 96%   324.32
  Coal            rating 84%   283.78
  Gas CC          rating 75%   253.37
  Gas CT          rating 59%   199.32
  4-hr storage    rating 57%   192.56
  Onshore wind    rating 37%   125.00
  Tracking solar  rating 7%    23.65

=== Market Seller Offer Cap (illustrative, 2029/30) ===
default route: (128.427 - 110.0) / 0.765 = 24.09 $/MW-day UCAP
unit-specific: 1.15 x 33,500 = 38,525; + 0 + 3,000 + 4,000 = 45,525 $/MW-yr = 124.73 $/MW-day
net of market revenues 35,000: 10,525/365 = 28.84 $/MW-day ICAP = 37.69 $/MW-day UCAP

=== Load side (illustrative LSE, 2028/29) ===
daily UCAP obligation 1000 x 0.965 x 0.9401 = 907.2 MW; charge 907.2 x 325 = $294,839/day = $107.6m/yr
at a 60% load factor that is $20.47/MWh

=== Non-Performance Charge ===
2028/29: rate = 257.297 x 365/30 = $3,130.45/MW-h = $260.87/MW-interval
2029/30: rate = 261.786 x 365/30 = $3,185.06/MW-h = $265.42/MW-interval
Elliott check: RTO rate 250.69/interval x 12 = 3,008.28/MWh; implied Net CONE ICAP 247.26
Elliott: $1,799,604,549 = $1,799.6m; / 277 intervals = $6.50m per interval; / 250.69 = 25,916 MW mean final shortfall
Elliott charges vs RPM credits: 1.80/3.97 = 45%; on shortfall units 1.80/2.17 = 83%

BR = (118,500 + 3,000 + 500)/137,000 = 0.8905
expected 500 x 0.8905 = 445.26 MW; actual 120; shortfall 325.26
one interval: 325.26 x 260.87 = $84,850
288 intervals: $24.44m
annual limit 1.5 x 325 x 500 x 365 = $88.97m; full-year auction revenue $59.31m
intervals to reach the limit at full outage: 766 = 64 h
bonus: 2,000 MW of bonus performance system-wide, unit X over-performs by 150 MW:
  share 150/2000 of a pool of $240,000,000: $18.0m
Non-Curtailment Charge (DR, non-PAI event, 2028/29 on): 50% x 260.87 = 130.44/MW-interval

Daily deficiency rate: remainder 325.0 + max(0.2 x 325.0, 20) = 390.00; AUCAP-factor portion 325.00
50 MW short, 30 MW from a lower AUCAP factor: 30 x 325.00 + 20 x 390.00 = $17,550/day; 30 days $526,500

=== Small clearing LP (illustrative, solved with HiGHS) ===
cleared offers: {'LDA a': 300.0, 'LDA b': 150.0, 'LDA c': 0.0, 'ROTO a': 900.0, 'ROTO b': 50.0, 'ROTO c': 0.0}
cleared demand steps: [1000.0, 200.0, 200.0, 0.0, 0.0]
system marginal price 150.00; locational price adder 30.00; LDA price 180.00
LDA internal cleared 450.0 >= 650-200
surplus objective 320,500
```

The script takes the scratch path as its argument and expects `dl/pjm_pp2930/file.xlsx` and `dl/pjm_pp2829/file.xlsx`, the two planning-parameter workbooks linked above.

### Inferences
- **The collar is doing most of the pricing.** At the 2029/30 requirement the uncapped curve pays \$475.58 and the collar \$337.83, and 2028/29 simulated at \$554.72 against \$325. Since both simulated prices equal Point 1 exactly, supply ran past the top of the curve. The auction's price stopped being informative about the marginal offer: it is an administered number, in ICAP terms the same \$256.75 for four auctions.
- **The UCAP cap moves for an accounting reason.** The \$325 to \$337.83 rise is a lower CT accreditation, not a policy change. A trader should watch \$256.75 / $R_{ref}$, not the headline.
- **A lower reference rating raises the price everyone receives per UCAP MW, while lowering their UCAP.** The two partly cancel for a CT by design, but not for a nuclear unit whose rating did not fall. Winter risk share shifts therefore transfer money between classes. This is the most tradable part of the calculation.
- **Shortage now has two prices.** The RPM cap and the RBP's \$555/MW-day ceiling differ by about \$230/MW-day for equivalent UCAP. Whether that discount persists depends on the amended filing.
- **Parsing warning for a data product.** PJM's point (b) changes meaning by LDA, and the label repeats. A Tideseed-style wrapper needs a curve model, not a row reader, much like eptr2 needed period-aware logic for imbalance prices.

### Gaps
- The FERC order in ER26-1556 itself: I read its effect in the tariff and parameters, not the order, and could not open `ferc.gov`. PJM's order directory path needs a numeric folder I could not derive.
- IRAS: I confirmed only the name and that it may change the 2029/30 VRR points. The content of ER26-3515 and whether FERC acted are unconfirmed.
- The 2029/30 report's introduction cites ER25-1357 while its later pages cite ER26-1556. The tariff header says ER26-1556. Its text also gives 5,963 MW and 5,693 MW for the same load increase; 171,916 − 165,954 = 5,962, so the second is a typo.
- **Open discrepancy.** §5.10 point (2) reads "[0.5 times the price calculated for point 1] divided by (the applicable ELCC Class Rating of the Reference Resource)". Read literally that divides twice and gives \$391.10. PJM's posted \$297.24 divides once. I follow PJM's numbers.
- Manual 21B (performance adjustment detail), incremental auction demand curves, MOPR detail, and the supply stack, whose curve exists only as a PDF image.
- 2026/27 and 2027/28 third incremental auction results were not reviewed.

## How is ELCC calculated, how do LOLE, LOLH and EUE relate, and what does 1-in-10 mean? Work a small ELCC example with real numbers in code.

### Takeaway
LOLE counts days with any shortage, LOLH counts hours, and EUE counts MWh, and in PJM's 2029/30 study they stand at 0.1 days, 0.377 hours and 2,183.7 MWh per year. I reproduced all three, their seasonal splits and all 21 class ratings from PJM's own files. An ELCC class rating is the EUE reduction from 100 MW of the class divided by the reduction from 100 MW of perfect capacity, and it can be approximated to within 1.8 points on average simply by asking how available each class was during the simulated shortfall hours.

### Cited Findings

#### Calculation 2.1: LOLE, LOLH, EUE and 1-in-10

1. **What it produces.** The reliability metrics behind every requirement and rating. Nobody pays them. They set quantities.
2. **Formula.** For scenarios $s$, hours $h$, days $d$, with margin $M_{s,h}$ = supply minus load in MW and scenario probability $p_s$:

$$LOLE=\sum_s p_s\sum_d \mathbb 1\left[\exists h\in d:\;M_{s,h}<0\right]\quad\text{[days/year]}$$

$$LOLH=\sum_s p_s\sum_h \mathbb 1\left[M_{s,h}<0\right]\quad\text{[hours/year]}$$

$$EUE=\sum_s p_s\sum_h\max(-M_{s,h},0)\quad\text{[MWh/year]}$$

$$EUE^{port}=\frac{EUE^{solved}}{L^{solved}/L^{fcst}}$$

   $p_s=1/(32\times13\times100)=1/41{,}600$: 32 weather years, 13 weather rotations, 100 resource performance draws per day. $EUE^{solved}$: EUE with load scaled until LOLE = 0.1. $L^{solved}$, $L^{fcst}$: solved and forecast 50/50 peaks. The criterion is "a LOLE criterion of 1 day in 10 years, or 0.1 days per year".
3. **Source.** Manual 20A Rev. 3 §1.2, §1.3, §2.4, §2.5 **[P]** — [Manual 20A](https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf). 2026 ELCC/RRS Tables 21, 22, 24 to 26 **[P]** — [ELCC/RRS](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf). Scenario count: "32 x 13 x 100 (41,600)". LDAs use a different test: "a normalized EUE criterion of 40% times Portfolio EUE times Annual Energy Normalizing Factor".
4. **Across markets.**
   - PJM: annual 0.1 days/year, winter-weighted by result.
   - MISO: 0.1 days/year with seasonal minimums of 0.01 in non-summer seasons. The appendix states "1-day-in-10 for Summer and 1-day-in-100 for other seasons" **[P]** — [BPM-011 r35](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip).
   - ISO-NE under CAR-SA: .10 LOLE split administratively, .05 to summer and .05 to winter **[P]** — [CAR-SA deck](https://www.iso-ne.com/static-assets/documents/100039/a04a_mc-rc-tc_2026_09_08-10_overview_summary_design_updates.pdf).
   - ERCOT: 0.1 **events** per year, not days, plus duration under 12 hours and magnitude below rotatable load, each with a 1.00% exceedance tolerance **[P]** — [16 TAC §25.508, LII copy](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508).
5. **Worked example, recomputed from PJM's real records [L].** `29-30-info-for-loss-of-load-hours.xlsx` lists every simulated lost hour. Each row carries weight 1/41,600.

| Metric | From the file | Published |
|---|---:|---:|
| Lost hours | 15,684 | |
| Event days | 4,153 | |
| LOLH = 15,684 / 41,600 | 0.3770 h/yr | 0.377 |
| LOLE = 4,153 / 41,600 | 0.0998 d/yr | 0.1 |
| EUE at solved peak = Σ(−Margin) / 41,600 | 2,120.0 MWh/yr | |
| EUE × 171,530 / 166,521 | **2,183.7 MWh/yr** | 2,183.7 |
| Winter share of LOLE, LOLH, EUE | 77.9%, 89.4%, 96.3% | 77.9%, 89.4%, 96.3% |
| Summer share of LOLE, LOLH, EUE | 22.1%, 10.6%, 3.7% | 22.1%, 10.6%, 3.7% |

   How they relate, on these numbers:

$$\frac{LOLH}{LOLE}=\frac{0.377}{0.0998}=3.78\ \text{h per event day},\qquad\frac{EUE}{LOLH}=\frac{2{,}120}{0.377}=5{,}623\ \text{MW mean depth}$$

   Priced: Net CONE of \$344.46/MW-day UCAP is \$125,728/MW-yr, and a perfect MW avoids 0.4529 MWh a year, so one avoided MWh costs **\$277,606** at the 2029/30 criterion.

   **What 1-in-10 means in this study** **[L]**:
   - It does not mean one blackout every ten years. 3,589 of 41,600 simulated years have any shortage, or 8.63%, and those years average 1.16 event days.
   - The median event day peaks at 3,818 MW short, the worst at 32,304 MW. PJM's mean lost hour has load 161,736 MW against 132,178 unlimited, 8,237 variable, 7,398 limited-duration and 8,301 DR.
   - EUE is 2.14 parts per million of 992.9 TWh of annual energy.
   - Weather year 1993/94 alone is 24.4% of LOLE. Hours cluster at 18:00 to 19:00 in summer (88.5%) and at 06:00 to 08:00 and 18:00 to 19:00 in winter.
   - Worth stressing: LOLE is fixed at 0.1 **by construction**. Load is scaled until it holds. So LOLE tells you nothing about tightness year to year. LOLH rose from 0.348 to 0.377 and EUE from 1,793.5 to 2,183.7 between 2028/29 and 2029/30 at the same LOLE **[P]**.
6. **Published data.** PJM: `2026-pjm-elcc-rrs.pdf` Tables 24 to 26, `29-30-info-for-loss-of-load-hours.xlsx` columns `Weight`, `Margin`, `LOLEFlag`, `Load`, `TotalUnlimitedOutput`, `TotalVariableOutput`, `TotalLimitedDurationAndCombinationOutput`, `DROutput`, `PlannedOutagesMW`, `ActualTimeStampPerfDay`. MISO: `PY 2026-2027 LOLE Study Report`, Table ES-2.
7. **Turkish counterpart.** None published. Neither the capacity regulation nor eptr2 holds a LOLE, LOLH or EUE. The nearest realized quantities are the outage feeds (`mms`, `planned-outages`, `unplanned-outages`) and any TEİAŞ supply-security study, none of which is a probabilistic adequacy target. This is the largest conceptual gap between the two systems.

#### Calculation 2.2: ELCC class rating

1. **What it produces.** The percentage that converts installed MW to Accredited UCAP in Calculation 1.4, so it sets each class's capacity revenue.
2. **Formula.**

$$R_c=\frac{EUE^{port}-EUE^{+100\,MW\,c}}{EUE^{port}-EUE^{+100\,MW\,perfect}}$$

   "Perfect" is "an Unlimited Resource with no outages". The class is added with its own hourly availability: "if in a given hour an ELCC Class was modeled as being 40% available in the IRM run, then in that hour only 40 megawatt of the 100 megawatt added will be modeled as available". This is a **marginal** rating, taken at the criterion with the full fleet present. A class with no rating of its own gets a resource-specific ELCC by the same ratio.
3. **Source.** Manual 20A Rev. 3 §2.6, §2.7 **[P]** — [Manual 20A](https://www.pjm.com/-/media/DotCom/documents/manuals/m20a.pdf). 2026 ELCC/RRS "LOLP Model and ELCC Class Ratings" and Table 25 **[P]** — [ELCC/RRS](https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf). Limited resources dispatch in this order: Demand Resources, 10-hour, 8-hour and 6-hour Storage, Hydropower with Non-Pumped Storage, Solar-Storage (4-hour) Hybrids Open-Loop, then Closed-Loop, then 4-hour Storage. Marginal ELCC applies from 2025/26 **[P]** — [BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf).
4. **Across markets.**
   - MISO: seasonal ELCC for wind, used as accreditation. "Solar ELCC is not used for accreditation and is only used for calculating Resource Adequacy Requirements" **[P]** — [LOLE report](https://cdn.misoenergy.org/PY%202026-2027%20LOLE%20Study%20Report728909.pdf). Existing solar uses hours ending 15 to 17 **[S-IMM]**.
   - ISO-NE: the same logic is called rMRI, and accredited capacity is $MRIC=rMRI\times MCap$ **[P]** — [CAR-SA deck](https://www.iso-ne.com/static-assets/documents/100039/a04a_mc-rc-tc_2026_09_08-10_overview_summary_design_updates.pdf).
   - NYISO: Capacity Accreditation Factors by class and location.
5. **Worked examples, three levels.**

   **(a) Exact arithmetic on PJM's Table 25, 2029/30 [L].** Base EUE 2,183.7. Perfect: 2,183.70 − 2,138.41 = 45.29 MWh. Onshore wind: 2,183.70 − 2,166.83 = 16.87, so 16.87 / 45.29 = **37.2%**, published 37%. All 21 classes round to the published rating, with zero mismatches:

| Class | ΔEUE, MWh | Rating | Published |
|---|---:|---:|---:|
| Perfect | 45.29 | 100.0% | 100% |
| Nuclear | 43.33 | 95.7% | 96% |
| Diesel | 41.68 | 92.0% | 92% |
| Demand Resource | 40.55 | 89.5% | 90% |
| Coal | 38.17 | 84.3% | 84% |
| Waste to Energy Steam | 37.46 | 82.7% | 83% |
| Oil CT | 36.64 | 80.9% | 81% |
| Gas CT Dual Fuel | 34.34 | 75.8% | 76% |
| 10-hr storage | 34.58 | 76.4% | 76% |
| Steam | 34.08 | 75.2% | 75% |
| Gas CC | 33.75 | 74.5% | 75% |
| 8-hr storage | 31.20 | 68.9% | 69% |
| 6-hr storage | 30.03 | 66.3% | 66% |
| Offshore wind | 29.25 | 64.6% | 65% |
| Gas CT | 26.79 | 59.2% | 59% |
| 4-hr storage | 25.62 | 56.6% | 57% |
| Landfill | 22.55 | 49.8% | 50% |
| Onshore wind | 16.87 | 37.2% | 37% |
| Intermittent hydro | 15.57 | 34.4% | 34% |
| Tracking solar | 3.37 | 7.4% | 7% |
| Fixed solar | 2.83 | 6.2% | 6% |

   **(b) First principles from PJM's raw series [L].** For each of the 15,684 lost hours, PJM's file names the historical timestamp that supplied fleet performance. I looked up each class's availability at that timestamp, using 1 − forced outage − ambient derate for unlimited classes and the class output for variable classes, and computed $\sum w\min(100\,a_c,S)$ over lost hours, divided by the same sum for perfect capacity.

| Class | My estimate | PJM rating | Summer lost hours | Winter lost hours |
|---|---:|---:|---:|---:|
| Nuclear | 96.3% | 96 | 97.4% | 96.1% |
| Diesel | 92.3% | 92 | | |
| Coal | 86.0% | 84 | 88.0% | 85.6% |
| Waste to Energy | 83.8% | 83 | | |
| Oil CT | 81.7% | 81 | | |
| Gas CT Dual | 76.8% | 76 | | |
| Steam | 76.9% | 75 | | |
| Gas CC | 75.9% | 75 | 96.2% | 73.4% |
| Gas CT | 61.0% | 59 | 97.2% | 56.6% |
| Landfill | 50.0% | 50 | | |
| Intermittent hydro | 43.0% | 34 | | |
| Onshore wind | 36.3% | 37 | 9.3% | 39.2% |
| Tracking solar | 4.0% | 7 | 19.2% | 2.2% |
| Fixed solar | 2.8% | 6 | | |

   Mean absolute gap 1.8 points, correlation 0.996. The published series rebuild PJM's own output columns with correlations of 0.976 (unlimited) and 0.987 (variable). Hydro is the outlier for a known reason: Manual 20A models intermittent hydro by year-matching, not by the performance draw.

   **(c) A small study from scratch, solved with brentq and checked with HiGHS [L].** Real inputs: PJM's unshifted per-unit load for the 13 delivery years 2012/13 to 2024/25, and PJM's class outage, derate, wind and solar series at the same timestamps. Rotation A is the unshifted one: only it puts the December 2022 peak on 2022-12-24 08:00, which is Winter Storm Elliott. Illustrative: PJM's 2029/30 mix divided by 170 and packed into 13 thermal units. The outage table is an exact convolution, so there is no sampling error.

   Steps, with $x_t$ the thermal capacity needed in hour $t$, $C$ the random available thermal capacity, $S_t$ the fleet's correlated swing:

$$x_t=L_t-W_t-PV_t-DR-Imports-S_t+Planned$$

$$LOLP_t=P(C<x_t),\quad EUE_t=E[(x_t-C)^+],\quad LOLE=\sum_{days}P\left(C<\max_{t\in d}x_t\right)$$

   Solved load so LOLE = 0.1000: median peak 833.3 MW, LOLH 0.8644 h/yr, EUE 32.27 MWh/yr, 8.64 hours per event day, mean depth 37.3 MW, probability of any event in a year 8.88%. Then 10 MW added:

| Class | ΔEUE, MWh | Marginal EUE rating | LOLE load-carrying rating | PJM |
|---|---:|---:|---:|---:|
| Perfect | 7.693 | 100.0% | 100.0% | |
| Nuclear | 7.486 | 97.3% | 98.1% | 96 |
| Coal | 6.861 | 89.2% | 90.9% | 84 |
| Gas CC | 6.589 | 85.7% | 94.3% | 75 |
| Gas CT | 5.839 | 75.9% | 91.1% | 59 |
| 4-hr storage | 3.429 | 44.6% | 74.8% | 57 |
| Onshore wind | 2.416 | 31.4% | 20.8% | 37 |
| Tracking solar | 0.785 | 10.2% | 8.6% | 7 |

   In dollars, at the 2029/30 cap, 10 MW of tracking solar at the marginal rating earns 10 × 0.102 × \$337.83 × 365 = **\$125,774/yr**, and 10 MW of 4-hr storage earns 10 × 0.446 × \$337.83 × 365 = **\$549,953/yr**.

   Block saturation, average rating as the block grows, LOLE-based: solar 8.6%, 5.6%, 4.1%, 3.3% at +10, +50, +100, +200 MW. 4-hr storage 74.8%, 71.7%, 58.8%, 46.4%. On the 20 worst days a HiGHS LP dispatch of the existing long-duration class matched the bisection heuristic to 0.000 MW.

   **Limits of (c), stated plainly.** It is a teaching model.
   - The mini fleet needs a 38.8% reserve margin against PJM's 20.4%, mainly because one 190 MW unit is 19% of the system.
   - I also ran it at full PJM size. That run does **not** replicate PJM: solved peak 150,845 MW against 166,521 MW, and all LOLE fell in weather year 2013/14, because 13 date-locked years have no resampling. Its ratings for nuclear (95.8%), coal (84.6%) and CC (70.9%) are near PJM's, but its wind (42.6%) and solar (0.8%) rest on one event. It should not be cited as validation. Parts (a) and (b) are the validated results.
   - Wind's saturation series in the mini run is not monotonic, for the same reason, so I do not report it.
6. **Published data.** `29-30-bra-elcc-class-ratings.pdf`, `2026-pjm-elcc-rrs.pdf` Tables 3 and 25, `preliminary-elcc-class-ratings-for-period-dy28-dy42-elcc.pdf`. Inputs: `29-30-hourly-load-scenarios.xlsx` (columns `A1993` to `M2024`), `29-30-variable-classes-hourly-time-series.xlsx` (`ONSHORE_WIND`, `SOLAR_FIXED`, `SOLAR_TRACKING`, `LANDFILL_INTERMITTENT`, `HYDRO_INTERMITTENT`), `29-30-unlimited-classes-hourly-time-series-forced-outage.xlsx` (`FO_RATE_*`), `...-ambient-derate.xlsx` (`Ambient_RATE_*`), `29-30-assumed-resource-mix.xlsx`.
7. **Turkish counterpart.** KKO, again. The regulation's example values for the 2024 add-on budget were 40% for gas and 55% for domestic coal (Provisional Art. 2) **[P]** — [Capacity Regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf). KKO is a utilization assumption inside a cost calculation. ELCC is a reliability value measured against a risk model. A Turkish gas plant's KKO does not fall if winter gas risk rises. PJM's Gas CT rating fell from 67% to 59% in one year for exactly that reason **[P]**.

#### Code and output: ELCC

```python
#!/usr/bin/env python3
"""A. Recompute PJM 2029/30 LOLE, LOLH, EUE from PJM's own loss-of-load-hours file,
and recompute every ELCC class rating in Table 25 of the 2026 ELCC/RRS report."""
import sys
import numpy as np
import pandas as pd

df = pd.read_pickle(sys.argv[1])
W = 1 / 41600                       # 32 weather years x 13 rotations x 100 performance draws
SOLVED, FORECAST = 166_521, 171_530  # Table 24 and Table 2, 2026 ELCC/RRS
df["unserved"] = -df["Margin"]
df["month"] = pd.to_datetime(df["Date"]).dt.month
df["season"] = np.where(df["month"].isin([11, 12, 1, 2, 3, 4]), "winter", "summer")

n_hours = len(df)
days = df.groupby(["Year", "Rotation", "Replication", "DayOfDeliveryYear"]).agg(
    season=("season", "first"), hrs=("unserved", "size"), mwh=("unserved", "sum"), peak=("unserved", "max"))
LOLH = n_hours * W
LOLE = len(days) * W
EUE_solved = df["unserved"].sum() * W
EUE_adj = EUE_solved / (SOLVED / FORECAST)

print(f"rows (loss-of-load hours)      {n_hours:,}")
print(f"event days                     {len(days):,}")
print(f"LOLH   {LOLH:.4f} h/yr     published 0.377")
print(f"LOLE   {LOLE:.4f} d/yr     published 0.1")
print(f"EUE at solved peak             {EUE_solved:,.1f} MWh/yr")
print(f"EUE / ({SOLVED}/{FORECAST}) = {EUE_adj:,.1f} MWh/yr   published 2,183.7")

print("\nseasonal shares (published LOLE 22.1/77.9, LOLH 10.6/89.4, EUE 3.7/96.3)")
for s in ["summer", "winter"]:
    d = days[days.season == s]
    print(f"  {s}: LOLE {len(d)*W/LOLE:6.1%}  LOLH {d.hrs.sum()*W/LOLH:6.1%}  EUE {d.mwh.sum()*W/EUE_solved:6.1%}")

print("\nhow the three metrics relate")
print(f"  hours per event day  LOLH/LOLE  = {LOLH/LOLE:.2f} h")
print(f"  MWh per event day    EUE/LOLE   = {EUE_solved/LOLE:,.0f} MWh")
print(f"  mean depth           EUE/LOLH   = {EUE_solved/LOLH:,.0f} MW")
print(f"  median event-day peak shortfall = {days.peak.median():,.0f} MW; max = {days.peak.max():,.0f} MW")
print(f"  P(any loss in a year): scenarios with any event = "
      f"{df.groupby(['Year','Rotation','Replication']).ngroups:,} of 41,600 = "
      f"{df.groupby(['Year','Rotation','Replication']).ngroups*W:.4f}")
try:
    L = pd.read_pickle(sys.argv[2])
    energy = L.values.sum() / L.shape[1] * SOLVED
    print(f"  annual energy at solved peak {energy/1e6:,.1f} TWh; EUE share {EUE_solved/energy*1e6:.2f} ppm; "
          f"load factor {energy/(SOLVED*8760):.3f}")
except Exception as e:
    print("  energy skipped", e)
print("  event days by weather year (top 6):")
print((days.groupby(level="Year").size() * W / LOLE).sort_values(ascending=False).head(6).round(3).to_string())

# ---- Table 25 (2029/2030): EUE in class run; ratings recomputed from the reductions
base = 2183.7
t25 = {"Perfect": 2138.41, "Onshore Wind": 2166.83, "Offshore Wind": 2154.45, "Fixed-Tilt Solar": 2180.87,
       "Tracking Solar": 2180.33, "Landfill": 2161.15, "Intermittent Hydro": 2168.13, "4-hr Storage": 2158.08,
       "6-hr Storage": 2153.67, "8-hr Storage": 2152.50, "10-hr Storage": 2149.12, "Demand Resource": 2143.15,
       "Coal": 2145.53, "Diesel": 2142.02, "Gas CC": 2149.95, "Gas CT": 2156.91, "Gas CT Dual": 2149.36,
       "Nuclear": 2140.37, "Steam": 2149.62, "Waste Steam": 2146.24, "Oil CT": 2147.06}
pub = {"Perfect": 100, "Onshore Wind": 37, "Offshore Wind": 65, "Fixed-Tilt Solar": 6, "Tracking Solar": 7,
       "Landfill": 50, "Intermittent Hydro": 34, "4-hr Storage": 57, "6-hr Storage": 66, "8-hr Storage": 69,
       "10-hr Storage": 76, "Demand Resource": 90, "Coal": 84, "Diesel": 92, "Gas CC": 75, "Gas CT": 59,
       "Gas CT Dual": 76, "Nuclear": 96, "Steam": 75, "Waste Steam": 83, "Oil CT": 81}
perfect = base - t25["Perfect"]
print(f"\nperfect 100 MW lowers EUE by {perfect:.2f} MWh, i.e. {perfect/100:.4f} MWh per MW; LOLH is {LOLH:.3f}")
nc = 344.46 * 365
print(f"priced: Net CONE ${nc:,.0f}/UCAP-MW-yr / {perfect/100:.4f} MWh per MW-yr = ${nc/(perfect/100):,.0f} per MWh avoided")
print("class, reduction, recomputed rating, published")
bad = 0
for k, v in t25.items():
    r = (base - v) / perfect
    ok = round(r * 100) == pub[k]
    bad += not ok
    print(f"  {k:20s} {base-v:6.2f}  {r:6.1%}  {pub[k]}%{'' if ok else '  <-- differs'}")
print("mismatches:", bad)
```

```text
rows (loss-of-load hours)      15,684
event days                     4,153
LOLH   0.3770 h/yr     published 0.377
LOLE   0.0998 d/yr     published 0.1
EUE at solved peak             2,120.0 MWh/yr
EUE / (166521/171530) = 2,183.7 MWh/yr   published 2,183.7

seasonal shares (published LOLE 22.1/77.9, LOLH 10.6/89.4, EUE 3.7/96.3)
  summer: LOLE  22.1%  LOLH  10.6%  EUE   3.7%
  winter: LOLE  77.9%  LOLH  89.4%  EUE  96.3%

how the three metrics relate
  hours per event day  LOLH/LOLE  = 3.78 h
  MWh per event day    EUE/LOLE   = 21,236 MWh
  mean depth           EUE/LOLH   = 5,623 MW
  median event-day peak shortfall = 3,818 MW; max = 32,304 MW
  P(any loss in a year): scenarios with any event = 3,589 of 41,600 = 0.0863
  annual energy at solved peak 992.9 TWh; EUE share 2.14 ppm; load factor 0.681
  event days by weather year (top 6):
Year
0     0.244
20    0.122
2     0.105
21    0.102
18    0.096
13    0.056

perfect 100 MW lowers EUE by 45.29 MWh, i.e. 0.4529 MWh per MW; LOLH is 0.377
priced: Net CONE $125,728/UCAP-MW-yr / 0.4529 MWh per MW-yr = $277,606 per MWh avoided
class, reduction, recomputed rating, published
  Perfect               45.29  100.0%  100%
  Onshore Wind          16.87   37.2%  37%
  Offshore Wind         29.25   64.6%  65%
  Fixed-Tilt Solar       2.83    6.2%  6%
  Tracking Solar         3.37    7.4%  7%
  Landfill              22.55   49.8%  50%
  Intermittent Hydro    15.57   34.4%  34%
  4-hr Storage          25.62   56.6%  57%
  6-hr Storage          30.03   66.3%  66%
  8-hr Storage          31.20   68.9%  69%
  10-hr Storage         34.58   76.4%  76%
  Demand Resource       40.55   89.5%  90%
  Coal                  38.17   84.3%  84%
  Diesel                41.68   92.0%  92%
  Gas CC                33.75   74.5%  75%
  Gas CT                26.79   59.2%  59%
  Gas CT Dual           34.34   75.8%  76%
  Nuclear               43.33   95.7%  96%
  Steam                 34.08   75.2%  75%
  Waste Steam           37.46   82.7%  83%
  Oil CT                36.64   80.9%  81%
mismatches: 0
```

```python
#!/usr/bin/env python3
"""B. Risk-weighted class availability from PJM's own files.
For every simulated loss-of-load hour PJM names the historical timestamp that supplied the
fleet's performance. Look up each class's availability at that timestamp and average it.
That average, relative to perfect capacity, is a first-principles estimate of the ELCC class rating."""
import sys
import warnings
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
S = sys.argv[1]
W = 1 / 41600


def load(name):
    d = pd.read_excel(f"{S}/dl/{name}/file.xlsx", engine="openpyxl")
    d = d.rename(columns={d.columns[0]: "ts"})
    d["ts"] = pd.to_datetime(d["ts"])
    return d.set_index("ts")


var = load("elcc_var")
fo = load("elcc_fo")
ad = load("elcc_ad")
var.to_pickle(f"{S}/calc/var.pkl"); fo.to_pickle(f"{S}/calc/fo.pkl"); ad.to_pickle(f"{S}/calc/ad.pkl")
print("var", var.shape, list(var.columns)); print("fo", list(fo.columns)); print("ad", list(ad.columns))

df = pd.read_pickle(f"{S}/calc/lolh.pkl")
df["unserved"] = -df["Margin"]
ts = pd.to_datetime(df["ActualTimeStampPerfDay"])
V = var.reindex(ts).reset_index(drop=True)
F = fo.reindex(ts).reset_index(drop=True)
A = ad.reindex(ts).reset_index(drop=True)
print("timestamps not found:", int(V.iloc[:, 0].isna().sum()))

# 29-30-assumed-resource-mix.xlsx (ENC for variable, ICAP for unlimited)
enc = {"ONSHORE_WIND": 14609, "SOLAR_FIXED": 3136, "SOLAR_TRACKING": 24664,
       "LANDFILL_INTERMITTENT": 144, "HYDRO_INTERMITTENT": 820}
icap = {"Nuclear": 32220, "Coal": 31304, "Gas Combined Cycle": 59922, "Gas Combustion Turbine": 11378,
        "Gas Combustion Turbine Dual": 14205, "Diesel Utility": 328, "Steam": 10284,
        "Waste to Energy Steam": 739, "Oil Fired Combustion Turbine": 2887}

# --- do the published series rebuild PJM's own output columns?
rv = sum(enc[c] * V[c].values for c in enc)
print(f"\nvariable output check: corr {np.corrcoef(rv, df['TotalVariableOutput'])[0,1]:.4f}, "
      f"mean mine {rv.mean():,.0f} vs file {df['TotalVariableOutput'].mean():,.0f}")


def fcol(frame, cls):
    hit = [c for c in frame.columns if c.lower().endswith(cls.lower())]
    return frame[hit[0]].values


avail = {c: 1 - fcol(F, c) - fcol(A, c) for c in icap}
ru = sum(icap[c] * avail[c] for c in icap)
print(f"unlimited output check: corr {np.corrcoef(ru, df['TotalUnlimitedOutput'])[0,1]:.4f}, "
      f"mean mine {ru.mean():,.0f} vs file {df['TotalUnlimitedOutput'].mean():,.0f}")

short = df["unserved"].values
# perfect MW, first-order: EUE falls by min(100, shortfall) in each lost hour
perf = (W * np.minimum(100, short)).sum()
print(f"\nperfect 100 MW, direct hours only: {perf:.2f} MWh at the solved peak; "
      f"scaled to forecast {perf/(166521/171530):.2f}; PJM reports 45.29")

pub = {"ONSHORE_WIND": 37, "SOLAR_FIXED": 6, "SOLAR_TRACKING": 7, "LANDFILL_INTERMITTENT": 50, "HYDRO_INTERMITTENT": 34,
       "Nuclear": 96, "Coal": 84, "Gas Combined Cycle": 75, "Gas Combustion Turbine": 59,
       "Gas Combustion Turbine Dual": 76, "Diesel Utility": 92, "Steam": 75, "Waste to Energy Steam": 83,
       "Oil Fired Combustion Turbine": 81}
rows = []
for c in pub:
    a = V[c].values if c in enc else avail[c]
    hour_wt = np.nanmean(a)                                  # weight every lost hour equally
    eue_wt = np.nansum(a * short) / np.nansum(short)         # weight by depth of shortfall
    d100 = (W * np.minimum(100 * np.nan_to_num(a), short)).sum() / perf  # 100 MW, capped by the shortfall
    rows.append((c, hour_wt, eue_wt, d100, pub[c]))
out = pd.DataFrame(rows, columns=["class", "hour_wtd", "eue_wtd", "dEUE_ratio", "PJM"]).set_index("class")
print(out.round(3).to_string())
x = out["dEUE_ratio"] * 100
print(f"\nmean abs gap to PJM rating: {np.abs(x-out['PJM']).mean():.1f} pts; corr {np.corrcoef(x, out['PJM'])[0,1]:.3f}")

# winter/summer split of class availability
m = pd.to_datetime(df["Date"]).dt.month.values
win = np.isin(m, [11, 12, 1, 2, 3, 4])
print("\nclass availability in lost hours, summer vs winter")
for c in ["ONSHORE_WIND", "SOLAR_TRACKING", "Gas Combined Cycle", "Gas Combustion Turbine", "Coal", "Nuclear"]:
    a = V[c].values if c in enc else avail[c]
    print(f"  {c:30s} summer {np.nanmean(a[~win]):5.1%}  winter {np.nanmean(a[win]):5.1%}")
print("\nhour-of-day of lost hours (share):")
print((df.groupby(np.where(win,'winter','summer'))['HourBeginning'].value_counts(normalize=True).round(3)
       .groupby(level=0).head(5)).to_string())
print("\nmean supply at a lost hour, MW:")
print(df[["Load","TotalUnlimitedOutput","TotalVariableOutput","TotalLimitedDurationAndCombinationOutput","DROutput","PlannedOutagesMW","unserved"]].mean().round(0).to_string())
```

```text
var (113952, 5) ['ONSHORE_WIND', 'SOLAR_FIXED', 'SOLAR_TRACKING', 'LANDFILL_INTERMITTENT', 'HYDRO_INTERMITTENT']
fo ['FO_RATE_Nuclear', 'FO_RATE_Gas Combustion Turbine Dual', 'FO_RATE_Gas Combustion Turbine', 'FO_RATE_Gas Combined Cycle', 'FO_RATE_Steam', 'FO_RATE_Diesel Utility', 'FO_RATE_Coal', 'FO_RATE_Oil Fired Combustion Turbine', 'FO_RATE_Waste to Energy Steam']
ad ['Ambient_RATE_Nuclear', 'Ambient_RATE_Gas Combustion Turbine Dual', 'Ambient_RATE_Gas Combustion Turbine', 'Ambient_RATE_Gas Combined Cycle', 'Ambient_RATE_Steam', 'Ambient_RATE_Diesel Utility', 'Ambient_RATE_Coal', 'Ambient_RATE_Oil Fired Combustion Turbine', 'Ambient_RATE_Waste to Energy Steam']
timestamps not found: 0

variable output check: corr 0.9874, mean mine 6,757 vs file 8,237
unlimited output check: corr 0.9762, mean mine 132,331 vs file 132,178

perfect 100 MW, direct hours only: 37.37 MWh at the solved peak; scaled to forecast 38.50; PJM reports 45.29
                              hour_wtd  eue_wtd  dEUE_ratio  PJM
class                                                           
ONSHORE_WIND                     0.360    0.402       0.363   37
SOLAR_FIXED                      0.028    0.020       0.028    6
SOLAR_TRACKING                   0.040    0.025       0.040    7
LANDFILL_INTERMITTENT            0.498    0.495       0.500   50
HYDRO_INTERMITTENT               0.428    0.433       0.430   34
Nuclear                          0.962    0.961       0.963   96
Coal                             0.859    0.853       0.860   84
Gas Combined Cycle               0.758    0.730       0.759   75
Gas Combustion Turbine           0.609    0.549       0.610   59
Gas Combustion Turbine Dual      0.767    0.736       0.768   76
Diesel Utility                   0.923    0.916       0.923   92
Steam                            0.768    0.750       0.769   75
Waste to Energy Steam            0.837    0.820       0.838   83
Oil Fired Combustion Turbine     0.816    0.802       0.817   81

mean abs gap to PJM rating: 1.8 pts; corr 0.996

class availability in lost hours, summer vs winter
  ONSHORE_WIND                   summer  9.3%  winter 39.2%
  SOLAR_TRACKING                 summer 19.2%  winter  2.2%
  Gas Combined Cycle             summer 96.2%  winter 73.4%
  Gas Combustion Turbine         summer 97.2%  winter 56.6%
  Coal                           summer 88.0%  winter 85.6%
  Nuclear                        summer 97.4%  winter 96.1%

hour-of-day of lost hours (share):
        HourBeginning
summer  19               0.477
        18               0.408
        17               0.061
        20               0.053
        21               0.001
winter  7                0.196
        8                0.142
        18               0.121
        6                0.117
        19               0.099

mean supply at a lost hour, MW:
Load                                        161736.0
TotalUnlimitedOutput                        132178.0
TotalVariableOutput                           8237.0
TotalLimitedDurationAndCombinationOutput      7398.0
DROutput                                      8301.0
PlannedOutagesMW                              1651.0
unserved                                      5623.0
```

```python
#!/usr/bin/env python3
"""C0. Prepare PJM per-unit load scenarios and find what each weather rotation means."""
import sys
import warnings
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
S = sys.argv[1]
d = pd.read_excel(f"{S}/dl/elcc_load/file.xlsx", engine="openpyxl")
d = d.drop(columns=["Hour"])
print(d.shape, list(d.columns[:3]), list(d.columns[-3:]))
d.to_pickle(f"{S}/calc/load.pkl")
letters = sorted({c[0] for c in d.columns})
years = sorted({int(c[1:]) for c in d.columns})
print("rotations", letters, "years", years[0], years[-1], len(years))
pk = d.max()
print("median of annual peak p.u.:", round(pk.median(), 4), " max", round(pk.max(), 3), " min", round(pk.min(), 3))

lo = pd.read_pickle(f"{S}/calc/lolh.pkl")
lo["Date"] = pd.to_datetime(lo["Date"])
lo["base"] = [pd.Timestamp(1993 + int(y), 6, 1) + pd.Timedelta(days=int(dy)) for y, dy in zip(lo["Year"], lo["DayOfDeliveryYear"])]
lo["shift"] = (lo["Date"] - lo["base"]).dt.days
print(lo.groupby("Rotation")["shift"].agg(["min", "max", "count"]).to_string())
# Does the load in the loss-of-load file equal solved peak x per-unit load?
r = lo.sample(5, random_state=1)
for _, x in r.iterrows():
    col = letters[int(x.Rotation)] + str(1993 + int(x.Year))
    print(col, int(x.HourBeginningInYear), round(d[col].iloc[int(x.HourBeginningInYear)], 5),
          round(x.LoadRelativetoSolvedLoad, 5), round(x.Load / x.LoadRelativetoSolvedLoad, 1))
```

```python
#!/usr/bin/env python3
"""C. A small ELCC study from scratch, on real PJM shapes.

Real inputs (all published by PJM for the 2029/30 BRA study):
  per-unit hourly load scenarios; class hourly forced-outage, ambient-derate, wind and solar series.
Illustrative: the fleet is PJM's 2029/30 mix divided by 170, packed into 13 thermal units, so that
the unit outage table can be convolved exactly (2^13 states, no Monte Carlo).

Method
  x(t)      = load - wind - solar - other variable - DR - imports - S(t)      thermal capacity needed
  S(t)      = sum_c ICAP_c * (meanFO_c - FO_c(t) - AD_c(t))                  correlated fleet swing
  LOLP(t)   = P(C < x(t))                 C = random thermal capacity from the outage table
  EUE(t)    = E[(x(t) - C)+]
  LOLE      = sum over days of P(C < max_t x(t))    outage state held fixed within a day
Solve the load scale by brentq so LOLE = 0.1 day/year, then add 10 MW of each class.
"""
import sys
import warnings
import numpy as np
import pandas as pd
from scipy.optimize import brentq, linprog

warnings.filterwarnings("ignore")
S = sys.argv[1]
MODE = sys.argv[2] if len(sys.argv) > 2 else "mini"
SCALE = 170.0 if MODE == "mini" else 1.0
STEP = 1 if MODE == "mini" else 5

var = pd.read_pickle(f"{S}/calc/var.pkl")
fo = pd.read_pickle(f"{S}/calc/fo.pkl")
ad = pd.read_pickle(f"{S}/calc/ad.pkl")
load = pd.read_pickle(f"{S}/calc/load.pkl")
fo.columns = [c.replace("FO_RATE_", "") for c in fo.columns]
ad.columns = [c.replace("Ambient_RATE_", "") for c in ad.columns]


def noleap(d):
    return d[~((d.index.month == 2) & (d.index.day == 29))]


var, fo, ad = noleap(var), noleap(fo), noleap(ad)
assert len(var) == 13 * 8760

# which rotation is the unshifted weather? Winter Storm Elliott peaked Dec 23-24, 2022 (delivery year 2022).
print("rotation of 2022/23: hour of the December peak")
for r in "ABCDEFGHIJKLM":
    s = load[f"{r}2022"].values
    i0 = 183 * 24                      # Dec 1 is day 183 from June 1
    i = i0 + s[i0:i0 + 31 * 24].argmax()
    print(f"  {r}: p.u. {s[i]:.3f} on {pd.Timestamp(2022,6,1)+pd.Timedelta(hours=int(i))}")

years = list(range(2012, 2025))
ROT = "A"
L = np.stack([load[f"{ROT}{y}"].values for y in years])             # (13, 8760)
V = {c: var[c].values.reshape(13, 8760) for c in var.columns}
FO = {c: fo[c].values.reshape(13, 8760) for c in fo.columns}
AD = {c: ad[c].values.reshape(13, 8760) for c in ad.columns}
av = {c: 1 - FO[c] - AD[c] for c in FO}

# fleet = PJM 2029/30 assumed mix. mini: divided by 170 and packed into 13 thermal units.
#         full: PJM's MW in units of typical size (the unit sizes are my assumption).
if MODE == "mini":
    units = [("Nuclear", 190), ("Coal", 92), ("Coal", 92), ("Gas Combined Cycle", 88), ("Gas Combined Cycle", 88),
             ("Gas Combined Cycle", 88), ("Gas Combined Cycle", 88), ("Gas Combustion Turbine", 34),
             ("Gas Combustion Turbine", 33), ("Gas Combustion Turbine Dual", 42), ("Gas Combustion Turbine Dual", 42),
             ("Steam", 60), ("Oil Fired Combustion Turbine", 17)]
else:
    mix = {"Nuclear": (32220, 1100), "Coal": (31304, 500), "Gas Combined Cycle": (59922, 400),
           "Gas Combustion Turbine": (11378, 100), "Gas Combustion Turbine Dual": (14205, 100),
           "Steam": (10284, 200), "Oil Fired Combustion Turbine": (2887, 50), "Waste to Energy Steam": (739, 50),
           "Diesel Utility": (328, 25)}
    units = []
    for c, (mw, size) in mix.items():
        n = int(round(mw / size))
        units += [(c, int(round(mw / n / STEP)) * STEP)] * n
enc = {"ONSHORE_WIND": 14609 / SCALE, "SOLAR_FIXED": 3136 / SCALE, "SOLAR_TRACKING": 24664 / SCALE,
       "LANDFILL_INTERMITTENT": 144 / SCALE, "HYDRO_INTERMITTENT": 820 / SCALE}
icap_nonthermal = (3599 + 1585 + 14900 + 100 + 545 + 7144 + 8711) / SCALE   # ICAP column of the mix file
PLANNED = 1651 / SCALE                                                       # mean PlannedOutagesMW in PJM's lost hours
DR = 8301 / SCALE                 # mean DROutput in PJM's lost hours
STOR_MW, STOR_H, RTE = 7144 / SCALE, 10.0, 0.85     # class includes pumped hydro: treated as 10-hour
PEAK0 = 166521.0 / SCALE
CBOT = 0.015

# mean unconditional unavailability of each class, then exact convolution on a 1 MW grid
fbar = {c: float((FO[c] + AD[c]).mean()) for c in FO}
print("\nmean class unavailability 2012-2025 (FO + ambient)")
print({k: round(v, 3) for k, v in fbar.items()})
cap = sum(u[1] for u in units)
n = cap // STEP
pmf = np.zeros(n + 1)
pmf[0] = 1.0
for c, mw in units:
    q = fbar[c]
    k = mw // STEP
    new = pmf * q
    new[k:] += pmf[:-k] * (1 - q)
    pmf = new
assert abs(pmf.sum() - 1) < 1e-9
grid = np.arange(n + 1) * STEP
F = np.concatenate([[0.0], np.cumsum(pmf)])[:-1]            # F[k] = P(C < grid[k])
G = np.concatenate([[0.0], np.cumsum(F[:-1])]) * STEP       # G[k] = E[(grid[k] - C)+]
mean_C = float((grid * pmf).sum())
print(f"thermal ICAP {cap} MW in {len(units)} units, expected available {mean_C:.1f} MW")


def lolp(x):
    return np.interp(x, grid, F, left=0.0, right=1.0)


def eue_of(x):
    y = np.interp(x, grid, G, left=0.0)
    over = x > cap
    y = np.where(over, G[-1] + (x - cap), y)
    return y


Sswing = sum(mw * (fbar[c] - FO[c] - AD[c]) for c, mw in units)
Vsum = sum(enc[c] * V[c] for c in enc)


def shave(N, mw, hours, rte=RTE):
    """Daily storage: flatten the top of net load. Water-fill on each day by bisection (vectorised)."""
    if mw <= 0:
        return N
    days = N.reshape(-1, 24)
    lo, hi = days.max(axis=1) - mw, days.max(axis=1)
    energy = mw * hours
    for _ in range(40):
        z = (lo + hi) / 2
        used = np.clip(days - z[:, None], 0, mw).sum(axis=1)
        feasible = used <= energy
        hi = np.where(feasible, z, hi)
        lo = np.where(feasible, lo, z)
    z = hi[:, None]
    out = np.where(days > z, np.maximum(z, days - mw), days)
    return out.reshape(N.shape)


def metrics(scale, extra=None, new_stor=0.0, peak=PEAK0):
    """extra: array (13,8760) of MW added to supply in every hour."""
    n = scale * peak * L - Vsum - Sswing - DR - CBOT * peak * scale + PLANNED
    if extra is not None:
        n = n - extra
    n = shave(n, STOR_MW, STOR_H)         # existing long-duration class first
    n = shave(n, new_stor, 4.0)           # then any new 4-hour storage
    x = n.reshape(13, 365, 24)
    hour_lolp = lolp(x)
    hour_eue = eue_of(x)
    day_peak = x.max(axis=2)
    day_lolp = lolp(day_peak)
    return dict(LOLE=day_lolp.sum() / 13, LOLH=hour_lolp.sum() / 13, EUE=hour_eue.sum() / 13,
                x=x, hour_lolp=hour_lolp, hour_eue=hour_eue, day_lolp=day_lolp)


s0 = brentq(lambda s: metrics(s)["LOLE"] - 0.1, 0.5, 1.6, xtol=1e-7)
b = metrics(s0)
solved_peak = s0 * PEAK0 * np.median(L.max(axis=1))
print(f"\nsolved load scale {s0:.5f}; median annual peak in the 13 years = {solved_peak:.1f} MW")
print(f"LOLE {b['LOLE']:.4f} d/y  LOLH {b['LOLH']:.4f} h/y  EUE {b['EUE']:.3f} MWh/y")
print(f"hours per event day {b['LOLH']/b['LOLE']:.2f}; mean depth {b['EUE']/b['LOLH']:.1f} MW; "
      f"EUE as share of annual energy {b['EUE']/(s0*PEAK0*L.sum()/13):.2e}")
tot_icap = cap + icap_nonthermal
print(f"installed reserve margin: ICAP {tot_icap:,.0f} MW / peak {solved_peak:,.0f} MW - 1 - CBOT {CBOT:.1%} = "
      f"{tot_icap/solved_peak-1-CBOT:.1%}   (PJM 2029/30: 203,004 / 166,521 - 1 - 1.5% = 20.4%)")
idx = pd.date_range("2012-06-01", periods=8760, freq="h")
mon = np.array(idx.month).reshape(365, 24)[:, 0]
win = np.isin(mon, [11, 12, 1, 2, 3, 4])
print(f"winter share: LOLE {b['day_lolp'][:,win].sum()/b['day_lolp'].sum():.1%}, "
      f"LOLH {b['hour_lolp'][:,win,:].sum()/b['hour_lolp'].sum():.1%}, EUE {b['hour_eue'][:,win,:].sum()/b['hour_eue'].sum():.1%}")
peryr = b["day_lolp"].sum(axis=1)
print("LOLE by weather year:", dict(zip(years, peryr.round(3))))
yr_any = 1 - np.prod(1 - b["day_lolp"], axis=1)
print(f"mean probability of at least one event day in a year: {yr_any.mean():.4f}")

D = 10.0 if MODE == "mini" else 100.0
base_eue = b["EUE"]
perfect = np.full(L.shape, D)
ext = {"Perfect": perfect,
       "Onshore wind": D * V["ONSHORE_WIND"],
       "Tracking solar": D * V["SOLAR_TRACKING"],
       "Gas CT (single fuel)": D * av["Gas Combustion Turbine"],
       "Gas CC": D * av["Gas Combined Cycle"],
       "Coal": D * av["Coal"],
       "Nuclear": D * av["Nuclear"]}
de_perf = base_eue - metrics(s0, perfect)["EUE"]
print(f"\n{D:.0f} MW perfect capacity: EUE falls {de_perf:.4f} MWh = {de_perf/D:.4f} MWh per MW; LOLH {b['LOLH']:.4f}")


def carry(extra, new_stor=0.0):
    return brentq(lambda s: metrics(s, extra, new_stor)["LOLE"] - 0.1, s0 * 0.98, s0 * 1.6, xtol=1e-8)


s_perf = carry(perfect)
print(f"{D:.0f} MW perfect carries {(s_perf-s0)*PEAK0*np.median(L.max(axis=1)):.2f} MW of extra median peak at 0.1 LOLE")
print("\nclass, marginal rating = dEUE/dEUE_perfect, load-carrying rating = dLoad/dLoad_perfect (PJM 2029/30)")
pub = {"Onshore wind": 37, "Tracking solar": 7, "Gas CT (single fuel)": 59, "Gas CC": 75, "Coal": 84, "Nuclear": 96}
for k, e in ext.items():
    m = metrics(s0, e)
    r1 = (base_eue - m["EUE"]) / de_perf
    r2 = (carry(e) - s0) / (s_perf - s0)
    print(f"  {k:22s} dEUE {base_eue-m['EUE']:7.4f}  marginal {r1:6.1%}   load-carrying {r2:6.1%}   PJM {pub.get(k,'-')}")
st = metrics(s0, None, D)
r1 = (base_eue - st["EUE"]) / de_perf
r2 = (carry(None, D) - s0) / (s_perf - s0)
print(f"  {'4-hr storage':22s} dEUE {base_eue-st['EUE']:7.4f}  marginal {r1:6.1%}   load-carrying {r2:6.1%}   PJM 57")

print("\nsaturation: average rating of the whole block as it grows, LOLE-based")
for add in ([10, 50, 100, 200] if MODE == "mini" else [1000, 5000, 10000, 20000]):
    sp = carry(np.full(L.shape, float(add))) - s0
    print(f"  +{add:6,d} MW  wind avg {(carry(add*V['ONSHORE_WIND'])-s0)/sp:6.1%}   solar avg {(carry(add*V['SOLAR_TRACKING'])-s0)/sp:6.1%}"
          f"   4-hr storage avg {(carry(None,float(add))-s0)/sp:6.1%}")

# real LP check of the storage heuristic on the 20 worst days
nb = s0 * PEAK0 * L - Vsum - Sswing - DR - CBOT * PEAK0 * s0 + PLANNED
days = nb.reshape(-1, 24)
order = np.argsort(-days.max(axis=1))[:20]
gap = []
for d in order:
    n = days[d]
    P, E = STOR_MW, STOR_MW * STOR_H
    T = 24
    # vars: dis[24], ch[24], soc[24], z  minimise peak z
    nv = 3 * T + 1
    c = np.zeros(nv); c[-1] = 1
    A, b_ = [], []
    Aeq, beq = [], []
    for t in range(T):
        r = np.zeros(nv); r[t] = -1; r[T + t] = 1; r[-1] = -1     # n - dis + ch <= z
        A.append(r); b_.append(-n[t])
        q = np.zeros(nv); q[2 * T + t] = 1; q[t] = 1 / np.sqrt(RTE); q[T + t] = -np.sqrt(RTE)
        if t > 0:
            q[2 * T + t - 1] = -1
            Aeq.append(q); beq.append(0.0)
        else:
            Aeq.append(q); beq.append(E)                          # start the day full
    bounds = [(0, P)] * T + [(0, P)] * T + [(0, E)] * T + [(None, None)]
    res = linprog(c, A_ub=np.array(A), b_ub=b_, A_eq=np.array(Aeq), b_eq=beq, bounds=bounds, method="highs")
    wf = shave(n.reshape(1, 24), P, STOR_H).max()
    gap.append(res.fun - wf)
print(f"\nHiGHS LP vs water-fill on 20 worst days: mean peak gap {np.mean(gap):.3f} MW, max abs {np.max(np.abs(gap)):.3f} MW "
      f"(LP includes {RTE:.0%} round-trip losses; water-fill does not)")
```

Output, mini system **[L]**:

```text
rotation of 2022/23: hour of the December peak
  A: p.u. 0.919 on 2022-12-24 08:00:00
  B: p.u. 0.917 on 2022-12-22 18:00:00
  C: p.u. 0.964 on 2022-12-21 18:00:00
  D: p.u. 0.961 on 2022-12-20 18:00:00
  E: p.u. 0.957 on 2022-12-19 18:00:00
  F: p.u. 0.979 on 2022-12-18 18:00:00
  G: p.u. 0.966 on 2022-12-17 18:00:00
  H: p.u. 0.903 on 2022-12-26 08:00:00
  I: p.u. 0.960 on 2022-12-26 18:00:00
  J: p.u. 0.960 on 2022-12-26 18:00:00
  K: p.u. 0.984 on 2022-12-27 18:00:00
  L: p.u. 0.943 on 2022-12-28 18:00:00
  M: p.u. 0.892 on 2022-12-30 18:00:00

mean class unavailability 2012-2025 (FO + ambient)
{'Nuclear': 0.012, 'Gas Combustion Turbine Dual': 0.022, 'Gas Combustion Turbine': 0.02, 'Gas Combined Cycle': 0.027, 'Steam': 0.059, 'Diesel Utility': 0.018, 'Coal': 0.067, 'Oil Fired Combustion Turbine': 0.025, 'Waste to Energy Steam': 0.072}
thermal ICAP 954 MW in 13 units, expected available 922.8 MW

solved load scale 0.85447; median annual peak in the 13 years = 833.3 MW
LOLE 0.1000 d/y  LOLH 0.8644 h/y  EUE 32.268 MWh/y
hours per event day 8.64; mean depth 37.3 MW; EUE as share of annual energy 6.46e-06
installed reserve margin: ICAP 1,169 MW / peak 833 MW - 1 - CBOT 1.5% = 38.8%   (PJM 2029/30: 203,004 / 166,521 - 1 - 1.5% = 20.4%)
winter share: LOLE 67.7%, LOLH 69.8%, EUE 72.9%
LOLE by weather year: {2012: 0.086, 2013: 0.625, 2014: 0.053, 2015: 0.025, 2016: 0.055, 2017: 0.044, 2018: 0.085, 2019: 0.038, 2020: 0.031, 2021: 0.044, 2022: 0.109, 2023: 0.029, 2024: 0.077}
mean probability of at least one event day in a year: 0.0888

10 MW perfect capacity: EUE falls 7.6927 MWh = 0.7693 MWh per MW; LOLH 0.8644
10 MW perfect carries 11.03 MW of extra median peak at 0.1 LOLE

class, marginal rating = dEUE/dEUE_perfect, load-carrying rating = dLoad/dLoad_perfect (PJM 2029/30)
  Perfect                dEUE  7.6927  marginal 100.0%   load-carrying 100.0%   PJM -
  Onshore wind           dEUE  2.4164  marginal  31.4%   load-carrying  20.8%   PJM 37
  Tracking solar         dEUE  0.7845  marginal  10.2%   load-carrying   8.6%   PJM 7
  Gas CT (single fuel)   dEUE  5.8386  marginal  75.9%   load-carrying  91.1%   PJM 59
  Gas CC                 dEUE  6.5890  marginal  85.7%   load-carrying  94.3%   PJM 75
  Coal                   dEUE  6.8614  marginal  89.2%   load-carrying  90.9%   PJM 84
  Nuclear                dEUE  7.4857  marginal  97.3%   load-carrying  98.1%   PJM 96
  4-hr storage           dEUE  3.4293  marginal  44.6%   load-carrying  74.8%   PJM 57

saturation: average rating of the whole block as it grows, LOLE-based
  +    10 MW  wind avg  20.8%   solar avg   8.6%   4-hr storage avg  74.8%
  +    50 MW  wind avg  20.6%   solar avg   5.6%   4-hr storage avg  71.7%
  +   100 MW  wind avg  26.1%   solar avg   4.1%   4-hr storage avg  58.8%
  +   200 MW  wind avg  20.7%   solar avg   3.3%   4-hr storage avg  46.4%

HiGHS LP vs water-fill on 20 worst days: mean peak gap -0.000 MW, max abs 0.000 MW (LP includes 85% round-trip losses; water-fill does not)
```

Output, full-size run, kept to show why it fails as a replica **[L]**:

```text
rotation of 2022/23: hour of the December peak
  A: p.u. 0.919 on 2022-12-24 08:00:00
  B: p.u. 0.917 on 2022-12-22 18:00:00
  C: p.u. 0.964 on 2022-12-21 18:00:00
  D: p.u. 0.961 on 2022-12-20 18:00:00
  E: p.u. 0.957 on 2022-12-19 18:00:00
  F: p.u. 0.979 on 2022-12-18 18:00:00
  G: p.u. 0.966 on 2022-12-17 18:00:00
  H: p.u. 0.903 on 2022-12-26 08:00:00
  I: p.u. 0.960 on 2022-12-26 18:00:00
  J: p.u. 0.960 on 2022-12-26 18:00:00
  K: p.u. 0.984 on 2022-12-27 18:00:00
  L: p.u. 0.943 on 2022-12-28 18:00:00
  M: p.u. 0.892 on 2022-12-30 18:00:00

mean class unavailability 2012-2025 (FO + ambient)
{'Nuclear': 0.012, 'Gas Combustion Turbine Dual': 0.022, 'Gas Combustion Turbine': 0.02, 'Gas Combined Cycle': 0.027, 'Steam': 0.059, 'Diesel Utility': 0.018, 'Coal': 0.067, 'Oil Fired Combustion Turbine': 0.025, 'Waste to Energy Steam': 0.072}
thermal ICAP 163150 MW in 635 units, expected available 157789.7 MW

solved load scale 0.90988; median annual peak in the 13 years = 150845.3 MW
LOLE 0.1000 d/y  LOLH 0.5560 h/y  EUE 997.243 MWh/y
hours per event day 5.56; mean depth 1793.5 MW; EUE as share of annual energy 1.10e-06
installed reserve margin: ICAP 199,734 MW / peak 150,845 MW - 1 - CBOT 1.5% = 30.9%   (PJM 2029/30: 203,004 / 166,521 - 1 - 1.5% = 20.4%)
winter share: LOLE 100.0%, LOLH 100.0%, EUE 100.0%
LOLE by weather year: {2012: 0.0, 2013: 1.3, 2014: 0.0, 2015: 0.0, 2016: 0.0, 2017: 0.0, 2018: 0.0, 2019: 0.0, 2020: 0.0, 2021: 0.0, 2022: 0.0, 2023: 0.0, 2024: 0.0}
mean probability of at least one event day in a year: 0.0716

100 MW perfect capacity: EUE falls 54.8090 MWh = 0.5481 MWh per MW; LOLH 0.5560
100 MW perfect carries 103.66 MW of extra median peak at 0.1 LOLE

class, marginal rating = dEUE/dEUE_perfect, load-carrying rating = dLoad/dLoad_perfect (PJM 2029/30)
  Perfect                dEUE 54.8090  marginal 100.0%   load-carrying 100.0%   PJM -
  Onshore wind           dEUE 23.3234  marginal  42.6%   load-carrying  20.7%   PJM 37
  Tracking solar         dEUE  0.4280  marginal   0.8%   load-carrying   0.7%   PJM 7
  Gas CT (single fuel)   dEUE 24.4413  marginal  44.6%   load-carrying  48.5%   PJM 59
  Gas CC                 dEUE 38.8344  marginal  70.9%   load-carrying  72.3%   PJM 75
  Coal                   dEUE 46.3519  marginal  84.6%   load-carrying  84.8%   PJM 84
  Nuclear                dEUE 52.4904  marginal  95.8%   load-carrying  95.7%   PJM 96
  4-hr storage           dEUE 36.3077  marginal  66.2%   load-carrying  90.2%   PJM 57

saturation: average rating of the whole block as it grows, LOLE-based
  + 1,000 MW  wind avg  28.7%   solar avg   0.7%   4-hr storage avg  88.9%
  + 5,000 MW  wind avg  30.9%   solar avg   0.7%   4-hr storage avg  91.2%
  +10,000 MW  wind avg  32.8%   solar avg   0.7%   4-hr storage avg  95.4%
  +20,000 MW  wind avg  39.4%   solar avg   0.7%   4-hr storage avg  68.9%

HiGHS LP vs water-fill on 20 worst days: mean peak gap -0.000 MW, max abs 0.000 MW (LP includes 85% round-trip losses; water-fill does not)
```

### Inferences
- **ELCC comes down to 15,684 simulated hours, and you can read the answer off them.** The fact that availability in lost hours lands within 1.8 points of the rating means a data product can estimate ratings cheaply from published files, and can explain moves. Gas CT drops from 97% in summer lost hours to 57% in winter ones. As winter's EUE share went from 90.2% to 96.3%, CT fell 8 points.
- **A perfect MW is worth more than LOLH says, and storage is why.** LOLH would imply 0.377 MWh per MW, and capping at each hour's shortfall gives 38.50 MWh per 100 MW. PJM reports 45.29. I infer that the extra 18% or so is indirect: firm capacity earlier in an event leaves storage and DR energy for later hours. The direct lost-hour approach therefore understates classes that help in the run-up, which fits solar's 4.0% against PJM's 7%.
- **The metric choice is a policy choice.** In the mini study, 4-hr storage earns 44.6% on EUE and 74.8% on LOLE, while wind goes the other way, 31.4% and 20.8%. Storage is good at clipping shallow events, which ends a LOLE day but saves few MWh in a deep one. PJM's move to EUE favours resources that show up in deep winter events.
- **"1-in-10" costs far more than any energy price.** Dividing PJM's 2029/30 Net CONE of \$125,728/UCAP-MW-yr by 0.4529 MWh per MW-yr gives an implied value of about **\$277,600/MWh**. ERCOT's cap is \$5,000, its monitor suggests \$35,000 to \$40,000, and Turkey's DAM cap is 4,500 TL, about \$97. This is my calculation, and it is sensitive to the storage effect above, but the order of magnitude is the point: the standard is a planning convention, not a cost-benefit optimum.
- **LOLE is the wrong number to chart.** It is pinned at 0.1. A Tideseed dashboard should chart EUE, LOLH and the seasonal shares.

### Gaps
- `29-30-montecarlo-by-date.xlsx` would allow a true replica of PJM's draws. I did not build it, since (a) and (b) answered the question.
- Performance adjustment values by unit, Manual 21B, and how CIR caps affect the class totals.
- Why my solar and wind estimates sit below PJM's. The storage interaction is my inference, not something PJM states.
- The mechanism behind the LDA 40% rule beyond its stated purpose of keeping the old 0.04 relationship.

## How do the MISO reliability-based demand curve, the NYISO ICAP demand curves, ISO-NE Forward Capacity Market and its reforms, California resource adequacy and SPP requirements work?

### Takeaway
MISO and ISO-NE derive demand from marginal reliability value and scale it to Net CONE, NYISO draws one straight line from a reference point at 100% of the requirement to a zero crossing, capped at 1.5 times peaker cost, while California and SPP impose bilateral obligations on load with no central auction. The largest change is in New England: FERC accepted on 2026-03-30 that the Forward Capacity Market is replaced by a prompt, sealed-bid Annual Capacity Auction first run in May 2028, with a seasonal and accreditation phase still to be filed. California and SPP are the weakest parts of these notes because their primary documents were out of reach.

### Cited Findings

Current prices in common units, \$/MW-day of each market's own accredited MW **[L]**, computed from the sources cited below:

| Market | Product | Value |
|---|---|---:|
| PJM 2028/29 | RTO, UCAP, at the cap | 325.00 |
| PJM 2029/30 | Cap and floor | 337.83, 181.91 |
| MISO 2026/27 | Annualized, rest of market | 126.19 |
| NYISO 2025/26 | NYCA average spot (\$4.28/kW-month) | 140.71 |
| NYISO 2025/26 | NYC average spot (\$10.98/kW-month) | 360.99 |
| ISO-NE FCA 18 | CCP 2027/28, \$3.58/kW-month | 117.70 |
| ERCOT | No capacity product | 0 |

#### MISO

**Results** **[S-IMM]** — [IMM 2025 State of the Market, Tables 14 and 15](https://cdn.misoenergy.org/20260701%20Markets%20Committee%20of%20the%20BOD%20Item%2004%20State%20of%20the%20Market%20Report765607.pdf). Results were posted 2026-04-28 **[P]** — [MISO results](https://cdn.misoenergy.org/2026%20Planning%20Resource%20Auction%20Results754649.pdf).

| Season | 2025/26 \$/MW-day | 2026/27 \$/MW-day |
|---|---:|---:|
| Summer | 666.50 | 424.30; Zone 9 412.10; Zones 8, 10 384.10 |
| Fall | 91.60; South 74.09 | 33.92 |
| Winter | 33.20 | 35.97 |
| Spring | 69.88 | 7.61 |
| Year | 215.30; South 210.92 | 126.19; Zone 9 123.12; Zones 8, 10 116.06 |

- The 2026/27 annual figures reproduce exactly as day-weighted averages with 92, 91, 90 and 92 days **[L]**. For 2025/26 the same arithmetic gives 216.63 against the table's 215.30, and I cannot explain the gap.
- "Had the auction run under a vertical demand curve construct, the summer clearing price would have been only \$1 per MW-day" **[S-IMM]** — same source.
- 2026/27 cleared 3.2% above the requirement in summer, per the monitor, and "3.5 points above" the 7.9% PRM, per MISO. They agree: 3.2% of the requirement is 3.2 × 1.079 = 3.45 points of peak **[P, S-IMM, L]**.
- August 2025: MISO found a LOLE modelling error and resettled the 2025/26 auction. The monitor objects that the resettlement "was based on an auction that would have targeted closer to a 'one day in 5 years' standard" **[S-IMM]** — same source.
- PY 2026/27 PRMs: summer 7.9%, fall 11.6%, winter 18.9%, spring 23.4%. Outlook for 2029/30: 12.5%, 17.1%, 21.2%, 32.7% **[P]** — [LOLE report](https://cdn.misoenergy.org/PY%202026-2027%20LOLE%20Study%20Report728909.pdf).
- Risk is moving to winter: winter LOLE 0.014 and summer 0.076 in 2026/27, against 0.010 and 0.100 the year before **[P]** — same source.

#### Calculation 3.1: Reliability-Based Demand Curve

1. **What it produces.** Twelve curves a year (system, North/Central, South, by four seasons). They set the seasonal price.
2. **Formula.**

$$MRI_s(q)=\text{Avoided }EUE\text{ per MW}=LOLH_s(q)\times 1\text{ MW}$$

$$SF=\frac{NetCONE^{annual}}{MRI@0.1\,LOLE}\qquad\left[\frac{\$/MW\text{-yr}}{MWh/MW\text{-yr}}=\$/MWh\right]$$

$$P_s(q)=\frac{SF\times MRI_s(q)}{days_s}\qquad[\$/MW\text{-day}]$$

$$SF_r=\frac{NetCONE^{annual}_r}{MRI_r@0.1\,LOLE}$$

   $q$: UCAP MW. $MRI_s(q)$ is convex and falls with $q$, measured in steps of 50 to 250 MW of perfect capacity. Subregional curves use only local events and add to the system curve. Caps: "Price cap at 1 × Cost of New Entry (CONE, or Gross CONE) in each season, and 4 × CONE in total across the four seasons."
3. **Source.** BPM-011-r35, effective 2026-10-01, Appendix G **[P]** — [BPM-011](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip). First used in the 2025 PRA. Target point: "x-axis centered on MISO's reliability requirement at a loss of load expectation (LOLE) of 0.1 days per year; and ... y-axis centered on the estimated Net CONE".
4. **Across markets.** Closest to ISO-NE's MRI curves. PJM's shape is administered. NYISO's is a line. PJM's and MISO's curves answer the same question in different units: PJM's Table 25 gives 0.4529 MWh per MW-yr, and MISO's summed LOLH gives 0.290 for 2026/27 **[L]**.
5. **Worked example, real LOLH, illustrative Net CONE \$90,000/MW-yr [L].**
   - $MRI$ at criterion: 0.235 + 0.014 + 0.030 + 0.011 = 0.290 MWh/MW-yr.
   - $SF$ = 90,000 / 0.290 = \$310,345/MWh.
   - Summer: 310,345 × 0.235 / 92 = **\$792.73/MW-day**. Fall \$47.75. Winter \$103.45. Spring \$37.11.
   - Check: the four seasons pay \$90,000 per MW-year, or \$246.58/MW-day.
   - Above the target, with an illustrative e-folding of 2,500 MW, summer at +3.2% is 792.73 × exp(−4,333 / 2,500) = \$140.12. MISO's real curve is not published in the documents I read, so this shows shape only.
6. **Published data.** RBDC "literal curves" are posted before the auction by the Appendix K schedule, in the Planning Resource Auction document folder. I could not read them. Metrics are in `PY 2026-2027 LOLE Study Report`, Tables ES-1 and ES-2.
7. **Turkish counterpart.** None. Seasonal LOLH shares resemble nothing in the Turkish mechanism, which pays by hour on PTF against fixed cost. Turkey's eq. (3) is, in effect, a price-responsive payment too, but it responds to PTF in the hour, not to a modelled reliability value.

#### Calculation 3.2: PRA clearing, the ACP and accreditation

1. **What it produces.** A zonal Auction Clearing Price by season. Sellers of cleared ZRCs receive it. LSEs pay it for what they did not self-supply.
2. **Formula.** An LP in two steps. Step 1 picks, for each subregion, whichever of share-of-system RBDC or subregional RBDC gives the higher MW requirement. Step 2 clears:

$$ACP^{EA}_k=\min\{SEASONALCONE_k,\;systemBalanceSP+SRICSP_r+SRECSP_r+LCRSP_k+CILSP_k+CELSP_k\}$$

$$SEASONALCONE_k=\frac{CONE_k}{days_s}$$

$$ACP^{EP}_k=\min\{ACP^{EA}_k,\;systemBalanceSP+SRICSP_r+SRECSP_r+LCRPRICEADDER_k\},\quad LCRPRICEADDER_k=\frac{CONE_k}{N^S_k}$$

   Accreditation for Schedule 53 resources:

$$ISAC=ISAC_{T1}\times0.20+ISAC_{T2}\times0.80,\qquad SAC=ISAC\times Ratio_{UCAP/ISAC}$$

   $SP$: shadow prices of the system balance, subregional import and export, Local Clearing Requirement, Capacity Import Limit and Capacity Export Limit constraints. $N^S_k$: shortage days in the year. $ISAC_{T1}$: mean offered availability in non-RA hours over three years. $ISAC_{T2}$: mean in tight RA hours, 65 hours per season, backfilled by annual average offered capacity. Weights 20/80 from 2025/26. SACs convert to ZRCs (Zonal Resource Credits, sold in the PRA).
3. **Source.** BPM-011-r35 Appendix M §3 to §4 (equations 4.11 to 4.13) and the Schedule 53 appendix §1.2 **[P]** — [BPM-011](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip). The disclaimer says the Tariff controls.
4. **Across markets.** The only US operator here that publishes its clearing LP in its manual. PJM's is in prose.
5. **Worked examples [L].**
   - LP, illustrative, HiGHS: North offers 900 MW at \$10, 200 at \$120, 200 at \$300; South 300 at \$40, 150 at \$200, 100 at \$500; demand steps by subregion; import limit into South 60 MW. Cleared: North 900 + 160, South 300 + 140. $systemBalanceSP$ **\$120**, import shadow \$80, North ACP \$120, South ACP **\$200**.
   - Cap, illustrative CONE \$120,000: 120,000 / 92 = \$1,304.35/MW-day in summer. One season at the cap pays \$120,000, which is 1 × CONE, and four pay \$480,000, which is 4 × CONE. The manual's phrase fits only this reading.
   - Accreditation, illustrative T1 68 MW, T2 72 MW (BPM sample summer), real summer ratio 0.99: ISAC = 71.2 MW, SAC = 70.49 MW. Revenue: 70.49 × \$424.30 × 92 = **\$2.752m** for the summer.
6. **Published data.** `2026 Planning Resource Auction Results.pdf`, and the PRA results file by zone. `Initial UCAP/ISAC ratio`, `Initial SAC Values`, `RBDC Opt-Out Adder %` are published on the Appendix K dates, for example 2026-12-15 for PY 2027/28.
7. **Turkish counterpart.** The ACP's sum of shadow prices is the same logic as a zonal PTF. The tiered availability is the nearest US cousin of Turkey's 20% non-delivery rule, but MISO reduces next year's MW while Turkey zeroes one month's cash.

#### Calculation 3.3: Capacity Deficiency Charge and RBDC Opt-Out

1. **What it produces.** A charge on an LSE that opts out of part of its Initial PRMR, and a higher requirement for one that opts out of the sloped curve.
2. **Formula.**

$$CDC=MW_{def}\times2.748\times\frac{CONE^{annual}}{365}\times days_s$$

$$FinalPRMR_{LSE}=\sum_{LBA}(CPD-FRP+FRS)\times(1+TL\%)\times(1+PRM_{RTO}+Adder_{OptOut})$$

   $CPD$: coincident peak demand. $FRP$, $FRS$: full responsibility purchases and sales. $TL\%$: transmission losses. $Adder_{OptOut}$: posted by MISO each year. CDC revenue goes to other LSEs pro rata, or within the zone if it missed its LCR.
3. **Source.** BPM-011-r35 §5.8, §5.3.2 **[P]** — [BPM-011](https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip).
4. **Across markets.** This is MISO's version of PJM's FRR alternative, in that a utility can stay out of the price. SPP's whole construct resembles it.
5. **Worked example, illustrative [L].** CONE \$120,000: 120,000 / 365 × 92 = \$30,247/MW-season. × 2.748 = \$83,118/MW. For 50 MW: **\$4.156m**. Opt out: (1,000 − 50 + 0) × 1.025 × (1 + 0.079 + 0.02) = 1,070.2 MW against 1,050.7 without the adder.
6. **Published data.** The RBDC Opt-Out Adder % on MISO's site. CDC volumes I did not find.
7. **Turkish counterpart.** None, since load has no capacity obligation. The nearest is a retailer's unavoidable share of YEKDEM cost, which also has no opt-out.

**A naming trap.** BPM-011 uses "seasonal CONE" for two different things. §5.8 means annual CONE / 365 × days in season, a \$/MW-season charge base. Appendix M means annual CONE ÷ days in the season, a \$/MW-day price cap. My first script used the wrong one for the cap, and the phrase "1 × CONE in each season" exposed it.

#### NYISO

Rule text here comes from the Market Services Tariff (MST), which I read at NYISO's eTariff viewer host after a sibling note named it. NYISO's own site and its ICAP Manual stayed unreachable, so market results rest on the monitor.

- Capability year May to April. Four zones: NYCA, G-J Locality, New York City, Long Island. Three auctions: a six-month strip, a monthly forward, and a monthly spot in which demand curves apply **[S-IMM]** — [NYISO 2025 SOM, Appendix VI](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf).
- 2025/26 average spot: NYCA \$4.28, G-J \$4.28, NYC \$10.98, Long Island \$4.28/kW-month. Summer UCAP margins 5.8%, 16.4%, 5.7%, 11.7%. In 2025 the IRM was 24.4% **[S-IMM]** — same source, Table 9.
- May 2025 reset: reference prices now rest on a **2-hour battery**, not a gas CT. The monitor objects that its CAF "is expected to fall dramatically as penetration increases", and says the battery's UCAP Net CONE was within 1% of a dual-fuel CT in NYC but 43% lower in Rest of State and 30% lower on Long Island **[S-IMM]** — same source.
- 2025/26: curves are set by Capability Period, so summer and winter differ **[P]** — [MST §5.14.1.2](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). 2026/27: gas and oil units in zones F to K elect firm or non-firm classes, with non-firm CAFs of 55% (Rest of State and GHI), 59% (NYC) and 95% (Long Island). FERC Docket ER26-1431, Winter Reliability Capacity Enhancements, targets 2027/28 **[S-IMM]** — same source.
- August 2026: Docket ER26-2959 set a special 2026/27 Winter curve in §5.14.1.2.1, and from 2027/28 the winter zero crossing and the prescribed level of excess update every year **[P]** — same tariff.

#### Calculation 3.4: ICAP demand curve and monthly spot price

1. **What it produces.** The monthly spot clearing price per zone. Sellers receive it for UCAP sold. LSEs pay for their obligation.
2. **Formula.**

$$REQ=(1+IRM)\times L^{peak}\qquad s=\frac{ICAP}{REQ}$$

$$P^{ICAP}(s)=\min\left[P_{max},\;\max\left(0,\;P_{100}\times\frac{Z-s}{Z-1}\right)\right]$$

$$P_{max}=1.5\times C^{peaker}_{month},\qquad P^{UCAP}=\frac{P^{ICAP}}{1-d_{peaker}}$$

$$P_{100}=NetCONE\times\frac{Z-1}{Z-1-LOE}\quad\text{(my algebra from the monitor's two-point description)}$$

$$P_{nested}\ge P_{parent}$$

   $P_{100}$: the "reference point", the price at 100% of the requirement, \$/kW-month ICAP. $Z$: the "zero crossing point", as a share of requirement. $C^{peaker}_{month}$: estimated monthly localized levelized cost of a new peaking plant. $d_{peaker}$: derating factor of that peaking plant. $LOE$: the prescribed level of excess, at which the curve equals Net CONE. A Locality's UCAP requirement is its ICAP requirement times the ratio of qualified UCAP to ICAP of its resources (§5.11.5). A Capacity Accreditation Factor reflects "the marginal reliability contribution" of a resource class.
3. **Source.** MST §5.14.1.2, §5.14.1.2.1, §5.14.1.2.2, §5.11.5 and definitions, page header "Effective Date: 8/25/2026 - Docket #: ER26-2959-000" **[P]** — [MST](https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf). Quotes: "The defined points describe a line segment with a negative slope", "with the maximum value for each ICAP Demand Curve established at 1.5 times the estimated monthly localized levelized cost to develop a new peaking plant", and "the aforementioned translation shall utilize the applicable derating factor of the peaking plant". Periodic review every four years. Level of excess and nesting: **[S-IMM]** — [SOM Appendix VI](https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf).

   Curve points, \$/kW-month of ICAP **[P]**:

| Curve | Period | Max | At 100% | \$0 at |
|---|---|---:|---:|---:|
| NYCA | Summer 2025/26 | 21.69 | 5.72 | 112% |
| NYCA | Winter 2025/26 | 16.39 | 4.33 | 112% |
| NYCA | Winter 2026/27 | 14.16 | 4.13 | 112% |
| G-J | Summer 2025/26 | 23.25 | 6.15 | 115% |
| G-J | Winter 2025/26 | 19.99 | 5.29 | 115% |
| G-J | Winter 2026/27 | 13.23 | 3.69 | 115% |
| NYC | Summer 2025/26 | 41.30 | 17.37 | 118% |
| NYC | Winter 2025/26 | 34.83 | 14.64 | 118% |
| NYC | Winter 2026/27 | 21.10 | 10.18 | 118% |
| Long Island | Summer 2025/26 | 28.16 | 6.80 | 118% |
| Long Island | Winter 2025/26 | 36.37 | 8.78 | 118% |
| Long Island | Winter 2026/27 | 30.82 | 8.36 | 118% |

4. **Across markets.** The only monthly market here. PJM and MISO fix quantity once a year. Reference technology is a battery, not a CT. Stated in ICAP, while PJM and MISO state curves in UCAP. And it has a true price ceiling tied to peaker cost, which PJM's curve also has by construction but its collar overrides.
5. **Worked example, real curve, illustrative supply [L].** NYCA, Winter 2026/27, supply at 105.8% of requirement.
   - Price: 4.13 × (1.12 − 1.058) / 0.12 = **\$2.134/kW-month ICAP**. On the Summer 2025/26 curve the same surplus gives \$2.955.
   - Slope: \$0.344 per point of requirement.
   - Ceiling: \$14.16 binds below 70.9% of requirement. Implied monthly peaker cost: 14.16 / 1.5 = \$9.44.
   - UCAP, illustrative $d_{peaker}$ 0.35: 2.134 / 0.65 = **\$3.283/kW-month**, or \$328,282 a month for 100 MW.
   - Nesting: G-J's 16.4% surplus in 2025/26 is past its 15% zero crossing, so its own line gives \$0, and it pays the NYCA price of \$4.28, as the monitor's table shows.
   - Accreditation: 200 MW of non-firm gas in NYC at 59% is 118 MW before outage derating.

   **Corrected.** I first back-solved "reference prices" of \$8.28 and \$16.07 from the monitor's yearly average price and summer margin, and I withdrew them when the tariff values appeared. Yearly average prices cannot be inverted this way, because the curves differ by season and the UCAP translation uses the peaker's derating factor. The tariff's points are the numbers to use.
6. **Published data.** NYISO's ICAP market reports and posted curves on its ICAP pages (not reached). The tariff states 2025/26 and Winter 2026/27. Summer 2026 was posted on NYISO's site by 2025-11-30 and is not in the tariff. Monitor's Table 9 and Appendix VI give averages.
7. **Turkish counterpart.** None. A monthly price mirrors Turkey's monthly settlement, which is a superficial resemblance. Turkey's payment is computed from PTF after the month, not cleared against a capacity curve.

#### ISO-NE

**The regime change** **[P]** — [FERC order, 194 FERC ¶ 61,249, ER26-925, 2026-03-30](https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf)
- FERC accepted CAR-PD effective 2026-03-31. It "replace[s] the Forward Capacity Market (FCM) with a prompt capacity market in which an Annual Capacity Auction (ACA) would be held approximately one month before the relevant Capacity Commitment Period".
- Changes: sealed-bid auction replaces the descending clock. Annual reconfiguration auctions end. All participants must be commercial before the auction, which addresses "phantom entry". No new/existing distinction. Must-offer for all commercial resources with CNRIS. Retirement de-list bids are replaced by a Deactivation Notification one year before the ACA.
- Unchanged: the ICR, MRI-based sloped curves, CONE and Net CONE, and PfP rules. Qualification runs February to April, the ACA in early May, and delivery from June 1.
- First ACA: **May 2028**, for 2028/29. FCA 18 (February 2024, for 2027/28) remains the last forward auction.
- Phase 2, CAR-SA, is due at FERC by end-2026: two seasonal auctions and accreditation by marginal reliability contribution. ISO-NE proposes a Q2 2027 effective date and FERC filing after November 2026 committee votes **[P]** — [CAR-SA deck, 2026-09-08](https://www.iso-ne.com/static-assets/documents/100039/a04a_mc-rc-tc_2026_09_08-10_overview_summary_design_updates.pdf).

FCA 18 parameters **[P]** — [ISO-NE FCM page](https://www.iso-ne.com/markets-operations/markets/forward-capacity-market), [Key Stats](https://www.iso-ne.com/about/key-stats/markets): ICR 31,591 MW, HQICC 1,041, NICR 30,550, Net CONE \$9.078, CONE \$14.220, starting price \$14.525, DDBT \$3.840, cleared 31,556 MW at \$3.580/kW-month.

#### Calculation 3.5: MRI demand curve and CAR-SA seasonal payment rates

1. **What it produces.** The priced demand curve. Under CAR-SA, one curve per season, anchored by Seasonal Payment Rates instead of Net CONE.
2. **Formula.** Current annual form, then the two-equation system for the seasonal rates, then accreditation:

$$P(q)=NetCONE\times\frac{MRI(q)}{MRI(NICR)}\quad\text{(my compact statement of the design)}$$

$$NetCONE\times12\times QC=SPR_s\times6\times MRIC_s+SPR_w\times6\times MRIC_w$$

$$\frac{SPR_s}{MRI_s(NICR_s)}=\frac{SPR_w}{MRI_w(NICR_w)}$$

$$SPR_s=\frac{2\times NetCONE\times QC\times MRI_s}{MRIC_s\,MRI_s+MRIC_w\,MRI_w},\quad SPR_w=\frac{2\times NetCONE\times QC\times MRI_w}{MRIC_s\,MRI_s+MRIC_w\,MRI_w}$$

$$MRIC_r=rMRI_r\times MCap_r$$

   $QC$: Qualified Capacity of the reference resource. $MRIC$: its MRI capacity. $SPR$: \$/MRIC-kW-month. $rMRI$: EUE reduction relative to perfect capacity. $MCap$: maximum capability. Transition: 2028/29 is 2/3 QC and 1/3 MRIC, 2029/30 is 1/3 and 2/3, and 2030/31 is full MRIC.
3. **Source.** [ISO-NE memo, 2026-05-08, equations 1 to 4](https://www.iso-ne.com/static-assets/documents/100035/a07g_2026_05_12-14_mc-rc_carsa_seasonal_payment_rate_calculation_memo.pdf) **[P]**. [CAR-SA deck](https://www.iso-ne.com/static-assets/documents/100039/a04a_mc-rc-tc_2026_09_08-10_overview_summary_design_updates.pdf) slides 9, 14, 38, 39 **[P]**. These are proposals, not yet filed. The current rule text, III.13, was not reachable: its old URL is 404.
4. **Across markets.** CAR-SA adds a gas capacity demand curve in winter, which limits non-firm gas procurement. Firm fuel means primary firm transport or LNG for 15 days at 16 hours a day. No other market here prices fuel firmness that way. NYISO's firm and non-firm CAFs are the closest.
5. **Worked example, illustrative MRIs, real Net CONE [L].** Net CONE \$9.078, QC 300 MW, MRIC 270 and 200 MW, MRI 2.4e-4 and 3.6e-4. Denominator: 270 × 2.4e-4 + 200 × 3.6e-4 = 0.1368. $SPR_s$ = 2 × 9.078 × 300 × 2.4e-4 / 0.1368 = **\$9.556**. $SPR_w$ = **\$14.334/MRIC-kW-month**. Check: 9.556 × 6 × 270 + 14.334 × 6 × 200 = 32,680.8 = 9.078 × 12 × 300, and a linear solve gives the same pair.
   Real: FCA 18 cleared at 39.4% of Net CONE, worth \$1.356bn a year.
6. **Published data.** ISO Express FCM reports, FCA obligations `fca_obligations.xlsx`, parameters `fca_parameters_final_table.xlsx`, ICR tables.
7. **Turkish counterpart.** The system of two equations is close in spirit to Turkey's split of budget between routes, but Turkey's split is fixed at 50/50 by regulation (Art. 8(1), (4)). New England derives its split from reliability value.

#### California

**Evidence warning.** I could open no CPUC or CAISO document. Everything in this section marked [S] comes from a search-result summary of the documents named.

- CPUC-jurisdictional LSEs carry System, Local and Flexible RA requirements. The search summary describes the slice-of-day (SOD) framework as adding the PRM to "each LSE's hourly load forecast" to set System RA obligations **[S]** — [CPUC Track 3 fact sheet](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/oga-fact-sheet-on-track-3-decision-final.pdf).
- The Track 3 decision in R.23-10-011 "Increases the PRM from 17% to 18% for the 2026 and 2027 compliance years", and extends an "effective PRM" procurement target of 1,260 to 2,300 MW for June to October **[S]** — same source.
- CAISO called 18% an incremental improvement but below what Energy Division's LOLE studies find is needed for 0.1 LOLE in 2026 **[S]** — [CAISO comments, 2025-06-11](https://www.caiso.com/documents/jun-11-2025-opening-comments-on-the-proposed-decision-adopting-local-capacity-obligations-for-2026-2028-flexible-capacity-obligations-for-2026-and-program-refinement-resource-adequacy-program-r-23-10-011.pdf).
- On 2026-07-02 the CPUC adopted a Track 1 decision in the new proceeding R.25-10-003, setting near-term Local and Flexible requirements and declining a proposal to let LSEs trade hourly load obligations under SOD **[S]** — [CPUC Track 1 fact sheet](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/oga-fact-sheet-on-track-1-final-decision-v2.pdf).

#### Calculation 3.6: Slice-of-day test

1. **What it produces.** A pass or fail for each LSE, by hour of a worst-day profile, month by month. Failure draws a penalty, whose values I could not confirm.
2. **Formula, my reading.**

$$\forall h,\;m:\quad\sum_r NQC_{r,h,m}+D_h-C_h\ge L_{h,m}\times(1+PRM)$$

   with battery state of charge rolling through the day. $NQC$: resource's counted capacity in that hour. $D$, $C$: storage discharge and charging, the latter served from the LSE's own excess. $L_{h,m}$: LSE's hourly load forecast for the month's worst-day profile. The hourly requirement form is supported by the summary above. The treatment of storage is from my prior knowledge and is **not confirmed** this session.
3. **Source.** Search summaries only, D.-numbers unconfirmed. Treat as a sketch.
4. **Across markets.** The only hourly test here. Every other market tests one number per season or year. It is the only one that checks whether a battery can be recharged.
5. **Worked example, illustrative, LP with HiGHS [L].** 24-hour load peaking at 973 MW near 18:30, PRM 18%, firm 620 MW, solar peaking at 400 MW and zero by 18:00, one 120 MW / 240 MWh battery at 88% round-trip.
   - Peak requirement: **1,148 MW** at hour 18, against 1,139 at 17% and 1,119 at 15%.
   - Worst open gap with no battery: 528.4 MW.
   - Minimum flat purchase with the battery optimally cycled: **434.3 MW**. It charges in hours 15 to 17 and discharges in 18 to 20.
   - So the 120 MW battery is worth 94.1 MW in this test, not 120. At an illustrative \$8/kW-month contract price, that is **\$752,924** for the month, and the 434.3 MW purchase costs \$3,474,526.
6. **Published data.** CPUC RA compliance materials and CAISO's RA reports (not reached). There is no clearing price, because contracts are bilateral.
7. **Turkish counterpart.** None. An hourly profile test resembles nothing in Turkey. Bilateral coverage resembles Turkish İA contracts in form, but İA contracts hedge energy, and there is no capacity obligation on retailers.

#### SPP

**Evidence warning.** SPP's Attachment AA and Planning Criteria were not reachable beyond the single page below, because SPP's document groups load by script. Update 2026-12-28: Attachment AA §5, §13 and §14 were read on SPP's tariff viewer, and the lines marked with that date below use them.

- SPP's Load Responsible Entities (LREs) "are the responsible entities for resource adequacy" under Attachment AA **[P]** — [SPP Resource Adequacy page](https://www.spp.org/engineering/resource-adequacy/).
- Attachment AA CONE language: \$85.61/kW-yr on a page headed effective 2018-07-01, "based on publicly available information ... of a hypothetical natural gas-fired peaking facility", reviewed by November 1 each year, net revenue excluded **[P, old]** — [CONE page](https://www.spp.org/documents/58599/cone-effective%207-1-2018.pdf). Corrected 2026-12-28: the current value is \$139.85/kW-yr **[P]** — [Attachment AA §13, effective 2026-04-26, ER26-1489](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17056.pdf).
- Separate summer and winter processes exist. Winter: workbook due August 1, cure by November 15, final report December 15, deficiency payments calculated December 30. Summer: workbook due February 1, cure by May 15, final report June 15 **[P]** — [winter timeline](https://www.spp.org/documents/74239/winter%20season%20timeline.pdf), [summer timeline](https://www.spp.org/documents/74238/summer%20season%20timeline.pdf).
- The December 2025 workbook manual adds Performance Based Accreditation (PBA), ELCC, Fuel Assurance (FA) and an "ACAP PRM", which "represents the additional PRM requirement that results after applying the Performance Based Accreditation (PBA) and Fuel Assurance (FA) adjustments to conventional resources" **[P]** — [Workbook manual v11, 2025-12-05](https://www.spp.org/documents/45078/resource_adequacy_workbook_instruction_manual.docx).

#### Calculation 3.7: SPP requirement and deficiency

1. **What it produces.** A compliance test per LRE by season. Failure leads to a deficiency payment.
2. **Formula.**

$$NPD=Peak-FirmPurchases+FirmSales-DR$$

$$RAR=NPD\times(1+PRM)$$

$$Deficient=\max(RAR-TotalCapacity,\;0)$$

   The manual's wording for Excess and Deficient reverses the subtraction once. I use the logical sign. Update 2026-12-28: PRM here is the accredited one (ACAP PRM), 7.06% for summer 2026 and 15.28% for winter 2026/27, and capacity is accredited capacity **[P]** — [§5](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17048.pdf), [summer report](https://www.spp.org/Documents/76932/2026%20SPP%20Summer%20Resource%20Adequacy%20Report.pdf), [winter report](https://www.spp.org/Documents/78603/2026%20SPP%20Winter%20Resource%20Adequacy%20Report.pdf). The payment is the larger seasonal amount of deficient MW × 1,000 × CONE × 125%, 150% or 200%, by the area's planning reserve. Through winter 2028/29 a softer curve applies to entities that qualify **[P]** — [§14.2, effective 2026-04-01, ER26-1144](https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/17057.pdf).
3. **Source.** Workbook manual v11 **[P]** — [manual](https://www.spp.org/documents/45078/resource_adequacy_workbook_instruction_manual.docx).
4. **Across markets.** Like California in having no auction, unlike it in being a single seasonal test. Payment replaces a market price.
5. **Worked example, illustrative, PRM 16% assumed and unconfirmed [L].** Peak 2,000, purchases 100, sales 40, DR 60: NPD 1,880 MW. RAR 1,880 × 1.16 = 2,180.8 MW. Capacity 2,110 MW. Deficient 70.8 MW. Priced at one year of the old \$85.61/kW-yr CONE, which is my stand-in and not the tariff formula: **\$6.06m**. Superseded 2026-12-28: 16% is the base PRM and does not go with accredited capacity. At 7.06% the same RAR is 2,012.7 MW, so 2,110 MW of accredited capacity would not be short. The lesson `muzayedesiz-yeterlilik`, example 5, works the tariff formula.
6. **Published data.** SPP Resource Adequacy Reports and LOLE studies in document groups on its RA page (not read).
7. **Turkish counterpart.** None. A payment set by CONE on a shortfall has no Turkish parallel, since Turkish retailers hold no capacity duty.

#### Code and output: other markets

This script also serves the ERCOT, ISO-NE Pay-for-Performance and Turkey examples below.

```python
#!/usr/bin/env python3
"""E. Worked examples for ISO-NE, MISO, NYISO, California, SPP, ERCOT and Turkey."""
import numpy as np
from scipy.optimize import brentq, linprog
from scipy.stats import norm

# ------------------------------------------------------------------ ISO-NE
print("=== ISO-NE Pay-for-Performance (illustrative event, real rate $3,500/MWh since 2026-09-01) ===")
PPR, FCA18, START = 3500, 3.580, 14.525
load, rr, csotot = 23000, 2300, 28000
br = min((load + rr) / csotot, 1.0)
print(f"BR = ({load:,}+{rr:,})/{csotot:,} = {br:.4f}")
res = [("Gas A, tripped", 400, 0), ("CC B, on line", 300, 300), ("Solar C, no CSO", 0, 50)]
dt = 5 / 60
for n, cso, act in res:
    mw = act - br * cso
    print(f"  {n:18s} obligation {br*cso:7.2f} actual {act:4d} score {mw*dt:8.3f} MWh  payment ${mw*dt*PPR:12,.0f}")
n5 = 24
a = (0 - br * 400) * dt * PPR * n5
base = 400_000 * FCA18
stop = 400_000 * START
print(f"Gas A, 2 hours (24 intervals): ${a:,.0f}; base payment ${base:,.0f}")
print(f"monthly stop loss if the max clearing price is the $14.525 starting price: ${stop:,.0f}")
print(f"month net: ${base+max(a,-stop):,.0f}; stop loss {'binds' if a < -stop else 'not reached'}, it takes {stop/(br*400*PPR):.2f} h of outage; "
      f"annual limit 3 x {stop-base:,.0f} = ${3*(stop-base):,.0f}")
print("break-even hours of full outage per year at BR 0.9: "
      f"{FCA18*12*1000/(0.9*PPR):.2f} h")
print("\nBR cap at 1.0 (FERC EL25-106). load+rr = 29,680; CSO 28,000; raw BR "
      f"{29680/28000:.3f}")
under, over = 1500, 3180
print(f"  capped: under-performers {under} MW, over-performers {over} MW, charges fall short of credits")
print(f"  net credit gap {over-under} MW = load+rr - CSO = {29680-28000} MW")
print(f"  if credits are scaled pro rata: effective rate {PPR*under/over:,.0f} $/MWh on over-performance")
print("\nCAR-SA seasonal payment rates, memo eq (4), illustrative")
nc, qc, ms, mw_, mris, mriw = 9.078, 300, 270, 200, 2.4e-4, 3.6e-4
den = ms * mris + mw_ * mriw
s = 2 * nc * qc * mris / den
w = 2 * nc * qc * mriw / den
print(f"  denominator {den:.4f}; summer {s:.3f}, winter {w:.3f} $/MRIC-kW-mo")
print(f"  check annual: {s*6*ms+w*6*mw_:,.1f} = {nc*12*qc:,.1f}; ratio {s/w:.3f} = MRI ratio {mris/mriw:.3f}")
A = np.array([[6 * ms, 6 * mw_], [1 / mris, -1 / mriw]])
print("  same result by linear solve:", np.linalg.solve(A, [nc * 12 * qc, 0]).round(3))
print(f"FCA 18: cleared at {3.58/9.078:.1%} of Net CONE; 31,556 MW x 3.58 x 12 = ${31556*1000*3.58*12/1e9:.3f}bn")
print(f"modified BR cap examples from the deck: {32016/23631:.3f}, {28620/19819:.3f}")

# ------------------------------------------------------------------ MISO
print("\n=== MISO ===")
peak = {"Summer": 125531, "Fall": 111042, "Winter": 106248, "Spring": 101854}
prmr = {"Summer": 135391, "Fall": 123878, "Winter": 126356, "Spring": 125654}
for k in peak:
    print(f"  PRM {k}: {prmr[k]:,}/{peak[k]:,}-1 = {prmr[k]/peak[k]-1:.1%}")
days = {"Summer": 92, "Fall": 91, "Winter": 90, "Spring": 92}
for z, sp in [("rest of market", 424.30), ("Zone 9", 412.10), ("Zones 8,10", 384.10)]:
    pr = {"Summer": sp, "Fall": 33.92, "Winter": 35.97, "Spring": 7.61}
    print(f"  annualized {z}: {sum(pr[k]*days[k] for k in pr)/365:.2f}")
lolh = {"Summer": 0.235, "Fall": 0.014, "Winter": 0.030, "Spring": 0.011}
mri = sum(lolh.values())
netcone = 90_000
sf = netcone / mri
print(f"  system MRI at criterion = sum LOLH = {mri:.3f} MWh/MW-yr")
print(f"  illustrative Net CONE ${netcone:,}/MW-yr: scaling factor {sf:,.0f} $/MWh")
tot = 0
for k in lolh:
    p = sf * lolh[k] / days[k]
    tot += p * days[k]
    print(f"    {k}: {sf:,.0f} x {lolh[k]} / {days[k]} = {p:7.2f} $/MW-day")
print(f"    annual check {tot:,.0f}; average {tot/365:.2f}")
tau = 2500
print(f"  convex MRI, illustrative e-folding {tau:,} MW for summer: price at +3.2% of 135,391 MW")
p0 = sf * lolh["Summer"] / days["Summer"]
print(f"    {p0:.2f} x exp(-{135391*0.032:,.0f}/{tau}) = {p0*np.exp(-135391*.032/tau):.2f}")
cone = 120_000
# Two different things are called seasonal CONE in BPM-011.
sc_cdc = cone / 365 * 92     # s.5.8: daily CONE times days in the season, $/MW for the season, the CDC base
sc_cap = cone / 92           # App. M: annual CONE divided by days in the season, $/MW-day, the price cap
print(f"  CDC base (s.5.8): {cone:,}/365 x 92 = {sc_cdc:,.0f} $/MW-season; x 2.748 = {2.748*sc_cdc:,.0f}; 50 MW = ${50*2.748*sc_cdc/1e6:.3f}m")
print(f"  ACP cap (App. M): {cone:,}/92 = {sc_cap:,.2f} $/MW-day summer; a full season at the cap pays {sc_cap*92:,.0f} = 1 x CONE")
print(f"  four seasons at their caps pay {sum(cone/d*d for d in days.values()):,.0f} = 4 x CONE")
cpd, frp, frs, tl, prm, adder = 1000, 50, 0, 0.025, 0.079, 0.02
print(f"  Final PRMR opt out: ({cpd}-{frp}+{frs}) x {1+tl} x {1+prm+adder} = {(cpd-frp+frs)*(1+tl)*(1+prm+adder):.1f} MW; "
      f"without adder {(cpd-frp+frs)*(1+tl)*(1+prm):.1f}")
# two-subregion PRA LP
print("  PRA LP (HiGHS): two subregions, sloped demand as steps, a subregional import limit")
off = [("N1", "N", 900, 10), ("N2", "N", 200, 120), ("N3", "N", 200, 300), ("S1", "S", 300, 40), ("S2", "S", 150, 200), ("S3", "S", 100, 500)]
dn = [("N", 950, 1000), ("N", 50, 300), ("N", 50, 100), ("S", 450, 1000), ("S", 50, 400), ("S", 50, 150)]
SRIC = 60
no, nd = len(off), len(dn)
c = [o[3] for o in off] + [-d[2] for d in dn]
bal_sys = [1] * no + [-1] * nd
netS = [1 if o[1] == "S" else 0 for o in off] + [-1 if d[0] == "S" else 0 for d in dn]
A_ub = [[-x for x in netS]]
b_ub = [SRIC]                                   # imports into South limited: -(supply-demand)_S <= SRIC
res_ = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=[bal_sys], b_eq=[0], bounds=[(0, o[2]) for o in off] + [(0, d[1]) for d in dn], method="highs")
lam = abs(res_.eqlin.marginals[0])
mu = abs(res_.ineqlin.marginals[0])
print("    cleared:", {off[i][0]: round(res_.x[i], 1) for i in range(no)}, [round(x, 1) for x in res_.x[no:]])
print(f"    systemBalanceSP {lam:.2f}; SRIC shadow {mu:.2f}; North ACP {lam:.2f}; South ACP {lam+mu:.2f}; "
      f"min with seasonal CONE cap {sc_cap:,.2f}: {min(lam+mu, sc_cap):.2f}")

# ------------------------------------------------------------------ NYISO
print("\n=== NYISO, tariff curve points in $/kW-month of ICAP ===")
pts = {"NYCA": (1.12, (21.69, 5.72), (16.39, 4.33), (14.16, 4.13)), "G-J": (1.15, (23.25, 6.15), (19.99, 5.29), (13.23, 3.69)),
       "NYC": (1.18, (41.30, 17.37), (34.83, 14.64), (21.10, 10.18)), "LI": (1.18, (28.16, 6.80), (36.37, 8.78), (30.82, 8.36))}


def icap_price(s, pmax, p100, z):
    return min(pmax, max(0.0, p100 * (z - s) / (z - 1)))


print("  winter 2026/27 against winter 2025/26, reference point and maximum")
for k, (z, su, wi, w26) in pts.items():
    print(f"    {k:5s} ref {wi[1]:6.2f} -> {w26[1]:6.2f} ({w26[1]/wi[1]-1:+.1%}); max {wi[0]:6.2f} -> {w26[0]:6.2f}; "
          f"monthly peaker cost {w26[0]/1.5:.2f}; cap binds below {z-(z-1)*w26[0]/w26[1]:.1%} of requirement")
z, (pmax, p100) = pts["NYCA"][0], pts["NYCA"][3]
s_ = 1.058
pi = icap_price(s_, pmax, p100, z)
print(f"  NYCA winter 2026/27 at {s_:.1%}: {p100} x ({z}-{s_})/{z-1:.2f} = {pi:.3f} $/kW-mo ICAP")
print(f"  slope {p100/((z-1)*100):.3f} $/kW-mo per point of requirement")
d = 0.35        # illustrative peaking-plant derating factor
print(f"  UCAP translation with illustrative d {d}: {pi:.3f}/(1-{d}) = {pi/(1-d):.3f} $/kW-mo; 100 MW UCAP = ${pi/(1-d)*100000:,.0f}/month")
print(f"  same supply on the NYCA summer 2025/26 curve: {icap_price(s_, *pts['NYCA'][1], z):.3f}")
print(f"  G-J at 16.4% of surplus is past its 15% zero crossing: own line {icap_price(1.164, *pts['G-J'][3], 1.15):.2f}, so it takes the NYCA price by nesting")
peak_ny, irm = 31500, 0.244
print(f"  ICAP requirement {peak_ny:,} x {1+irm} = {peak_ny*(1+irm):,.0f} MW")
loe, ncone = 0.015, 3.90
print(f"  reference point from Net CONE, my algebra: {ncone} x {z-1:.2f}/({z-1:.2f}-{loe}) = {ncone*(z-1)/(z-1-loe):.3f}")
print(f"  storage CAF: 100 MW 2-hr at 65% = {100*.65:.0f} MW, 4-hr at 79% = {100*.79:.0f} MW, before the outage derate")
print(f"  non-firm gas 2026/27: 200 MW in NYC at 59% = {200*.59:.0f} MW")

# ------------------------------------------------------------------ California
print("\n=== California Slice-of-Day (illustrative day, LP with HiGHS) ===")
h = np.arange(24)
loadh = 700 + 280 * np.exp(-((h - 18.5) / 3.2) ** 2) + 80 * np.exp(-((h - 8) / 2.5) ** 2)
req = loadh * 1.18
solar = 400 * np.clip(np.sin((h - 6.5) / 11.5 * np.pi), 0, None)
firm = 620.0
E, P, rte = 240.0, 120.0, 0.88
T = 24
# variables: dis[24], ch[24], soc[24], purchase (flat MW)
nv = 3 * T + 1
c = np.zeros(nv); c[-1] = 1
A, b = [], []
Ae, be = [], []
for t in range(T):
    r = np.zeros(nv); r[t] = -1; r[T + t] = 1; r[-1] = -1
    A.append(r); b.append(firm + solar[t] - req[t])
    q = np.zeros(nv); q[2 * T + t] = 1; q[t] = 1 / np.sqrt(rte); q[T + t] = -np.sqrt(rte); q[2 * T + (t - 1) % T] = -1
    Ae.append(q); be.append(0.0)
sol = linprog(c, A_ub=np.array(A), b_ub=b, A_eq=np.array(Ae), b_eq=be,
              bounds=[(0, P)] * T + [(0, P)] * T + [(0, E)] * T + [(0, None)], method="highs")
buy = sol.x[-1]
gap = req - firm - solar
print(f"  peak requirement {req.max():.0f} MW at hour {req.argmax()}; worst open gap without storage {gap.max():.0f} MW")
print(f"  flat purchase needed with the battery cycled by the LP: {buy:.1f} MW")
print(f"  without the battery the purchase would be {max(gap.max(),0):.1f} MW; battery value {max(gap.max(),0)-buy:.1f} MW on a {P:.0f} MW / {E:.0f} MWh unit")
print(f"  battery discharges in hours {[int(t) for t in range(T) if sol.x[t]>1e-6]}; charges in {[int(t) for t in range(T) if sol.x[T+t]>1e-6]}")
contract = 8.0     # illustrative monthly RA contract price, $/kW-month
print(f"  at an illustrative ${contract:.2f}/kW-month the battery's {max(gap.max(),0)-buy:.1f} MW is worth ${(max(gap.max(),0)-buy)*1000*contract:,.0f} for the month; the purchase costs ${buy*1000*contract:,.0f}")
for pm in (0.15, 0.17, 0.18):
    print(f"    PRM {pm:.0%}: peak requirement {(loadh*(1+pm)).max():.0f} MW")

# ------------------------------------------------------------------ SPP
print("\n=== SPP (illustrative LRE) ===")
pk, fp, fs, dr = 2000, 100, 40, 60
npd = pk - fp + fs - dr
for prm_ in (0.16,):
    rq = npd * (1 + prm_)
    tot_cap = 2110
    defic = max(rq - tot_cap, 0)
    print(f"  Net Peak Demand {pk}-{fp}+{fs}-{dr} = {npd}; requirement x {1+prm_} = {rq:.1f}; capacity {tot_cap}; deficient {defic:.1f} MW")
    print(f"  at CONE 85.61 $/kW-yr (2018 tariff copy) one year's cost of {defic:.1f} MW = ${defic*1000*85.61/1e6:.3f}m")

# ------------------------------------------------------------------ ERCOT
print("\n=== ERCOT ===")
voll, X_, mu_, sig = 5000.0, 2000.0, -270.54, 1284.96     # 2013 values, summer hours 15 to 18


def ordc(rs, rsns, lam=60.0):
    v = voll - lam
    d_ = 0.5
    mu_s, sig_s = d_ * mu_, d_ / np.sqrt(d_ ** 2 + (1 - d_) ** 2) * sig
    pi_ns = 1.0 if rsns < X_ else 1 - norm.cdf((rsns - X_ - mu_) / sig)
    pi_s = 1.0 if rs < X_ else 1 - norm.cdf((rs - X_ - mu_s) / sig_s)
    p_ns = 0.5 * v * pi_ns
    return 0.5 * v * pi_s + p_ns, p_ns, pi_s, pi_ns


print(f"  check against note 12: {ordc(4000, 4800)[1]:.2f} (it reports 20.83)")
for rs, rsns in [(6000, 6800), (4000, 4800), (3000, 3800), (2200, 3000), (1800, 2600)]:
    ps, pn, a_, b_ = ordc(rs, rsns)
    print(f"  R_S {rs}, R_SNS {rsns}: pi_S {a_:.4f} pi_NS {b_:.4f}  P_NS {pn:8.2f}  P_S {ps:8.2f} $/MWh")
print(f"  PNM threshold 3 x 105 = {3*105} $/kW-yr; 2025 PNM ~79 = {79/315:.0%} of it")
print(f"  CT net revenue 2025: 52.59 vs planning CONE 140: {52.59/140:.0%}")
# hours at the cap to earn CONE
print(f"  scarcity hours at $5,000 needed for CONE 140 $/kW-yr, CT at $40/MWh: {140000/(5000-40):.1f} h/yr")
print(f"  ...with Brattle-style CONE 200: {200000/(5000-40):.1f} h/yr")
pc_cap = 1e9
for gw, hrs in [(80, 30)]:
    pcv = pc_cap / (gw * 1000 * hrs)
    print(f"  PCM: $1bn / ({gw} GW x {hrs} h) = {pcv:,.2f} $/MWh-credit; per kW-yr {pc_cap/(gw*1e6):.2f}; "
          f"500 MW in 28 of 30 h = ${500*28*pcv/1e6:.2f}m")


# ------------------------------------------------------------------ MISO accreditation and risk metrics
print("\n=== MISO accreditation and metrics ===")
t1, t2, w1, w2, ratio = 68.0, 72.0, 0.20, 0.80, 0.99
isac = t1 * w1 + t2 * w2
sac = isac * ratio
print(f"  ISAC {t1} x {w1} + {t2} x {w2} = {isac:.1f} MW; SAC = {isac:.1f} x {ratio} = {sac:.2f} MW")
print(f"  summer revenue if it clears: {sac:.2f} x 424.30 x 92 = ${sac*424.30*92/1e6:.3f}m")
print(f"  2025/26 day-weighted rest of market: {(666.5*92+91.6*91+33.2*90+69.88*92)/365:.2f} vs IMM table 215.30")
print("  season  LOLE d  LOLH h  EUE MWh  h per event  MW depth  MRI share")
tot_l = 0.235 + 0.014 + 0.030 + 0.011
for n, a, b, c in [("Summer", .076, .235, 983.783), ("Fall", .010, .014, 22.066), ("Winter", .014, .030, 53.921), ("Spring", .010, .011, 17.793)]:
    print(f"  {n:7s}{a:6.3f}{b:8.3f}{c:9.1f}{b/a:10.2f}{c/b:11,.0f}{b/tot_l:9.1%}")

# ------------------------------------------------------------------ cross-market comparison
print("\n=== Common units, $/MW-day of each market's own accredited MW ===")
fx = 46.2878
for n, v in [("PJM 2028/29 BRA", 325.0), ("PJM 2029/30 cap", 337.83), ("PJM 2029/30 floor", 181.91), ("MISO 2026/27 annualized", 126.19),
             ("NYISO NYCA 2025/26 average spot", 4.28 * 1000 * 12 / 365), ("NYISO NYC 2025/26 average spot", 10.98 * 1000 * 12 / 365),
             ("ISO-NE FCA 18", 3.58 * 1000 * 12 / 365), ("ERCOT", 0.0)]:
    print(f"  {n:34s} {v:8.2f}")
print("\n=== Implied cost of unserved energy at the reliability target ===")
nc_u = 344.46 * 365
print(f"  PJM 2029/30: Net CONE {nc_u:,.0f} $/UCAP-MW-yr / 0.4529 MWh per MW-yr = {nc_u/0.4529:,.0f} $/MWh")
nc_u2 = 325.69 * 365
print(f"  PJM 2028/29: Net CONE {nc_u2:,.0f} / {40.99/100:.4f} = {nc_u2/(40.99/100):,.0f} $/MWh")
print(f"  ERCOT cap 5,000; IMM suggested 35,000 to 40,000; Turkish DAM cap 4,500 TL = {4500/fx:.2f} $/MWh")


print("\n=== Small derived figures quoted in the notes ===")
print(f"  MISO excess: 3.2% of requirement x 1.079 = {3.2*1.079:.2f} points of peak (MISO says 3.5)")
print(f"  ELCC revenue at cap: solar 10 x 0.102 x 337.83 x 365 = ${10*0.102*337.83*365:,.0f}; "
      f"4-hr storage 10 x 0.446 x 337.83 x 365 = ${10*0.446*337.83*365:,.0f}")
kup = 170 / 46.2878
print(f"  KUPST unit 170 TL = ${kup:.2f}/MWh; PJM 2028/29 rate 3,130.45 is {3130.45/kup:,.0f} times that")
print(f"  ISO-NE PFP: {PPR:,} x 0.9 x 6 h = {PPR*.9*6:,.0f} $/MW-yr = {PPR*.9*6/12000:.3f} $/kW-month")

# ------------------------------------------------------------------ Turkey
print("\n=== Turkey ===")
pay = [0.0, 70700000.0, 69398203.69, 60564391.37, 43843932.21, 70700000.0, 70700000.0, 60011788.98, 70700000.0, 1705109.92,
       67476573.8, 70700000.0, 70700000.0, 70700000.0, 70700000.0, 70700000.0, 70700000.0]
tot = sum(pay)
print(f"  June 2026 total {tot:,.2f} TL over {len(pay)} plants; plants at the top value {sum(1 for p in pay if p==70700000)}")
print(f"  70,700,000 / {tot:,.0f} = {70700000/tot:.4%}; 7% of 1.01bn = {0.07*1.01e9:,.0f}")
print(f"  if half is eq(2), half eq(3): each route {tot/2:,.0f}")
smb, dmb = 420.396, 3283.5
tmb = smb + dmb
print(f"  TMB = {tmb:.3f}")
kg, kko = 500, 0.40
a1 = 13 * kg * smb
a2 = 997969
k0 = kko * (a1 + a2)
print(f"  eq(3) baseline day: {a1:,.0f} + {a2:,} = {a1+a2:,.0f}; x {kko} = {k0:,.0f} TL")
fx = 46.2878
print(f"  = {k0/kg:,.0f} TL/MW-day = ${k0/kg/fx:.2f}/MW-day of installed capacity")
full = kko * 24 * kg * smb
print(f"  ceiling (all 24 hours at or below DMB): {full:,.0f} TL/day = {full/kg:,.0f} TL/MW-day = ${full/kg/fx:.2f}/MW-day")
print(f"  70.7m TL for an illustrative 800 MW plant, 30 days: {70.7e6/800/30:,.0f} TL/MW-day = ${70.7e6/800/30/fx:.2f}/MW-day")
print(f"  PJM 2028/29 $325 UCAP x CC rating 0.78 = ${325*.78:.2f} per ICAP MW-day; ratio to Turkish example {325*.78/(70.7e6/800/30/fx):.1f}x")
SMB = {"gas": 420.396, "coal": 500.0}
KG = {"gas": 12000, "coal": 3000}
KKO = {"gas": 0.40, "coal": 0.55}
d = sum(SMB[i] * KG[i] * KKO[i] for i in SMB)
kao = {i: SMB[i] * KG[i] * KKO[i] / d for i in SMB}
print(f"  eq(1), illustrative coal SMB and MW: KAO {({k: round(v,4) for k,v in kao.items()})}")
B = 505e6
print(f"  eq(2) a 800 MW gas plant: {kao['gas']*B*800/KG['gas']:,.0f} TL")
print("  eq(4)/(5) budget test, B = 505m TL")
y, dd = 300e6, 400e6
print(f"    domestic {y/1e6:.0f}m, others {dd/1e6:.0f}m: others scaled by ({B/1e6:.0f}-{y/1e6:.0f})/{dd/1e6:.0f} = {(B-y)/dd:.4f}")
y2 = 600e6
print(f"    domestic {y2/1e6:.0f}m > B: domestic scaled by {B/y2:.4f}, others get 0")
print(f"  failing the 20% instruction test: month's payment 0; loses e.g. {70.7:.1f}m TL")
```

Output **[L]**:

```text
=== ISO-NE Pay-for-Performance (illustrative event, real rate $3,500/MWh since 2026-09-01) ===
BR = (23,000+2,300)/28,000 = 0.9036
  Gas A, tripped     obligation  361.43 actual    0 score  -30.119 MWh  payment $    -105,417
  CC B, on line      obligation  271.07 actual  300 score    2.411 MWh  payment $       8,438
  Solar C, no CSO    obligation    0.00 actual   50 score    4.167 MWh  payment $      14,583
Gas A, 2 hours (24 intervals): $-2,530,000; base payment $1,432,000
monthly stop loss if the max clearing price is the $14.525 starting price: $5,810,000
month net: $-1,098,000; stop loss not reached, it takes 4.59 h of outage; annual limit 3 x 4,378,000 = $13,134,000
break-even hours of full outage per year at BR 0.9: 13.64 h

BR cap at 1.0 (FERC EL25-106). load+rr = 29,680; CSO 28,000; raw BR 1.060
  capped: under-performers 1500 MW, over-performers 3180 MW, charges fall short of credits
  net credit gap 1680 MW = load+rr - CSO = 1680 MW
  if credits are scaled pro rata: effective rate 1,651 $/MWh on over-performance

CAR-SA seasonal payment rates, memo eq (4), illustrative
  denominator 0.1368; summer 9.556, winter 14.334 $/MRIC-kW-mo
  check annual: 32,680.8 = 32,680.8; ratio 0.667 = MRI ratio 0.667
  same result by linear solve: [ 9.556 14.334]
FCA 18: cleared at 39.4% of Net CONE; 31,556 MW x 3.58 x 12 = $1.356bn
modified BR cap examples from the deck: 1.355, 1.444

=== MISO ===
  PRM Summer: 135,391/125,531-1 = 7.9%
  PRM Fall: 123,878/111,042-1 = 11.6%
  PRM Winter: 126,356/106,248-1 = 18.9%
  PRM Spring: 125,654/101,854-1 = 23.4%
  annualized rest of market: 126.19
  annualized Zone 9: 123.12
  annualized Zones 8,10: 116.06
  system MRI at criterion = sum LOLH = 0.290 MWh/MW-yr
  illustrative Net CONE $90,000/MW-yr: scaling factor 310,345 $/MWh
    Summer: 310,345 x 0.235 / 92 =  792.73 $/MW-day
    Fall: 310,345 x 0.014 / 91 =   47.75 $/MW-day
    Winter: 310,345 x 0.03 / 90 =  103.45 $/MW-day
    Spring: 310,345 x 0.011 / 92 =   37.11 $/MW-day
    annual check 90,000; average 246.58
  convex MRI, illustrative e-folding 2,500 MW for summer: price at +3.2% of 135,391 MW
    792.73 x exp(-4,333/2500) = 140.12
  CDC base (s.5.8): 120,000/365 x 92 = 30,247 $/MW-season; x 2.748 = 83,118; 50 MW = $4.156m
  ACP cap (App. M): 120,000/92 = 1,304.35 $/MW-day summer; a full season at the cap pays 120,000 = 1 x CONE
  four seasons at their caps pay 480,000 = 4 x CONE
  Final PRMR opt out: (1000-50+0) x 1.025 x 1.099 = 1070.2 MW; without adder 1050.7
  PRA LP (HiGHS): two subregions, sloped demand as steps, a subregional import limit
    cleared: {'N1': 900.0, 'N2': 160.0, 'N3': 0.0, 'S1': 300.0, 'S2': 140.0, 'S3': 0.0} [950.0, 50.0, 0.0, 450.0, 50.0, 0.0]
    systemBalanceSP 120.00; SRIC shadow 80.00; North ACP 120.00; South ACP 200.00; min with seasonal CONE cap 1,304.35: 200.00

=== NYISO, tariff curve points in $/kW-month of ICAP ===
  winter 2026/27 against winter 2025/26, reference point and maximum
    NYCA  ref   4.33 ->   4.13 (-4.6%); max  16.39 ->  14.16; monthly peaker cost 9.44; cap binds below 70.9% of requirement
    G-J   ref   5.29 ->   3.69 (-30.2%); max  19.99 ->  13.23; monthly peaker cost 8.82; cap binds below 61.2% of requirement
    NYC   ref  14.64 ->  10.18 (-30.5%); max  34.83 ->  21.10; monthly peaker cost 14.07; cap binds below 80.7% of requirement
    LI    ref   8.78 ->   8.36 (-4.8%); max  36.37 ->  30.82; monthly peaker cost 20.55; cap binds below 51.6% of requirement
  NYCA winter 2026/27 at 105.8%: 4.13 x (1.12-1.058)/0.12 = 2.134 $/kW-mo ICAP
  slope 0.344 $/kW-mo per point of requirement
  UCAP translation with illustrative d 0.35: 2.134/(1-0.35) = 3.283 $/kW-mo; 100 MW UCAP = $328,282/month
  same supply on the NYCA summer 2025/26 curve: 2.955
  G-J at 16.4% of surplus is past its 15% zero crossing: own line 0.00, so it takes the NYCA price by nesting
  ICAP requirement 31,500 x 1.244 = 39,186 MW
  reference point from Net CONE, my algebra: 3.9 x 0.12/(0.12-0.015) = 4.457
  storage CAF: 100 MW 2-hr at 65% = 65 MW, 4-hr at 79% = 79 MW, before the outage derate
  non-firm gas 2026/27: 200 MW in NYC at 59% = 118 MW

=== California Slice-of-Day (illustrative day, LP with HiGHS) ===
  peak requirement 1148 MW at hour 18; worst open gap without storage 528 MW
  flat purchase needed with the battery cycled by the LP: 434.3 MW
  without the battery the purchase would be 528.4 MW; battery value 94.1 MW on a 120 MW / 240 MWh unit
  battery discharges in hours [18, 19, 20]; charges in [15, 16, 17]
  at an illustrative $8.00/kW-month the battery's 94.1 MW is worth $752,924 for the month; the purchase costs $3,474,526
    PRM 15%: peak requirement 1119 MW
    PRM 17%: peak requirement 1139 MW
    PRM 18%: peak requirement 1148 MW

=== SPP (illustrative LRE) ===
  Net Peak Demand 2000-100+40-60 = 1880; requirement x 1.16 = 2180.8; capacity 2110; deficient 70.8 MW
  at CONE 85.61 $/kW-yr (2018 tariff copy) one year's cost of 70.8 MW = $6.061m

=== ERCOT ===
  check against note 12: 20.83 (it reports 20.83)
  R_S 6000, R_SNS 6800: pi_S 0.0000 pi_NS 0.0000  P_NS     0.10  P_S     0.10 $/MWh
  R_S 4000, R_SNS 4800: pi_S 0.0094 pi_NS 0.0084  P_NS    20.83  P_S    44.01 $/MWh
  R_S 3000, R_SNS 3800: pi_S 0.1057 pi_NS 0.0536  P_NS   132.27  P_S   393.46 $/MWh
  R_S 2200, R_SNS 3000: pi_S 0.3561 pi_NS 0.1614  P_NS   398.62  P_S  1278.11 $/MWh
  R_S 1800, R_SNS 2600: pi_S 1.0000 pi_NS 0.2490  P_NS   615.15  P_S  3085.15 $/MWh
  PNM threshold 3 x 105 = 315 $/kW-yr; 2025 PNM ~79 = 25% of it
  CT net revenue 2025: 52.59 vs planning CONE 140: 38%
  scarcity hours at $5,000 needed for CONE 140 $/kW-yr, CT at $40/MWh: 28.2 h/yr
  ...with Brattle-style CONE 200: 40.3 h/yr
  PCM: $1bn / (80 GW x 30 h) = 416.67 $/MWh-credit; per kW-yr 12.50; 500 MW in 28 of 30 h = $5.83m

=== MISO accreditation and metrics ===
  ISAC 68.0 x 0.2 + 72.0 x 0.8 = 71.2 MW; SAC = 71.2 x 0.99 = 70.49 MW
  summer revenue if it clears: 70.49 x 424.30 x 92 = $2.752m
  2025/26 day-weighted rest of market: 216.63 vs IMM table 215.30
  season  LOLE d  LOLH h  EUE MWh  h per event  MW depth  MRI share
  Summer  0.076   0.235    983.8      3.09      4,186    81.0%
  Fall    0.010   0.014     22.1      1.40      1,576     4.8%
  Winter  0.014   0.030     53.9      2.14      1,797    10.3%
  Spring  0.010   0.011     17.8      1.10      1,618     3.8%

=== Common units, $/MW-day of each market's own accredited MW ===
  PJM 2028/29 BRA                      325.00
  PJM 2029/30 cap                      337.83
  PJM 2029/30 floor                    181.91
  MISO 2026/27 annualized              126.19
  NYISO NYCA 2025/26 average spot      140.71
  NYISO NYC 2025/26 average spot       360.99
  ISO-NE FCA 18                        117.70
  ERCOT                                  0.00

=== Implied cost of unserved energy at the reliability target ===
  PJM 2029/30: Net CONE 125,728 $/UCAP-MW-yr / 0.4529 MWh per MW-yr = 277,606 $/MWh
  PJM 2028/29: Net CONE 118,877 / 0.4099 = 290,014 $/MWh
  ERCOT cap 5,000; IMM suggested 35,000 to 40,000; Turkish DAM cap 4,500 TL = 97.22 $/MWh

=== Small derived figures quoted in the notes ===
  MISO excess: 3.2% of requirement x 1.079 = 3.45 points of peak (MISO says 3.5)
  ELCC revenue at cap: solar 10 x 0.102 x 337.83 x 365 = $125,774; 4-hr storage 10 x 0.446 x 337.83 x 365 = $549,953
  KUPST unit 170 TL = $3.67/MWh; PJM 2028/29 rate 3,130.45 is 852 times that
  ISO-NE PFP: 3,500 x 0.9 x 6 h = 18,900 $/MW-yr = 1.575 $/kW-month

=== Turkey ===
  June 2026 total 1,009,999,999.97 TL over 17 plants; plants at the top value 10
  70,700,000 / 1,010,000,000 = 7.0000%; 7% of 1.01bn = 70,700,000
  if half is eq(2), half eq(3): each route 505,000,000
  TMB = 3703.896
  eq(3) baseline day: 2,732,574 + 997,969 = 3,730,543; x 0.4 = 1,492,217 TL
  = 2,984 TL/MW-day = $64.48/MW-day of installed capacity
  ceiling (all 24 hours at or below DMB): 2,017,901 TL/day = 4,036 TL/MW-day = $87.19/MW-day
  70.7m TL for an illustrative 800 MW plant, 30 days: 2,946 TL/MW-day = $63.64/MW-day
  PJM 2028/29 $325 UCAP x CC rating 0.78 = $253.50 per ICAP MW-day; ratio to Turkish example 4.0x
  eq(1), illustrative coal SMB and MW: KAO {'gas': 0.7098, 'coal': 0.2902}
  eq(2) a 800 MW gas plant: 23,896,716 TL
  eq(4)/(5) budget test, B = 505m TL
    domestic 300m, others 400m: others scaled by (505-300)/400 = 0.5125
    domestic 600m > B: domestic scaled by 0.8417, others get 0
  failing the 20% instruction test: month's payment 0; loses e.g. 70.7m TL
```

### Inferences
- **Prices cannot be compared without accreditation.** MISO's \$424.30 summer buys a MW only for 92 days, and PJM's \$325 buys it for 365 at a lower rating. Annualized and per installed MW, the gap narrows sharply. MISO's existing solar is also accredited far above PJM's, about 68% in non-winter seasons against PJM's annual 7%. The monitor expects that to halve with direct loss-of-load accreditation.
- **MISO's fall from \$666.50 to \$424.30 is a demand curve doing its job.** A vertical curve would have cleared at \$1. Sloped curves remove the cliff, at the price of paying for capacity beyond the target. Turkey has neither cliff nor slope, since the budget is fixed.
- **Prompt markets are winning.** ISO-NE joins MISO and NYISO. PJM's forward auction has been compressed to about 23 months. A three-year forward signal did not bring supply fast enough in PJM. Whether a one-month-ahead signal brings investment at all is not settled by anything I read.
- **The choice of reference technology moves real money.** NYISO's battery reference is within 1% of a CT in NYC but 43% lower upstate. If the Turkish debate reaches a reference unit, storage versus gas is a live question.
- **California's hourly test is the best fit for a solar-heavy system.** Its 120 MW battery counting as 94 MW in my example shows what a peak-only test would miss. If Turkey's solar growth moves the net peak into the evening, this is the design to study.

### Gaps
- **NYISO:** the ICAP Manual, Summer 2026 curve values, peaker derating factors, level of excess values, the 2026/27 IRM, and why ER26-2959 cut Winter 2026/27 reference points by about 30% in G-J and NYC. `nyiso.com` failed DNS.
- **California:** every CPUC decision number and text, the SOD counting rules, penalty amounts, RAAIM, the CPM soft offer cap, the PCIA market price benchmark, Local and Flexible requirement values. All unconfirmed.
- **SPP:** PBA and fuel-assurance formulas. The PRM, CONE and deficiency payment were read on 2026-12-28; see the SPP section above.
- **MISO:** Module E-1 text (my guessed URL 404'd), CONE by zone, RBDC data, the 2026/27 opt-out adder. The 2025/26 day-weighted average differs from the IMM table by \$1.33.
- **ISO-NE:** Market Rule 1 III.13 text. CAR-SA is a proposal, and its outcome is unknown.
- Direct loss-of-load accreditation at MISO: BPM-011 r35 contains no such text. Only the IMM and a MISO seminar mention it.

## ERCOT has no capacity market. What does it use instead, and how is the Performance Credit Mechanism defined?

### Takeaway
ERCOT pays for adequacy through energy and reserve prices capped at \$5,000/MWh, with shortage priced since 2025-12-05 by Ancillary Service Demand Curves that replaced the ORDC adder, backed by a formal three-part reliability standard and a growing set of out-of-market services. The Performance Credit Mechanism exists only as statute: HB 1500 defines its 14 conditions and a \$1 billion annual net cost cap, the PUCT shelved it in December 2024, and the 2026 Reliability Standard Assessment is the live route for any change.

### Cited Findings

**What ERCOT uses instead**

| Tool | What it does | Status | Source |
|---|---|---|---|
| Energy-only design | Shortage revenue is "the primary mechanism that drives revenue and signals investment decisions" | Current | **[S-IMM]** [ERCOT 2025 SOM](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf) |
| RTC+B | Real-time co-optimization of energy and reserves, live 2025-12-05 | Current | **[S-IMM]** same |
| ASDCs | Penalty prices for each reserve shortage. Above 3,000 MW of reserves the up-reserve curves together make up a fixed Aggregate ORDC, which runs to 10,702 MW at a VOLL of \$5,000. Corrected 2026-12-28 | Current. "ASDC Review" is ERCOT's top 2026 RTC item | **[P]** [Nodal Protocols Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) (2026-12-01), 4.4.12(4), (6) and (7), pp. 4-80 to 4-84; status **[S-IMM]** same |
| ORDC | Adder ended with RTC. Active 57 hours in 2025, under \$0.02/MWh of the average price | Retired 2025-12-05 | **[S-IMM]** same |
| RDPA | Adjusts prices for out-of-market reliability actions such as RUC | Current | **[S-IMM]** same |
| Reliability standard | 16 TAC §25.508, assessed at least every three years | 2026 assessment under way | **[P]** [rule, LII copy](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508) |
| FFSS | Paid fuel-backed standby, up to \$54m a year. Deployed for 470 MW in February 2025 | Current | **[S-IMM]** same |
| ERS | Out-of-market payment to raise supply or cut demand | Current | **[S-IMM]** same |
| DRRS | HB 1500 reserve, created as an operating reserve by NPRR 1309. A separate proposal, NPRR 1310, would add a resource adequacy payment | NPRR 1309 approved by the PUCT on 2026-07-09, not in force: it applies upon system implementation, a project of 20 to 30 months. NPRR 1310 still pending on 2026-12-28, with no vote. Updated 2026-12-28 | **[P]** [PUCT Report, 2026-07-09](https://www.ercot.com/files/docs/2026/07/11/1309NPRR-35-PUCT-Report-070926.docx); [NPRR 1310 status page](https://www.ercot.com/mktrules/issues/NPRR1310) |
| Forward Capacity Procurement | NPRR 1315. ERCOT may buy extra capacity to prevent an expected emergency, up to two years ahead for a local constraint and for the current or next season for a system-wide shortage. The monitor opposed it as "discriminatory out-of-market contracting" | Approved by the PUCT on 2026-07-09, in force since 2026-07-10. Updated 2026-12-28 | **[P]** [PUCT Report, 2026-07-09](https://www.ercot.com/files/docs/2026/07/13/1315NPRR-24-PUCT-Report-070926.docx); [Nodal Protocols Section 6](https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx) (2026-12-01), 6.5.1.1(4) and (5); quote **[S-IMM]** same |

ERCOT's own texts in this table were read 2026-12-28 from another network, because ercot.com refuses this one.

- The monitor's sharpest finding: "the VOLL underlying the ASDCs is substantially less than the VOLL implied by a 1-in-10 reliability standard", and it recommends \$35,000 to \$40,000/MWh for shallow-shortage segments **[S-IMM]** — same source.
- Timeline as the monitor gave it: ERCOT files RSA results in August 2026, IMM review in September, workshops and Commissioner decisions October to December, "subject to change" **[S-IMM]** — same source. I could not confirm whether the August filing happened.
- CONE: legacy \$105/kW-yr, planning \$140/kW-yr approved July 2024, and a Brattle review that "could result in a CONE value above \$200 per kW-year" **[S-IMM]** — same source.

#### Calculation 4.1: Shortage pricing

1. **What it produces.** The scarcity component of real-time prices. Load pays it through the energy price. All generators and reserve providers receive it.
2. **Formula.** The ORDC as it ran until 2025-12-05, in the form a sibling researcher read from the page images of the ERCOT staff and Hogan paper:

$$v=VOLL-\lambda,\qquad\pi(R)=\begin{cases}LOLP(R-X) & R\ge X\\1 & R<X\end{cases}$$

$$LOLP_{NS}(y)=1-\Phi\left(\frac{y-\mu}{\sigma}\right),\qquad LOLP_{S}(y)=1-\Phi\left(\frac{y-0.5\,\mu}{0.707\,\sigma}\right)$$

$$P_{NS}=0.5\,v\,\pi_{NS}(R_{SNS}),\qquad P_{S}=0.5\,v\,\pi_{S}(R_{S})+P_{NS}$$

   The monitor states the principle as "the product of VOLL and the probability of load shed". Since 2025-12-05 this is embedded: each reserve product $k$ has a curve $ASDC_k(R_k)$, the co-optimization prices shortage directly, and

$$\sum_{k\in up}ASDC_k\equiv AORDC\qquad\text{(above 3,000 MW)}$$

   by Commission policy. $\lambda$: system energy price, \$/MWh. $R_S$: online reserves. $R_{SNS}$: online plus offline reserves available within 30 minutes. $X$: minimum contingency level. $\mu$, $\sigma$: mean and standard deviation of hourly reserve error. $\Phi$: standard normal CDF. $AORDC$: fixed Aggregate ORDC from pre-RTC outcomes. The sum adds the curves' quantities at each price. The curve runs to 10,702 MW at a VOLL of \$5,000, and every step above the AS Plan goes onto the Non-Spin curve. Corrected 2026-12-28 from [Nodal Protocols Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) (2026-12-01), 4.4.12(4), (6) and (7), pp. 4-80 to 4-84 **[P]**.
3. **Source.** ERCOT 2025 SOM, Chapter I.D, Recommendation 2024-1, Appendix on RTC **[S-IMM]** — [report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf). Formula: **[S]** — `12-calc-reserves-scarcity-as.md`, Calculation 1.1, reading the [ERCOT staff and Hogan paper, 2013](https://lmpmarketdesign.com/papers/Back_Cast_of_Interim_Solution_B_Improve_Real_Time_Scarcity_Pricing_Whitepaper.pdf). That note is the full treatment of reserve pricing. ERCOT's own methodology documents returned 403 to me. The paper is a 2013 back-cast, not the final protocol.
4. **Across markets.** PJM, MISO and others also have reserve shortage pricing, but a capacity market carries the fixed-cost signal. In ERCOT, shortage pricing is the signal.
5. **Worked example, 2013 parameters for summer hours 15 to 18, not current [L].** μ −270.54, σ 1,284.96, X 2,000 MW, VOLL \$5,000, λ \$60, so $v$ = 4,940:

| $R_S$, MW | $R_{SNS}$, MW | $\pi_S$ | $\pi_{NS}$ | $P_{NS}$, \$/MWh | $P_S$, \$/MWh |
|---:|---:|---:|---:|---:|---:|
| 6,000 | 6,800 | 0.0000 | 0.0000 | 0.10 | 0.10 |
| 4,000 | 4,800 | 0.0094 | 0.0084 | 20.83 | 44.01 |
| 3,000 | 3,800 | 0.1057 | 0.0536 | 132.27 | 393.46 |
| 2,200 | 3,000 | 0.3561 | 0.1614 | 398.62 | 1,278.11 |
| 1,800 | 2,600 | 1.0000 | 0.2490 | 615.15 | 3,085.15 |

   At 4,000 and 4,800 MW my code gives $P_{NS}$ \$20.83, matching note 12.

   Investment signal, illustrative CT at \$40/MWh: CONE \$140/kW-yr needs 140,000 / 4,960 = **28.2 hours** a year at the cap, and \$200/kW-yr needs 40.3 hours. Actual 2025 net revenue for a CT was \$52.59/kW-yr, 38% of \$140.
6. **Published data.** ERCOT posts settlement prices and reserves through its MIS and API (see `02-ercot-spp.md`). The sibling note names `NP4-212-CD` for ASDCs.
7. **Turkish counterpart.** SMF in deficit, and the imbalance wedge: EDT(−) with AFL × 1.05 at the ceiling (baseline section 4). Both raise price in shortage. ERCOT's curve prices reserves against a probability, while Turkey's is a stack position plus a percentage. Turkey's 4,500 TL cap is about \$97, so a shortage signal of this kind could not carry fixed cost there.

#### Calculation 4.2: Peaker Net Margin

1. **What it produces.** A circuit breaker on the price cap.
2. **Formula.**

$$PNM_y=\sum_{t\in y}\max(RTEP_t-10\times GasIndex_d,0)\times\frac{min_t}{60}$$

$$PNM_y>3\times CONE=\$315{,}000/MW\text{ on day }d^*:\quad \text{day-ahead offer cap and VOLL}\to\$2{,}000\text{ from day }d^*+2\text{ to year-end}$$

   Corrected 2026-12-28 from [16 TAC §25.509](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509) and [Nodal Protocols Section 4](https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx) (2026-12-01), 4.4.11 and 4.4.11.1, pp. 4-78 to 4-79 **[P]**. $RTEP$: ERCOT Hub Average 345 kV price, \$/MWh. $GasIndex$: Katy fuel index price, \$/MMBtu. $min_t$: minutes in the interval. The first line used to be from memory and left out the interval factor. The second used to drop the cap at once. Real-time offers are capped at \$2,000 all year. A second brake, the Emergency Pricing Program, also lowers the day-ahead cap and the VOLL to \$2,000 after a total of 12 hours at or above \$5,000 within a rolling 24 (4.4.11(1)(a)(i), pp. 4-76 to 4-77, in force since 2025-12-05).

3. **Source.** ERCOT 2025 SOM §VII.E: "If PNM exceeds three times the CONE over a calendar year, or \$315 per kW-year, the System-Wide Offer Cap (SWCAP) is reduced from \$5,000 per MWh to \$2,000 per MWh for the rest of that year" **[S-IMM]** — [report](https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf).
4. **Across markets.** No analogue. Others cap offers and auctions, not cumulative rent.
5. **Worked example, real [L].** 3 × \$105 = \$315/kW-yr. 2025 PNM of about \$79/kW is 25% of the threshold. The threshold has been hit once, on 2021-02-16.
6. **Published data.** ERCOT's PNM report; the monitor's Figure 57.
7. **Turkish counterpart.** The cap rule in EPİAŞ's procedure: if DAM hits the cap for 20 hours in a month, the cap falls 20%, down to 12.5% of VoLL, and resets on April 1 and October 1. It was later suspended by a provisional article (baseline section 10). Same idea, a brake after too much scarcity, but counted in hours, not cumulative rent.

#### Calculation 4.3: The Performance Credit Mechanism

1. **What it would have produced.** Credits earned by dispatchable generation that is available in the tightest hours, bought centrally, with the cost to LSEs. It is **not in force**.
2. **Definition, PURA §39.1594(a), as enacted by HB 1500.** The PUCT "may not require retail customers or load-serving entities ... to purchase credits designed to support a required reserve margin or other capacity or reliability requirement unless" all of these hold:

| # | Condition |
|---:|---|
| 1 | Net cost to the market does not exceed \$1 billion annually, less the cost of interim or bridge solutions. The PUCT may adjust by highest net peak demand and inflation, base year 2026 |
| 2 | Credits are available only for dispatchable generation |
| 3 | ERCOT procures centrally, in a manner designed to prevent manipulation by affiliates |
| 4 | A generator cannot receive credits above the generation it bid into the forward market |
| 5 | A unit earns a credit only for being available to perform in real time during the tightest intervals of low supply and high demand, defined seasonally |
| 6 | A penalty structure, with a net benefit to load, applies to generators that bid forward and do not meet the full obligation |
| 7 | Any program reliability standard balances benefit against cost, on an evaluation by the market monitor |
| 8 | A single ERCOT-wide clearing price, with no locational differentiation |
| 9 | Bridge market changes end no later than one year after implementation |
| 10 | ERCOT begins real-time co-optimization before the program starts |
| 11 | All elements start on a single date |
| 12 | Costs and collateral give no advantage to LSEs that own generation |
| 13 | Secured credit and collateral rules protect other participants |
| 14 | The monitor has authority and resources to investigate manipulation |

   Reduced to a formula, on my reading:

$$NetCost=\sum_y P\times PC_y\le\$1\text{bn}\times g_{peak}\times g_{inflation}$$

$$PC_{r}=\sum_{h\in H}\min(A_{r,h},B_r)$$

   $H$: seasonally defined tightest intervals. $A$: real-time availability. $B$: forward quantity bid. $P$: single ERCOT-wide clearing price. Subsection (b): "This section does not require the commission to adopt a reliability program". Subsection (d) requires an updated cost and effect assessment first.
3. **Source.** Enrolled HB 1500, 88th Legislature, adding §39.1594 **[P]** — [HB 1500](https://capitol.texas.gov/tlodocs/88R/billtext/html/HB01500F.htm). My attempt to read the codified chapter returned a shell page, so I rely on the enrolled text. The formula is mine, not statutory.
4. **Across markets.** Unusual: credits are earned **after the fact**, on performance in tight hours, and only dispatchable resources qualify. PJM and ISO-NE pay for capacity up front, then settle performance. The PCM has no up-front capacity payment, so it resembles a market made up only of the performance leg.
5. **Worked example, illustrative 80 GW and 30 hours, real \$1bn cap [L].** \$1bn / (80,000 MW × 30 h) = **\$416.67 per MWh-credit**. A 500 MW unit available in 28 of 30 hours earns 500 × 28 × 416.67 = **\$5.83m**, or \$11.67/kW-yr. Across all 80 GW the cap is worth only \$12.50/kW-yr, against a planning CONE of \$140.
6. **Published data.** None, since it was never implemented.
7. **Turkish counterpart.** The closest is eq. (3) of the capacity mechanism, in that both pay more when the market is tight relative to a plant's costs, and both are capped by a budget. The differences: Turkey pays gas and domestic coal by source type, and its money is a transfer through the transmission tariff. The PCM would be an ERCOT-wide market price on a forward-cleared quantity with penalties.

**Status of the PCM.**
- January 2023: the PUCT voted to adopt the PCM as its market design option, then directed that it wait for the 88th Legislature, which passed HB 1500 **[S]** — search summaries of [Renewable Energy World](https://www.renewableenergyworld.com/energy-business/policy-and-regulation/texas-adopts-new-performance-credit-mechanism-to-ensure-resource-adequacy/) and a [PUCT filing in Project 53298](https://interchange.puc.texas.gov/Documents/53298_23_1265741.PDF). Both returned 403 when I tried to open them.
- 2024-03-07: regulators slowed development, tying it to RTC **[S]** — [Utility Dive](https://www.utilitydive.com/news/texas-regulators-slow-development-performance-credit-mechanism-PCM/709705/).
- December 2024, by my dating: the PUCT "has unanimously decided to shelve the proposed \$1 billion Performance Credit Mechanism", citing analysis that it could cost up to \$5.7bn a year without enough reliability gain. Commissioner Hjaltman: "We're just putting it on the shelf" **[S]** — [Electricity Today](https://www.electricity-today.com/news/texas-puc-shelves-1b-grid-credit-mechanism). The article is undated. I date it from its mention of Commissioner Cobos's December departure and of RTC going live "towards the end of next year".
- The ERCOT monitor's 2025 report does not use the term at all **[L]**, a word search of the PDF.

**The reliability standard, in force.** 16 TAC §25.508(b): frequency "equal to or less than one event per ten years on average, i.e., 0.1 loss of load expectation". Duration: "must be less than 12 hours, with a 1.00 percent exceedance tolerance". Magnitude: below the MW of load shed "that can be safely rotated" **[P]** — [rule](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-508). Note the unit is events, not days, and the exceedance tolerance has no PJM equivalent.

### Inferences
- **The \$1bn cap fixes the PCM's size.** At about \$12.50/kW-yr across 80 GW, it could not fund a new plant, only tilt existing ones. That the statute's cap is roughly 9% of planning CONE is probably why the debate moved on. The article's \$5.7bn and the statute's \$1bn do not obviously fit. Gross versus net cost may explain it, but I cannot confirm that.
- **A standard without a market is an open question.** The monitor asks the Commission to clarify whether the standard is "a binding requirement" or "an aspirational benchmark". The answer decides whether Texas ends up with a capacity product by another name.
- **Out-of-market programs are the real story.** FFSS, ERS, residential DR and NPRR 1315 each pay for reliability outside prices, and the monitor warns each one shrinks shortage revenue. It is the same logic as a capacity payment, in pieces.
- **For Turkey:** ERCOT shows what a capped energy-only market must do as reserves tighten. A cap near \$97 makes this route impossible without a separate payment, which Turkey already has.

### Gaps
- ERCOT's own ORDC and ASDC methodology, including μ, σ and the 2026 parameters: ERCOT's site returned 403, so the table above is illustrative.
- 2026 RSA results, and whether ERCOT filed market design options.
- E3's PCM design and cost numbers. PUCT Interchange returned 403. The \$5.7bn comes from one trade article.
- Texas Energy Fund and SB 6 details beyond the monitor's mention. I did not research them here.
- The date of the shelving vote from a primary source.

## How are performance penalties calculated: PJM Performance Assessment Intervals and ISO-NE Pay-for-Performance?

### Takeaway
Both markets pay for capacity up front, then in each five-minute emergency interval compare each resource with its share of what the system needed and settle the difference at a very high rate: about \$3,130/MWh in PJM for 2028/29 and \$3,500/MWh in ISO-NE since 2026-09-01. PJM's Winter Storm Elliott charges of \$1.80bn over 277 intervals, 45% of that year's auction revenue, show the scale, and the balancing ratio is capped at 1.0 in PJM and, by a January 2026 FERC order, in ISO-NE.

### Cited Findings

#### Calculation 5.1: PJM Performance Assessment Intervals

1. **What it produces.** Non-Performance Charges paid by under-performers, and Bonus Performance Credits paid to over-performers, including resources with no capacity commitment. It is a transfer among suppliers, with no cost to load.
2. **Formula.**

$$BR_i=\min\left(\frac{Gen_i+Stor_i+\max(NetImp_i,0)+Bonus^{DR}_i+Bonus^{PRD}_i}{\sum UCAP^{gen+stor}},\;1\right)$$

$$Exp_{r,i}=UCAP_r\times BR_i\quad(\text{generation, storage}),\qquad Exp_{r,i}=Committed_r\quad(\text{DR})$$

$$Short_{r,i}=\max(Exp_{r,i}-Act_{r,i},0)$$

$$Rate=\frac{NetCONE^{ICAP}\times D/30}{N},\qquad Charge_{r,i}=Short_{r,i}\times Rate$$

$$\sum_i Charge_{r,i}\le1.5\times RCP\times UCAP^{max}_r\times D$$

$$Bonus_{r,i}=\max(Act_{r,i}-Exp_{r,i},0),\qquad Credit_{r,i}=\frac{Bonus_{r,i}}{\sum_r Bonus_{r,i}}\times Pool_i$$

   $i$: Performance Assessment Interval, one Real-Time Settlement Interval. $Act$: metered output plus real-time reserve or regulation assignment. $D$: days in the Delivery Year. $N$: settlement intervals in an hour, 12. $UCAP^{max}_r$: highest commitment up to the end of the month. Excused: approved planned or maintenance outages, units not scheduled by PJM, unless due to the unit's own parameter limits or a market offer above cost. No netting across intervals.

   **Trigger** (ER23-1996): Condition 1 is a Primary Reserve Shortage plus one of Voltage Reduction Warning and Reduction of Non-Critical Plant Load, Manual Load Dump Warning, Maximum Emergency Generation Action, or Voltage Reduction Warning and Curtailment of Non-Essential Building Load. Condition 2 is one of Deploy All Resources Action, Voltage Reduction Action, Manual Load Dump Action, or Load Shed Directive. The condition must hold for the entire interval.
3. **Source.** Attachment DD §10A, effective 2026-06-27, ER26-2319 **[P]** — [OATT](https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf). Manual 18 Rev. 63 §8.4A, §9.1.10 **[P]** — [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf). The balancing ratio's cap: "the Balancing Ratio shall not exceed a value of 1.0". Limit: "1.5 times the RPM Base Residual Auction clearing price". Non-Curtailment Charge, §10B, from 2028/29: $Short\times50\%\times Rate$ for DR and PRD outside PAIs.
4. **Across markets.** See the table under 5.2. MISO has no equivalent: its cleared capacity must offer into energy markets, and pays a replacement charge for long outages. NYISO relies on outage-based derates. California used RAAIM, unconfirmed here.
5. **Worked example, illustrative event, real 2028/29 rate [L].**
   - Rate: 257.297 × 365 / 30 = \$3,130.45/MWh, / 12 = **\$260.87/MW-interval**.
   - BR: (118,500 gen and storage + 3,000 imports + 500 DR bonus) / 137,000 = 0.8905.
   - Unit: 500 MW UCAP, Expected 445.26 MW, Actual 120 MW, Shortfall 325.26 MW.
   - One interval: 325.26 × 260.87 = \$84,850. For 288 intervals (24 h): **\$24.44m**.
   - Annual limit: 1.5 × \$325 × 500 × 365 = \$88.97m, against \$59.31m auction revenue. A full outage reaches the limit after 766 intervals, about 64 hours.
   - Bonus: 150 MW of 2,000 MW bonus on an illustrative \$240m pool: **\$18.0m**.
   - DR Non-Curtailment: 50% × 260.87 = \$130.44/MW-interval.

   **Real event, Winter Storm Elliott, December 23 and 24, 2022 [P]** — [PJM report, 2023-07-17](https://www.pjm.com/-/media/DotCom/library/reports-notices/special-reports/2023/20230717-winter-storm-elliott-event-analysis-and-recommendation-report.pdf):
   - 277 intervals, RTO rate \$250.69/MW-interval, about 750 resources charged, \$1,799,604,549 in total.
   - That was 45% of \$3.97bn RPM credits paid for 2022/23, and 83% of the \$2.17bn received by the resources that fell short.
   - Mean initial shortfall 38,068 MW before excusals. My checks **[L]**: 250.69 × 12 = \$3,008.28/MWh, implying Net CONE \$247.26 ICAP. \$1,799.6m / 277 = \$6.50m per interval. / 250.69 = 25,916 MW mean final shortfall.
   - In that event the limit was 1.5 × **Net CONE**. Now it is 1.5 × the **BRA clearing price**.
6. **Published data.** Event reports like the Elliott report. Rates derive from `Net CONE, $/MW-Day, ICAP Price` in the planning parameters. Unit charges appear in settlement, not public data. FERC order summaries and the IMM cover the rest.
7. **Turkish counterpart.** KÜPST and the 20% rule. KÜPST (baseline section 6) charges deviation from plan at max(750, PTF, SMF) × n above a tolerance, so about 170 TL/MWh in the baseline's example, or under \$4/MWh, every hour. PAI charges only in emergencies, at over \$3,000/MWh. On non-delivery of DGP instructions, Art. 5(5) of the capacity regulation withdraws the whole month's capacity payment if 20% or more of instructed energy is not delivered. YGSMF (Art. 102/A, 105/A) passes the extra cost of non-delivery to those who failed.

#### Calculation 5.2: ISO-NE Pay-for-Performance

1. **What it produces.** Capacity Performance Payments, which add to or subtract from the monthly Capacity Base Payment. A transfer among resources, including those with no CSO.
2. **Formula.**

$$BR_t=\min\left(\frac{Load_t+ReserveReq_t}{\sum_r CSO_r},\;1\right)$$

$$Score_{r,t}=\left(A_{r,t}-BR_t\times CSO_r\right)\times\frac{5}{60}\quad[\text{MWh}]$$

$$CPP_{r,t}=Score_{r,t}\times PPR$$

$$Monthly_r=CSO_r\times P_{clear}+\sum_t CPP_{r,t}$$

   Stop-loss: monthly charges are capped at the "maximum auction clearing price (in \$/kw-m)". Annual loss is capped at "three times its maximum monthly potential net loss". $A$: energy plus designated reserves. $CSO$: Capacity Supply Obligation. $PPR$: Performance Payment Rate, \$3,500/MWh since 2026-09-01. Corrected 2026-12-28: this section used \$9,337/MWh, the rate from 2025-06-01 to 2026-08-31 **[P]** — [Market Rule 1, III.13.7.2.5](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf). ISO-NE's FCM page still lists 9,337 for 2026-27 **[L]**, and the tariff outranks it. A capped ratio can leave charges short of credits, and "The ISO's compliance proposal (March MC) will reduce payments for overperformance when a deficiency of CPPs exists". Expected PfP value in an offer: $PPR\times BR\times H$, with $H$ the expected hours.
3. **Source.** [ISO-NE PfP deck, June 2026](https://www.iso-ne.com/static-assets/documents/100036/a04j_2026_06_09-11_mc_rc_carsa_interactions_pfp_presentation.pdf) **[P]**, [offer memo, 2026-07-15](https://www.iso-ne.com/static-assets/documents/100037/a03b_2026_07_21_mc_rc_car-sa_offer_formulation_memo.pdf) **[P]**, [FCM page, rate](https://www.iso-ne.com/markets-operations/markets/forward-capacity-market) **[P]**. Rule text III.13.7.2 was not reachable, so the score formula is my assembly of these. FERC acted in EL25-106 in January 2026, with a proposed compliance date of 2026-10-01. Whether that compliance filing took effect is unconfirmed.
4. **Across markets.**

| Item | PJM | ISO-NE |
|---|---|---|
| Interval | 5 minutes | 5 minutes |
| Trigger | Listed emergency actions, with reserve shortage for warnings | Capacity Scarcity Conditions |
| Ratio numerator | Actual performance plus imports and DR bonus | Load plus reserve requirement |
| Ratio denominator | Committed generation and storage UCAP | Total CSO |
| Ratio cap | 1.0 | 1.0, ordered January 2026, compliance proposed for 2026-10-01 |
| Rate | Net CONE × days / 30, \$3,130/MWh for 2028/29 | Fixed, \$3,500/MWh since 2026-09-01 (\$9,337 before) |
| Annual limit | 1.5 × BRA price × UCAP × days | 3 × maximum monthly net loss |
| Monthly limit | None in §10A; subsection (f) is reserved | Maximum clearing price |
| Non-capacity resources | Receive bonus | Receive payment |
| Funding | Pure transfer | Transfer, scaled when short |

5. **Worked example, illustrative event, real rate [L].** Load 23,000 + reserves 2,300 over CSO 28,000: BR = 0.9036. One 5-minute interval:

| Resource | CSO | Obligation | Actual | Score, MWh | Payment |
|---|---:|---:|---:|---:|---:|
| Gas A, tripped | 400 | 361.43 | 0 | −30.119 | −\$105,417 |
| CC B | 300 | 271.07 | 300 | 2.411 | \$8,438 |
| Solar C, no CSO | 0 | 0 | 50 | 4.167 | \$14,583 |

   - Gas A over 2 hours: −\$2.53m, against a monthly base payment of 400,000 kW × \$3.58 = \$1.432m. Net month: **−\$1.098m**.
   - Stop-loss, reading "maximum clearing price" as the \$14.525 starting price (my reading): 400,000 × 14.525 = \$5.81m. This event does not reach it; that takes 4.59 hours of outage. Largest net monthly loss: 5.81 − 1.432 = \$4.378m. Annual limit: 3 × 4.378 = \$13.13m.
   - Break-even: a resource at zero output with BR 0.9 loses a full year of FCA 18 base payment in 13.64 hours. At the old rate it was 5.11.
   - Cap effect: load plus reserves 29,680 on CSO 28,000 is a raw BR of 1.06, capped to 1.0. With 1,500 MW of under-performance and 3,180 MW of over-performance, credits exceed charges by 1,680 MW. If the shortfall is scaled pro rata (my assumption), the effective rate on over-performance is 3,500 × 1,500 / 3,180 = **\$1,651/MWh**.
6. **Published data.** ISO Express "historical capacity scarcity condition summaries" in the FCM section **[P]**, rate on the FCM parameters page. A Capacity Scarcity Condition occurred on 2025-06-24, and some resources hit monthly stop-loss limits; none has hit the annual one **[P]** — [PfP deck](https://www.iso-ne.com/static-assets/documents/100036/a04j_2026_06_09-11_mc_rc_carsa_interactions_pfp_presentation.pdf).
7. **Turkish counterpart.** Same as 5.1. The structural similarity worth noting: Turkey's zero-balance mechanism (baseline section 10) also circulates deviation charges, but into TEİAŞ's account rather than directly to over-performers.

**ISO-NE under CAR-SA, proposed.** Keep the ratio cap at 1, replace the annual stop-loss with a seasonal one at "two times its maximum monthly net loss", keep the monthly stop-loss unchanged, and implement with CAR-PD in Q2 2027 **[P]** — [CAR-SA deck](https://www.iso-ne.com/static-assets/documents/100039/a04a_mc-rc-tc_2026_09_08-10_overview_summary_design_updates.pdf). ISO-NE had floated a modified cap of Net ICR in MCap / Net ICR in MRIC, with illustrations of 1.355 and 1.444, then decided to keep 1.0.

Code: PJM example in `d_pjm_rpm.py`, ISO-NE in `e_other_markets.py`, both listed above.

### Inferences
- **Withdrawn 2026-12-28: "most of the capacity price in these markets is a performance bond".** It rested on ISO-NE's old rate. At \$3,500/MWh a New England resource loses a year's FCA 18 revenue in about 14 hours of absence, not 5. Six expected scarcity hours at BR 0.9 are worth \$1.575/kW-month against a \$3.58 clearing price. Scarcity exposure is still part of a competitive offer, and ISO-NE's own memo builds offers that way.
- **A BR above 1 charged units for MW they could never produce.** That was the argument FERC accepted in January 2026. Capping fixes that unfairness but breaks PfP's self-funding, since over-performers then bear the gap.
- **MRI accreditation raises the BR.** Lower CSO in the denominator pushes it to the cap more often, which is why ISO-NE's cap debate moved with CAR-SA. Accreditation and penalty design are one problem.
- **Turkey punishes hourly and lightly, the US rarely and heavily.** KÜPST runs on every deviation. PAI runs only in declared emergencies, at about 850 times the unit charge in the baseline's example (\$3,130 against 170 TL, or \$3.67). A Turkish reform importing PAI would change what plants hedge.
- **Exports matter.** PJM noted during Elliott that flooring net imports at zero holds generators to serving neighbours too. That is relevant to any interconnected market with a performance scheme.

### Gaps
- PJM's §10A(e) tariff text still says Net CONE "for the LDA and Delivery Year". Manual 18 §8.4A and §9.1.10 say RTO Net CONE after 2025/26, and its revision note calls that a fix "to reflect RTO instead of LDA net CONE from previous tariff change". The tariff outranks the manual, yet the manual is the later statement. I compute with RTO values. Settled 2026-12-28: FERC accepted one RTO-wide rate from 2026/27 (190 FERC ¶ 61,088, ER25-682, 2025-02-14). The posted §10A(e) page, read on 2026-12-28, still carries the old LDA wording.
- ISO-NE III.13.7.2 rule text, the exact monthly stop-loss definition, the compliance algorithm for scaling credits, and the outcome of the EL25-106 compliance filing.
- Elliott's final resolved settlements after complaints. The figures here are as of May to June 2023 billing.
- Totals for the 2025-06-24 ISO-NE event.

## How does the Turkish capacity mechanism calculate payments, and what is different?

### Takeaway
Turkey pays a fixed monthly TL budget set by EMRA, half split by source type on fixed cost and half paid by an hourly formula on PTF, to 17 plants, all gas, in June 2026, with cost recovered in the transmission tariff. There is no reliability target, demand curve, auction, accreditation or scarcity settlement, so the budget determines the money while MW and reliability follow, the reverse of every US design above.

### Cited Findings

Baseline section 8 holds the formulas read from Official Gazette images. This section re-checks them against the consolidated text and adds what the baseline listed as open.

**Rules re-read from the consolidated regulation** **[P]** — [Capacity Regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf)
- Art. 1 sets the purpose: sufficient installed capacity, including reserve, for supply security, or keeping reliable capacity for long-term system security. The regulation has no quantitative criterion.
- Art. 5(3): the year's budget enters that year's transmission tariff calculation.
- Art. 7(1): TEİAŞ proposes the year's budget and its split across billing periods by end-December, and the Board approves in January. Art. 7(2) lists six criteria: capacity needed, investment and financing cost, tariff effect, DAM price trend, support needed per period, and financial sustainability of generation.
- Art. 7(3): payments may not exceed the budget, and any under-spend does not carry into the next year.
- Art. 7(4): unused amounts in a period under Art. 8(4) to (6) carry to the next month within the year.
- Art. 8(1), (4): 50% through eq. (1) and (2), 50% through eq. (3) with domestic priority.
- Art. 10(1): payments are computed and announced within 30 days after the period and paid within 45.
- Art. 11: the Board sets SMB, DMB, their update rules and KKO per source. SMB uses KKO, investment cost, exchange rate, interest, leverage, capacity-based transmission charges and fixed operating cost, as representative rather than plant-specific values. DMB uses fuel cost, efficiency and variable transmission charges. SMB updates track exchange rate, inflation and capacity transmission charges; DMB updates track inflation, volume transmission charges and fuel cost, each billing period.
- The amendment of 2025-12-31 (RG 33124), in force 2026-01-01, repealed Art. 6(2)(c) and (e) and rewrote Art. 5(5). The December 2021 version remains the base text.

#### Calculation 6.1: Turkish capacity payment

1. **What it produces.** Monthly TL payments from TEİAŞ to eligible licensed plants, recovered through the transmission tariff.
2. **Formula.** First 50%, by source type $i$ and plant $p$:

$$KAO_{i,f}=\frac{SMB_{i,f}\times KG_{i,f}\times KKO_i}{\sum_{j=1}^{m}SMB_{j,f}\times KG_{j,f}\times KKO_j}$$

$$K\ddot O_{i,p,f}=KAO_{i,f}\times BUTCE_f\times\frac{KG_{i,p,f}}{KG_{i,f}}$$

   Second 50%, by plant, indexed to PTF:

$$K\ddot O_{i,f}=KKO_i\times\left[\sum_{m:\,PTF_m\le DMB}KG_i\times SMB_{f,j}\times1\,\text{h}+\sum_{n:\,DMB<PTF_n<TMB}KG_i\times(TMB_{f,j}-PTF_n)\times1\,\text{h}\right]$$

   Budget tests, for non-domestic plant $d$ and domestic plant $y$, with $B_f$ the second-route budget:

$$KK\ddot O_{d,f}=\left(B_f-\sum_y K\ddot O_{y,f}\right)\times\frac{K\ddot O_{d,f}}{\sum_d K\ddot O_{d,f}}\quad\text{if }B_f<\sum K\ddot O$$

$$KK\ddot O_{y,f}=B_f\times\frac{K\ddot O_{y,f}}{\sum_y K\ddot O_{y,f}}\quad\text{if }B_f<\sum_y K\ddot O_y\text{ (others get 0)}$$

   Effective capacity, with a daily average for part-month eligibility:

$$KG_{p,f}=\frac{1}{n}\sum_{d=1}^{n}KG_{p,f,d},\qquad KG\to\min(KG,EAK),\qquad KG=0\text{ in outage}$$

   $SMB$: fixed cost component, TL/MWh. $DMB$: variable cost component, TL/MWh. $TMB=SMB+DMB$. $KKO$: capacity use rate by source. $KG$: installed capacity under the mechanism, MW. $BUTCE_f$: 50% of the month's budget, TL. $PTF$: day-ahead price per settlement period. Hours with PTF at or above TMB pay nothing.
3. **Source.** Regulation of 2021-12-18 (RG 31693) as amended through RG 33124 of 2025-12-31, Art. 5, 8, 9, in force 2022-01-01; the last amendment took effect 2026-01-01 **[P]** — [Capacity Regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf). Equation images read in the baseline **[P]**.
4. **Across markets.** See the comparison table below.
5. **Worked examples.**

   **(a) Real month, June 2026 [L].** The list holds 17 gas plants and sums to 1,009,999,999.97 TL. Ten plants receive exactly 70,700,000 TL, one receives 0, one 1,705,109.92 and five between 43.8m and 69.4m **[P]** — [TEİAŞ payment list](https://webim.teias.gov.tr/file/218f9d17-2d6b-40ba-b8b5-48b165c3b000?download). And 70,700,000 / 1,010,000,000 = **exactly 7.0000%**.

   **(b) Parameters [P]** — [TEİAŞ parameter file](https://webim.teias.gov.tr/file/fef61557-c33a-4928-a6e1-ed9976e15df0?download): SMB_GAZ 420.396 (base 390), DMB_GAZ 3,283.50 (base 2,750), BOTAŞ price 18,000 (base 15,000) TL/tSm3, ÖTV 146.80 (unchanged), ÜFE 5,552.52 (base 4,910.53), exchange rate 46.2878 (base 43.2549), capacity transmission 198,086.339 TL/MW (unchanged), volume transmission 170.39 TL/MWh (unchanged). TMB = 3,703.896 TL/MWh **[L]**.

   **(c) One day, eq. (3), baseline's illustrative 500 MW at KKO 0.40 on 24 real PTFs [L].** 13 hours at or below DMB: 13 × 500 × 420.396 = 2,732,574. 8 hours between: 997,969. Sum 3,730,543. × 0.40 = **1,492,217 TL**, or 2,984 TL/MW-day, which is \$64.48/MW-day at 46.2878. The most this route can pay, if every hour is at or below DMB: 4,036 TL/MW-day, \$87.19.

   **(d) Eq. (1) and (2), illustrative fleet [L].** Gas: SMB 420.396, 12,000 MW, KKO 0.40. Coal: SMB 500, 3,000 MW, KKO 0.55. KAO gas 70.98%, coal 29.02%. With $BUTCE$ 505m TL, an 800 MW gas plant receives **23,896,716 TL**.

   **(e) Budget tests [L].** Budget 505m. Domestic 300m and others 400m: others scaled by 205 / 400 = 0.5125. If domestic is 600m: domestic scaled by 0.8417 and others get 0.

   **(f) Against PJM, illustrative.** 70.7m TL for an 800 MW plant over 30 days is 2,946 TL/MW-day, **\$63.64/MW-day**. PJM's 2028/29 \$325 × 0.78 is \$253.50 per CC ICAP MW-day, about 4.0 times as much. MW for Turkish plants are not in these files, so the 800 MW is an assumption.
6. **Published data.** Not on EPTR. TEİAŞ posts monthly payment lists plus parameter notes (baseline section 2), columns `Fatura Dönemi`, `Organizasyon`, `Santral`, `Yakıt Tip`, `Ödenecek Tutar(TL)`, no MW column. Yearly plant lists are posted by end-October (Art. 6(1)).
7. **Turkish counterpart.** This is the Turkish calculation. PTF enters directly. SMF enters only through the DGP instructions behind the 20% rule.

**What is different, side by side** (US rows **[P]** or **[S-IMM]** as cited above, Turkey **[P]**; the row labels are my synthesis)

| Item | PJM | MISO | NYISO | ISO-NE | Turkey |
|---|---|---|---|---|---|
| Who fixes the quantity | Probabilistic target | Probabilistic target | NYSRC IRM | ICR | Nobody |
| Who fixes the money | Auction | Auction | Monthly auction | Auction | EMRA budget |
| Reliability criterion | 0.1 d/yr | 0.1 d/yr with seasonal floors | Set by NYSRC | 0.1, split by season under CAR-SA | None stated |
| Demand curve | Yes | Yes, convex | Yes, linear | Yes, convex | None |
| Supply offers | Yes, capped | Yes | Yes | Yes | None |
| Who is eligible | All resources | All | All | All | Licensed plants not excluded by Art. 6; only gas in June 2026 |
| Wind and solar | Yes, by ELCC | Yes | Yes, by CAF | Yes | Excluded |
| Storage | Yes | Yes | Yes | Yes | Not named in Art. 6 |
| Accreditation | ELCC | Availability and ELCC | Derate and CAF | QC, then MRIC | KKO, a fixed rate |
| Forward period | About 23 months now | Prompt | Monthly | Prompt from 2028 | Same month |
| Location | LDAs | Zones | Four localities | Zones | One system |
| Who pays | LSEs by peak share | LSEs by PRMR | LSEs | LSEs | Transmission tariff |
| Performance | PAI | Must offer, replacement charge | Derate | PfP | 20% rule, zero that month |
| Energy link | E&AS offset in Net CONE | E&AS in Net CONE | Same | Same | Hourly PTF in eq. (3) |
| Domestic preference | None | None | None | None | Domestic first |

### Inferences
- **The Turkish design is a budgeted cost-recovery scheme, not a capacity market.** It asks how much can be afforded for plants that would otherwise exit, not how much capacity is needed. Its Art. 7(2)(e) criterion is the financial sustainability of the generation sector.
- **Eq. (3) is the one Turkish feature with no US twin, and it is clever.** It pays most when PTF is below DMB, when a gas plant is out of the money, and fades to zero at TMB. That is a per-hour missing-money top-up, like a one-way payment on a negative spark spread, capped at SMB. US markets net expected energy revenue ex ante in Net CONE, then let the plant keep the upside. Turkey nets ex post, hour by hour.
- **The effect is the reverse of scarcity pricing.** US performance schemes pay most when the system is short. Eq. (3) pays most when PTF is low, which is usually when the system is long, and pays nothing when PTF exceeds TMB. So a Turkish gas plant has no capacity-side incentive to be available at the moments of scarcity, beyond the energy margin itself and EAK.
- **The 7% looks like a per-plant monthly cap.** Ten of 17 plants at exactly 7.0000% of the month's budget is hard to explain by formula. The regulation text I read has no such cap, so it is probably in a Board decision.
- **Non-delivery has a cliff.** One month's payment rests on the 20% test, which for a plant at the 7% ceiling means 70.7m TL. That is a blunt tool next to PJM's interval settlement, and it applies only to DGP instructions, not to system emergencies.
- **Data opportunity for Tideseed.** Neither eptr2 nor EPTR holds this data. A small `capacity` module that scrapes TEİAŞ's monthly list and parameter notes, adds MW from `lic-pp-list`, and computes eq. (3) from `mcp` would be new. So would the reverse: an eptr2-style US tariff table keyed on delivery year for VRR, ELCC and charge rates.

### Gaps
- The 2026 budget decision, the 2026 KKO, parameters for domestic coal, and why one plant received 0 (the baseline's gaps, still open). June 2026 lists only gas.
- **Indexing formula.** The parameter file shows the inputs, which match Art. 11, but not the weights. I tried to recover them from this one month and could not do so sensibly, so I give none. It needs the Board decision.
- Which Board decision sets the apparent 7% cap.
- MW by plant, needed for a true \$/MW-day comparison.
- Whether any storage facility has ever qualified: Art. 6 does not name storage.

