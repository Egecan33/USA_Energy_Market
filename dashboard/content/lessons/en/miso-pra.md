---
id: miso-pra
track: kapasite
title: "MISO seasonal capacity auctions and RBDC"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "MISO BPM-011 Resource Adequacy, r35, yürürlük 2026-10-01"
    url: "https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip"
    section: "§2.3, §2.4, §3.2.1, §4.2.1.6, §5.1, §5.3.1, §5.3.2, §5.3.2.2, §5.4.1, §5.5.1 ila §5.5.8, §5.6, §5.8, Appendix G, Appendix K, Appendix M §1 ila §4, Appendix Y §1"
  - title: "MISO Tariff, Module E-1 Resource Adequacy (dosya tarihi 2026-12-21)"
    url: "https://docs.misoenergy.org/miso12-legalcontent/Module_E-1_-_Resource_Adequacy.pdf"
    section: "§69A.7.1 (2026-03-01), §69A.7.6 (2026-03-01), §69A.7A (2024-06-03), §69A.9.1 (2026-10-18), §69A.10 (2024-06-03)"
  - title: "MISO Tariff, Module A Common Tariff Provisions"
    url: "https://docs.misoenergy.org/miso12-legalcontent/Module_A_-_Common_Tariff_Provisions.pdf"
    section: "§1.Z tanımları: ZRC Near-Shortage Conditions (2026-10-18)"
  - title: "MISO, 2026 Planning Resource Auction Results, 2026-04-28"
    url: "https://cdn.misoenergy.org/2026%20Planning%20Resource%20Auction%20Results754649.pdf"
    section: "Key Highlights"
  - title: "MISO, Planning Year 2026-2027 Loss of Load Expectation Study Report"
    url: "https://cdn.misoenergy.org/PY%202026-2027%20LOLE%20Study%20Report728909.pdf"
    section: "Tablo ES-1, Tablo ES-2, Tablo 1-1"
  - title: "Potomac Economics, 2025 State of the Market Report for the MISO Electricity Markets"
    url: "https://cdn.misoenergy.org/20260701%20Markets%20Committee%20of%20the%20BOD%20Item%2004%20State%20of%20the%20Market%20Report765607.pdf"
    section: "Tablo 14, Tablo 15, PRA sonuçları ve Recommendations bölümü"
  - title: "MISO Resource Adequacy sayfası"
    url: "https://www.misoenergy.org/planning/resource-adequacy2/resource-adequacy/"
    section: "Planlama yılı klasörleri"
  - title: "PJM Open Access Transmission Tariff, Attachment DD (Reliability Pricing Model)"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf"
    section: "§5.10(a)(i) (2026-10-31, ER26-3661)"
  - title: "PJM 2029/2030 Base Residual Auction Report (2026-12-22)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf"
    section: "Table 1 notları: takvim, tavan ve taban"
  - title: "PJM 2026 ELCC/RRS raporu, LOLP Model and ELCC Class Ratings"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf"
    section: "Tablo 25"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§5.10.1, §5.10.2 (2026-06-28, ER26-1431), §5.14.1.2.1 (2026-11-30, ER26-3893)"
  - title: "FERC, 194 FERC ¶ 61,249, ER26-925-000, 2026-03-30 (ISO-NE prompt capacity market)"
    url: "https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf"
    section: "Annual Capacity Auction kabulü"
quiz:
  - q: "Illustrative Net CONE is 72,500 dollars/MW-yr. The MRI sum at the criterion is 0.290 MWh/MW-yr, summer LOLH is 0.235, and summer has 92 days. What is the RBDC summer price at the target point, in dollars/MW-day?"
    choices:
      - "198.63 dollars"
      - "638.59 dollars"
      - "58,750 dollars"
      - "197.01 dollars"
    answer: 1
    why: "The scaling factor is 72,500 / 0.290 = 250,000 dollars/MWh. Summer gets 250,000 × 0.235 = 58,750 dollars/MW-season, which over 92 days is 638.59 dollars/MW-day. 198.63 spreads Net CONE evenly over 365 days, so it ignores how risk is spread across the seasons. Putting that spread into the price is exactly what the RBDC is for. 58,750 is the right amount, but it is per season, not per day."
  - q: "Illustrative CONE is 146,000 dollars/MW-yr, and summer has 92 days. Using BPM-011's two definitions of 'seasonal CONE', what are the summer price cap and the Capacity Deficiency Charge for 1 MW?"
    choices:
      - "Cap 400.00 dollars/MW-day, CDC 4,360.96 dollars/MW"
      - "Cap 1,586.96 dollars/MW-day, CDC 4,360.96 dollars/MW"
      - "Cap 400.00 dollars/MW-day, CDC 101,126 dollars/MW"
      - "Cap 1,586.96 dollars/MW-day, CDC 101,126 dollars/MW"
    answer: 3
    why: "The cap comes from Appendix M: 146,000 / 92 = 1,586.96 dollars/MW-day. A full season paid at that price adds up to 1 × CONE. The CDC comes from §5.8: 146,000 / 365 × 92 = 36,800 dollars/MW-season, times 2.748 gives 101,126 dollars/MW. The first definition divides annual CONE by the days in the season. The second takes annual CONE's daily share and multiplies it by the days in the season."
  - q: "For South, systemBalanceSP is 120 dollars, SRICSP is 80 dollars, and the illustrative seasonal CONE cap is 150 dollars/MW-day. No other constraint binds. In a separate zone, systemBalanceSP is 120 dollars and CELSP is −30 dollars. What are the two ACPs?"
    choices:
      - "South 200 dollars, other zone 150 dollars"
      - "South 150 dollars, other zone 90 dollars"
      - "South 150 dollars, other zone 120 dollars"
      - "South 200 dollars, other zone 90 dollars"
    answer: 1
    why: "Equation 4.11.a adds up the shadow prices, then caps the sum at seasonal CONE. South: min(150, 120 + 80) = 150 dollars. The other zone: 120 − 30 = 90 dollars. CELSP is zero or negative by definition. In a zone whose exports are limited, surplus supply is worth less, so the price falls below the system price."
  - q: "A thermal unit has a Tier 1 average of 80 MW, a Tier 2 average of 60 MW and a UCAP/ISAC ratio of 1.00. What is its SAC?"
    choices:
      - "64.0 MW"
      - "70.0 MW"
      - "76.0 MW"
      - "80.0 MW"
    answer: 0
    why: "ISAC = 80 × 0.20 + 60 × 0.80 = 64.0 MW. 70.0 is the simple average. 76.0 swaps the weights. The tight hours carry 80% of the weight, so a unit that is available most of the year but missing in the critical hours loses a lot of MW."
  - q: "In an illustrative case, an LRZ fell short of its LCR in fall and spring (91 + 92 days). Illustrative CONE is 100,000 dollars/MW-yr. System and subregion shadow prices are zero. What is the ex-post ACP in dollars/MW-day, and what does 1 MW earn over the two seasons?"
    choices:
      - "1,098.90 and 1,086.96 dollars; total 200,000 dollars"
      - "273.97 dollars; total 50,137 dollars"
      - "546.45 dollars; total 100,000 dollars"
      - "546.45 dollars; total 200,000 dollars"
    answer: 2
    why: "Equation 4.12: 100,000 / 183 = 546.45 dollars. Equation 4.13 takes the smaller value, so the price falls below the seasonal CONE caps. 546.45 × 183 = 100,000 dollars. The rule keeps a unit from collecting full CONE twice when a local shortfall spans two seasons."
---

The Planning Resource Auction (PRA) is MISO's annual capacity auction. MISO is the regional transmission organization (RTO) that covers much of the central and southern US. Load Serving Entities (LSEs, the companies that sell electricity to consumers) carry the reserve obligation. They meet it through contracts, their own resources, or this auction. The auction prices four seasons separately. Since 2025/26 its demand side has been a Reliability-Based Demand Curve (RBDC). The height of that curve is set by how many MWh of shortfall one MW of capacity prevents. The effect is large: the 2026/27 summer price came out at \$424.30/MW-day. According to the Independent Market Monitor (IMM), Potomac Economics, the old vertical curve would have cleared the same supply at \$1/MW-day.

## How it works

**Calendar.** The planning year starts on June 1. The seasons are Summer (June to August), Fall (September to November), Winter (December to February) and Spring (March to May). All four seasons are auctioned at once. For 2026/27 the offer window opened on 2026-03-26 and closed on 03-31, and results came out on 04-28. The first season began a month later. MISO is therefore a prompt market: it does not give investors a price several years ahead.

**Obligation.** The Loss of Load Expectation (LOLE) study finds a Planning Reserve Margin (PRM) for each season. The 2026/27 values are 7.9% for summer, 11.6% for fall, 18.9% for winter and 23.4% for spring. These are in Unforced Capacity (UCAP), meaning MW net of an outage allowance. The load forecast times the PRM gives the Initial Planning Reserve Margin Requirement (Initial PRMR). In the auction, the quantity the curve clears is allocated to LSEs and becomes the Final PRMR.

**Supply.** A resource owner first receives Seasonal Accredited Capacity (SAC): the MW the resource is counted on for in that season. SAC converts to Zonal Resource Credits (ZRCs). A ZRC is the product sold in the auction, and it is tied to the Local Resource Zone (LRZ) where it sits. MISO has 10 LRZs: 1-7 in North/Central and 8-10 in South. Resources outside MISO count in an External Resource Zone (ERZ).

**The LSE's five options.** BPM-011 §5.1 lists them:

1. Self-schedule ZRCs, offering them into the auction as a price taker.
2. Submit a Fixed Resource Adequacy Plan (FRAP), setting specific ZRCs aside for its own load.
3. Buy from the auction.
4. Pay the Capacity Deficiency Charge (CDC) and take those MW out of the auction.
5. Choose RBDC Opt Out: leave the curve and accept a fixed, higher obligation.

According to MISO, most LSEs secure their capacity before the auction. Only a small share is left exposed to the price. Customers of the LSEs that buy are the ones who feel the price most directly.

**The curve.** Each season has one system curve and two subregion curves, 12 curves a year. The curve rests on a probability model. Perfect MW are added to or removed from the system in steps of 50 to 250 MW, and the expected loss-of-load hours are read at each step. Where loss-of-load hours are high, the curve is high. As supply grows, shortfalls shrink and the price falls along a convex path.

**Clearing.** Offers have at most five price-quantity pairs, in \$/MW-day and to 0.1 MW. A linear program maximizes total surplus. The constraints are the LRZ and subregion limits. The price is the sum of the shadow prices of those constraints. Each LRZ and season gets one Auction Clearing Price (ACP). A seller receives the ACP where its ZRC sits, and an LSE pays the ACP where its load sits.

**Market power controls.** The default Reference Level is \$0/MW-day. The conduct threshold is 10% of the LRZ's daily CONE. Cost of New Entry (CONE) is the annual cost of a new unit. An offer above the threshold triggers the Impact Test. The owner can request a facility-specific level with documented Going Forward Costs. For physical withholding, the limit is 50 MW per LRZ for a participant and its affiliates.

## Calculation

### The demand curve: from MRI to price

::: formul
$$MRI_s(q)=\text{Avoided }EUE\text{ per MW}=LOLH_s(q)\times 1\text{ MW}$$

$$SF=\frac{NetCONE^{annual}}{MRI@0.1\,LOLE}$$

$$P_s(q)=\frac{SF\times MRI_s(q)}{days_s}$$

$$SF_r=\frac{NetCONE^{annual}_r}{MRI_r@0.1\,LOLE}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $q$ | Capacity placed on the system in the season | UCAP MW | BPM-011 Appendix G |
| $s$ | Season | | §3.2.1 |
| $LOLH_s(q)$ | Loss of Load Hours: the shortfall hours the simulation gives at supply $q$ | hours/season | Appendix G |
| $EUE$ | Expected Unserved Energy | MWh/season | Appendix G |
| $MRI_s(q)$ | Marginal Reliability Impact: the EUE that 1 MW of perfect capacity avoids | MWh/UCAP MW | Appendix G |
| $NetCONE^{annual}$ | Net annual cost of new entry, an administrative estimate | \$/UCAP MW-yr | Appendix G |
| $MRI@0.1\,LOLE$ | Annual MRI with the system at the 0.1 days/year LOLE target, in the copper-plate model. This lesson takes it as the sum of the seasonal LOLHs | MWh/UCAP MW-yr | Appendix G |
| $SF$ | System Scaling Factor: the money value of 1 MWh of avoided shortfall | \$/MWh | Appendix G |
| $days_s$ | Days in the season | days | §3.2.1 |
| $P_s(q)$ | RBDC price at point $q$ | \$/UCAP MW-day | Appendix G, M |
| $SF_r$, $MRI_r$ | Subregion factor, and MRI from local events only | \$/MWh, MWh/MW-yr | Appendix G |

Three points matter.

- **One factor, four curves.** $SF$ is computed once a year and applied the same way to all four seasons. Only LOLH makes seasonal prices differ.
- **The target point.** The curve passes through the quantity that corresponds to 0.1 LOLE and through Net CONE. So if supply sits exactly at the target, the four seasons together pay exactly Net CONE.
- **The division by days.** The manual says MRI is multiplied by $SF$ and gives the price in \$/MW-day. The division by $days_s$ comes from that unit conversion.

The price cap language is also in Appendix G: "Price cap at 1 × Cost of New Entry (CONE, or Gross CONE) in each season, and 4 × CONE in total across the four seasons." The cap is Gross CONE, not Net CONE.

**The subregion curve.** The system model is a copper plate, with no internal transmission limits. The subregion model adds transfer limits and removes the share of system events. So the subregion curve measures only the shortfall specific to the region. The text calls it "additive". If the region has surplus supply, this MRI is zero.

### Clearing: a two-step LP

MISO publishes its clearing formulation in its manual (Appendix M). Each subregion carries two candidate requirements: its load share of the system curve, and its own subregion curve. Whichever asks for more MW is chosen.

::: formul
$$\min f = \sum_{i}OFFERPRICE_i\times clearedMW_i-(SB+RB)+\sum_{k}SEASONALCONE_k\times S_k$$

$$u_r=\mathbf{1}\left\{\sum_{k\in Z_r}LRZReq^{SYS}_k\le\sum_{k\in Z_r}LRZReq^{SR}_k\right\}$$

$$-SRIC_r\le\text{subregion supply}-\text{subregion demand}\le SREC_r$$

$$\sum_{i\in G_k}clearedMW_i+S_k\ge LCR_k,\qquad INITIALPRMR_k-\sum_{i\in G_k}clearedMW_i-S_k\le CIL_k$$

$$\sum_{i\in G_k}clearedMW_i-LRZReq_k\le CEL_k$$

$$ACP^{EA}_k=\min\{SEASONALCONE_k,\;systemBalanceSP+SRICSP_r+SRECSP_r+LCRSP_k+CILSP_k+CELSP_k\}$$

$$SEASONALCONE_k=\frac{CONE_k}{days_s}$$

$$LCRPRICEADDER_k=\frac{CONE_k}{N^S_k}$$

$$ACP^{EP}_k=\min\{ACP^{EA}_k,\;systemBalanceSP+SRICSP_r+SRECSP_r+LCRPRICEADDER_k\}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $SB$, $RB$ | Area under the system-share curve and the subregion curve, depending on which curve is chosen | \$/day | App. M 4.2.c, 4.2.d |
| $S_k$ | The LRZ's shortfall against its local requirement, penalized in the objective at seasonal CONE | MW | App. M 4.2.e, 4.7 |
| $u_r$ | Step 1's choice: 0 for the system share, 1 for the subregion curve | binary | App. M 4.1 |
| $LCR_k$ | Local Clearing Requirement: the minimum ZRCs that must clear inside the zone | MW | App. M 4.7 |
| $CIL_k$, $CEL_k$ | Capacity Import and Export Limits | MW | App. M 4.8, 4.10 |
| $SRIC_r$, $SREC_r$ | Subregion import and export limits | MW | App. M 4.6 |
| $systemBalanceSP$ | Shadow price of the system balance, zero or positive | \$/MW-day | App. M 4.3.1 |
| $SRICSP_r$, $LCRSP_k$, $CILSP_k$ | Shadow prices of the import and local constraints, zero or positive | \$/MW-day | App. M 4.3.1 |
| $SRECSP_r$, $CELSP_k$ | Shadow prices of the export constraints, zero or negative | \$/MW-day | App. M 4.3.1 |
| $CONE_k$ | The LRZ's annual CONE | \$/MW-yr | App. M 2.2 |
| $N^S_k$ | Days of the year in shortage or near shortage, across more than one season | days | App. M 4.3.2 |
| $ACP^{EA}_k$, $ACP^{EP}_k$ | Ex-ante and ex-post zonal price | \$/MW-day | App. M 4.11.a, 4.13 |

Step 1 solves the two scenarios separately and picks $u_r$. Step 2 clears with the chosen curves. Then comes a check: at the resulting price, whichever curve gives more MW must match the choice. If it does not, $u_r$ is flipped and Step 2 is solved again.

The ERZ price is built the same way, but the subregion shadow prices are weighted by shift factors (4.11.b). One caveat: the manual calls itself informational, and where it conflicts with the Tariff, the Tariff governs.

If an LRZ falls into shortage or near shortage in more than one season, 4.12 and 4.13 apply. Near shortage means that the offers cover the LCR but the price is above the daily CONE (CONE/365; Tariff Module A). The aim is to keep a local shortfall from charging full CONE several times in one year. If the lower price leaves a cleared offer short of its costs, the seller can receive a ZRC Offer Revenue Sufficiency Credit, paid by the LSEs in that LRZ (Tariff §69A.7.6). There is a concrete past case of this risk: Zone 5 was short in spring and fall in the 2024/25 PRA, and its annual price rose to 102% of CONE. The IMM finds this inefficiently high and says loss-of-load risk stayed very low in the seasons that had a 1-in-100 criterion. There is no curve at the LRZ level. The IMM recommends one (2025 State of the Market Report, p.122). By the IMM's status note, MISO agrees with the concern and planned to evaluate sloped zonal curves after the RBDC's first year.

### Accreditation: the MW itself

Thermal resources use the Schedule 53 method (Appendix Y). Since 2025/26 the weights have been 20/80.

::: formul
$$ISAC=ISAC_{T1}\times0.20+ISAC_{T2}\times0.80$$

$$SAC=ISAC\times Ratio_{UCAP/ISAC}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $ISAC_{T1}$ | Tier 1: average EmerMax offered in real time outside RA hours, over three years | MW | App. Y §1.2.5 |
| $ISAC_{T2}$ | Tier 2: average over RA Hours. Missing hours are filled with Annual Average Offered Capacity | MW | App. Y §1.2.5 |
| RA Hours | MaxGen declaration hours plus the tightest hours, a target of 65 hours per season, with a 25% margin ceiling | hours | App. Y §1 |
| $Ratio_{UCAP/ISAC}$ | Conversion ratio by season, system-wide | ratio | App. Y §1.2.7 |
| $SAC$ | Accredited capacity for the season. It converts to ZRCs | MW | App. Y §1.2.7 |

Availability is capped at GVTC. Generator Verification Test Capacity (GVTC) is the tested capacity. A unit on outage is recorded as zero. In Tier 2, a unit that is offline, not on outage, and has a lead time (start-up time plus start-up notification time) longer than 24 hours is also recorded as zero (App. Y §1.2.3). Exempt outages are left out of the calculation.

Other resources take other routes. Wind is accredited through an ELCC study. Existing solar is measured by its average output over the three most recent planning years in hours ending 15, 16 and 17 EST in the non-winter seasons (§4.2.1.6). The IMM puts the resulting average at 68%. A solar resource with under 30 consecutive days of metered data in a season gets class accreditation: 50% in summer, fall and spring, and 5% in winter.

This rule is changing. According to the IMM, FERC approved the Direct Loss of Load (DLOL) method in 2024, and it is expected to start in 2028/29. BPM-011 r35 does not yet describe it. It is marginal accreditation. According to the IMM, existing solar's rating would roughly halve. In the IMM's simulation, using 4-7 pm instead of 2-5 pm would have cut accreditation by 2.6 GW and raised the summer price by 50%. The IMM recommends this change for the 2027/28 PRA.

### What load pays

::: formul
$$Bedel_{LSE,s}=ACP_{load}\times FinalPRMR_{LSE}\times days_s-ACP_{ZRC}\times ZRC\times days_s$$

$$ZDC=(ACP_{load}-ACP_{ZRC})\times ZRC_{FRAP/OptOut}\times days_s$$
:::

The first line, $Bedel_{LSE,s}$, is the LSE's net position for the season: a charge for its load and a credit for its cleared ZRCs. $ACP_{load}$ is the price in the load's zone, and $ACP_{ZRC}$ is the price in the ZRC's zone. Settlement is daily, and the items appear on the daily statement (§2.4, §5.5.8). An LSE using FRAP or Opt Out whose ZRCs sit in a different zone from its load pays the difference as a Zonal Deliverability Charge (ZDC) (§5.3.1, §5.3.2.2). It can get a ZDC Hedge for this.

When prices separate, MISO collects more from load than it pays sellers. The surplus first goes to Historical Unit Consideration and ZDC Hedge credits. The rest returns to load as the Zonal Deliverability Benefit (§5.4.1). So the net payment is a little below ACP times MW.

### Capacity Deficiency Charge and RBDC Opt Out

::: formul
$$CDC=MW_{def}\times2.748\times\frac{CONE^{annual}}{365}\times days_s$$

$$FinalPRMR_{LSE}=\sum_{LBA}(CPDf-FRP+FRS)\times(1+TL\%)\times(1+PRM_{RTO}+Adder_{OptOut})$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $MW_{def}$ | `Capacity Deficient Amount (MW)`, entered manually in MECT | MW | §5.8 |
| 2.748 | Fixed multiplier | | §5.8 |
| $CPDf$ | Coincident Peak Demand forecast | MW | §5.3.2 |
| $FRP$, $FRS$ | Full Responsibility Purchase and Sale | MW | §5.3.2 |
| $TL\%$ | Transmission loss rate | % | §5.3.2 |
| $PRM_{RTO}$ | The LOLE study's UCAP PRM | % | §5.3.2 |
| $Adder_{OptOut}$ | The RBDC Opt Out Adder that MISO posts | % | §5.3.2, §5.3.2.1 |

The CDC is an exit the LSE chooses before the auction opens. Its revenue is shared pro rata among the LSEs that did not pay the CDC. If the zone missed its own LCR, the revenue goes only to the LSEs in that zone. MISO applies the CDC on the first business day after results.

An LSE that chooses Opt Out leaves the curve. In return, its obligation is fixed at the PRM plus the adder. The adder is set in the first year, and the election covers that year and the next two PRAs. The state retail regulator (RERRA) can block it. It has 20 business days to answer, and under Tariff §69A.9.1(e) no answer counts as acceptance. On a refusal the Tariff rejects the election for the load under that regulator, while BPM-011 §5.3.2.2 says one refusal denies the whole request. The Tariff governs. An LSE whose state sets its own PRM cannot choose Opt Out. The LSE shows ZRCs for each season. Once it takes this route it cannot use any other participation option, but it can offer its surplus ZRCs into the auction. If its ZRCs fall short, it pays the RBDC Opt Out Deficiency Charge on the gap, with the same 2.748 multiplier.

The MW the auction clears are allocated in this order (§5.6): Opt Out LSEs first, then LSEs whose state set its own PRM, and last everyone else by forecast share. So the third group carries the MW the curve clears above the requirement.

### In other US markets

| Topic | MISO | PJM | NYISO | ISO-NE |
|---|---|---|---|---|
| Lead time | Prompt, about one month | Forward, compressed: about 23 months for 2028/29 and 30 for 2029/30 | Monthly spot | New Annual Capacity Auction is prompt, first in May 2028 |
| Product | Four seasons | Annual | Monthly. One annual requirement; separate summer and winter requirements from 2027/28 | Seasonal phase not yet filed |
| Curve shape | MRI × factor | Administrative, piecewise linear | Straight line with a zero crossing | MRI curves, closest to MISO |
| Cap | 1 × CONE per season | Collar for 2028/29 and 2029/30 | 1.5 × peaker cost | Source not read |
| Way out | CDC, FRAP, Opt Out | Fixed Resource Requirement | Source not read | Source not read |

In this lesson's notes, MISO is the only US operator that publishes its clearing LP equation by equation in its manual. PJM asks the same question: in its 2029/30 study, the annual MRI of 1 MW is 0.4529 MWh/MW-yr, against MISO's 2026/27 sum of 0.290. Do not compare the prices directly. MISO's 2026/27 annual average is \$126.19/MW-day, computed on its own MW, and the accreditation rules differ.

## Example

Each step says up front whether its numbers are real or illustrative. All of it was run in Python, and the LP was solved with HiGHS.

::: ornek
**1. How risk is spread across the seasons. Real data, 2026/27 LOLE study.**

| Season | Days | LOLE, days | LOLH, hours | EUE, MWh | Hours/day | MRI share |
|---|---:|---:|---:|---:|---:|---:|
| Summer | 92 | 0.076 | 0.235 | 983.783 | 3.09 | 81.0% |
| Fall | 91 | 0.010 | 0.014 | 22.066 | 1.40 | 4.8% |
| Winter | 90 | 0.014 | 0.030 | 53.921 | 2.14 | 10.3% |
| Spring | 92 | 0.010 | 0.011 | 17.793 | 1.10 | 3.8% |

- Total LOLH: 0.235 + 0.014 + 0.030 + 0.011 = 0.290 MWh/MW-yr.
- Average depth of the summer loss: 983.783 / 0.235 = 4,186 MW.
- A year earlier, summer LOLE was 0.100 and winter 0.010. Risk is moving to winter.

**2. Scaling factor and the target point. Real LOLH, illustrative Net CONE of \$90,000/MW-yr.** MISO's actual Net CONE is not in the documents used.

- $SF$ = 90,000 / 0.290 = \$310,345/MWh.

| Season | $SF\times LOLH$, \$/MW-season | Days | $P_s$, \$/MW-day |
|---|---:|---:|---:|
| Summer | 72,931 | 92 | 792.73 |
| Fall | 4,345 | 91 | 47.75 |
| Winter | 9,310 | 90 | 103.45 |
| Spring | 3,414 | 92 | 37.11 |
| Total | 90,000 | 365 | average 246.58 |

The four seasons pay exactly Net CONE. Even so, 81% of 1 MW's annual revenue comes from summer.

**3. The price above the target. Shape only.** The actual curve file could not be read. This step uses an exponential curve starting at \$792.73 with an illustrative e-folding of 2,500 MW.

| MW above target | Price, \$/MW-day |
|---:|---:|
| 0 | 792.73 |
| 1,000 | 531.38 |
| 2,000 | 356.20 |
| 4,414.7 | 135.59 |

The shape does not predict the actual result. In reality, summer cleared at \$424.30 at +3.2%. What to see here is that the price falls gradually without dropping to zero. On a vertical curve, the price at the same point is \$1.

**4. The actual result and the annual average. Real data, Table 15.**

| Season | Days | Procured, MW | Price, \$/MW-day | Excess, system |
|---|---:|---:|---:|---:|
| Summer | 92 | 142,374 | 424.30; Zone 9 412.10; Zones 8, 10 384.10 | 1.032 |
| Fall | 91 | 133,629 | 33.92 | 1.051 |
| Winter | 90 | 131,979 | 35.97 | 1.035 |
| Spring | 92 | 135,267 | 7.61 | 1.038 |

- Rest of market: 424.30 × 92 + 33.92 × 91 + 35.97 × 90 + 7.61 × 92 = \$46,059.74/MW-yr.
- 46,059.74 / 365 = \$126.19/MW-day. Zone 9 is \$123.12, and Zones 8 and 10 are \$116.06.
- Summer is 84.7% of 1 MW's annual revenue.
- Procured MW times price times days: summer \$5.558 billion, fall \$0.412 billion, winter \$0.427 billion, spring \$0.095 billion, total \$6.492 billion. This is a rough scale. It applies the rest-of-market price to everything, and since most MW are self-supplied, no cash changes hands for them.
- Summer produced three separate prices. Under 4.11.a, a price difference shows that at least one transfer constraint bound. Which one is not in the sources used.

**5. The clearing LP. Illustrative data, HiGHS.** Two subregions, seasonal prices in \$/MW-day, an import limit into South of 60 MW.

| Side | Blocks, MW @ \$ |
|---|---|
| North offers | 900 @ 10, 200 @ 120, 200 @ 300 |
| South offers | 300 @ 40, 150 @ 200, 100 @ 500 |
| North demand | 950 @ 1000, 50 @ 300, 50 @ 100 |
| South demand | 450 @ 1000, 50 @ 400, 50 @ 150 |

- Cleared supply: North 900 + 160 = 1,060 MW. South 300 + 140 = 440 MW.
- Cleared demand: North 1,000 MW, South 500 MW. South imports 60 MW, and the limit binds.
- $systemBalanceSP$ = \$120, $SRICSP_{South}$ = \$80.
- ACP is 120 in North and 120 + 80 = \$200 in South. The illustrative cap of \$1,304.35 does not bind.
- Load pays: 1,000 × 120 + 500 × 200 = \$220,000/day.
- Sellers receive: 1,060 × 120 + 440 × 200 = \$215,200/day.
- Difference: \$4,800/day. That is exactly 60 MW × \$80. Over 92 days it comes to \$441,600, distributed under the §5.4.1 rule.
- If the limit were 200 MW: North's \$120 block clears in full at 200 MW, South imports 100 MW, and the marginal block is South's \$200 offer. A single price of \$200 results. When the limit loosened, South did not get cheaper; North got more expensive.

**6. The cap and a multi-season shortfall. Illustrative CONE of \$120,000/MW-yr.**

- Summer cap: 120,000 / 92 = \$1,304.35. Fall \$1,318.68, Winter \$1,333.33, Spring \$1,304.35.
- If every season ends at the cap, 1 MW earns \$120,000 per season and \$480,000 per year. That is 4 × CONE.
- An LRZ was short of its LCR in summer and fall: $N^S_k$ = 92 + 91 = 183 days.
- The adder is 120,000 / 183 = \$655.74. If system and subregion shadow prices are zero, $ACP^{EP}$ is \$655.74 in both seasons.
- The two seasons together pay 655.74 × 183 = \$120,000. The ex-ante caps would have charged \$240,000.
- If system and subregion shadow prices summed to \$50, the price would be \$705.74 and the total \$129,150.

**7. Accreditation and revenue. Illustrative MW.** Tier 1 is 68 MW, Tier 2 is 72 MW, and the ratio is 0.99. 0.99 is the ratio the IMM gives for summer 2025/26, used here as an example.

- ISAC = 68 × 0.20 + 72 × 0.80 = 71.2 MW.
- SAC = 71.2 × 0.99 = 70.49 MW.
- Summer revenue: 70.488 × \$424.30 × 92 = \$2,751,541, or \$2.752 million.
- If Tier 2 drops by 10 MW, ISAC becomes 63.2 MW. If Tier 1 drops by 10 MW, it becomes 69.2 MW. The same loss costs four times as much in the tight hours.

**8. The LSE's bill. Real ACP, illustrative MW.** In summer, Final PRMR is 1,000 MW and self-scheduled ZRCs are 950 MW, all in the same zone.

- Charge: 1,000 × 424.30 × 92 = \$39,035,600.
- Credit: 950 × 424.30 × 92 = \$37,083,820.
- Net: \$1,951,780. The price applies to the 50 MW gap.
- ZDC: if 100 MW of FRAP ZRCs sit in Zone 9 and the load is in rest of market, (424.30 − 412.10) × 100 × 92 = \$112,240.

**9. CDC. Illustrative CONE of \$120,000/MW-yr.**

- Seasonal CONE: 120,000 / 365 × 92 = \$30,247/MW-season.
- 2.748 × 30,247 = \$83,118/MW. For 50 MW, \$4,155,879, or \$4.156 million.
- Buying the same 50 MW at \$424.30: \$1,951,780. The CDC costs more than twice as much.
- Break-even ACP: 2.748 × 120,000 / 365 = \$903.45/MW-day. It is the same in all four seasons, because the day count cancels.
- That is 69.3% of the summer cap. So in a season near the cap, the CDC is cheaper than buying. Because the decision comes before the offer window, the LSE chooses without knowing the ACP.

**10. RBDC Opt Out. An illustrative case, then BPM-011's published example.**

- CPD 1,000, FRP 50, FRS 0, losses 2.5%, PRM 7.9%, illustrative adder 2%.
- Base: (1,000 − 50 + 0) × 1.025 = 973.75 MW.
- With the adder: 973.75 × 1.099 = 1,070.2 MW. Without it, 1,050.7 MW. The difference is 19.5 MW.
- Comparison: summer 2026/27 cleared +3.2%. The effective PRM is about 1.079 × 1.032 − 1 = 11.35%. With the same load, a participating LSE would have carried about 1,084.3 MW. In this year, the illustrative 2% adder would have required fewer MW. The actual adder could not be read.

BPM-011 §5.6 Example 1, a 100 MW system: LSE A is Opt Out with 15 MW. LSE B has 50 MW and LSE C 35 MW. PRM is 9%, the adder 4%, and the RBDC cleared 112 MW.

- A: 15 × (1 + 0.09 + 0.04) = 16.95 MW.
- Remaining: 112 − 16.95 = 95.05 MW, allocated over 85 MW of load.
- B: 50 × 95.05 / 85 = 55.91 MW. C: 35 × 95.05 / 85 = 39.14 MW.
- Effective PRM: 11.82%. A's is 13%. In this example, the adder costs more than the curve's surplus.
:::

::: dikkat
**"Seasonal CONE" means two different things.** In §5.8 it is annual CONE / 365 × days in the season, the CDC base in \$/MW-season. In Appendix M it is annual CONE / days in the season, the price cap in \$/MW-day. With CONE at \$120,000, one gives \$30,247 and the other \$1,304.35. The phrase "1 × CONE in each season" fits only the second.

**Taking \$126.19 as a flat annual price.** It is a day-weighted average. Summer brings 84.7% of annual revenue. For a participant short only in summer, or selling only in winter, the average means nothing. Spring is \$7.61.

**Taking the LOLE study's PRMR as the actual requirement.** The 135,391 MW in Table 1-1 is a preliminary value. The study says the effective PRMR will be set from updated load forecasts. Table 15 shows 142,374 MW and 1.032, which means a requirement of 137,959 MW and an excess of 4,415 MW. Writing 142,374 / 135,391 = 1.052 is wrong. MISO's "3.5 points above the PRM" and the IMM's 3.2% say the same thing: 3.2 × 1.079 = 3.45.

**Adding up seasonal LOLEs and expecting 0.1.** The 2026/27 sum is 0.110. The target is reported as 0.10 for summer and a floor of 0.01 for the other seasons. After the annual calibration, the study pulls fall and spring to the criterion separately.

**Treating 2025/26 prices as final.** After posting the results, MISO found an error in its LOLE model, and it resettled the auction in August 2025. The IMM objects: it says the resettlement rests on a weaker auction targeting roughly "one day in 5 years".
:::

## Where to find it in the data

::: veri
Public documents are on MISO's Resource Adequacy page (`misoenergy.org/planning/resource-adequacy2/resource-adequacy/`), in the planning year folders.

| What | File | Field |
|---|---|---|
| Results summary | `2026 Planning Resource Auction Results.pdf` and MISO's results pages | Per §5.5.8, for the system and each LRZ, by season: `Final PRMR`, `Total Offer + FRAP + RBDC Opt Out`, `Offer Cleared + FRAP + RBDC Opt Out`, `LCR`, `CIL`, `CEL`, `Import/Export`, `ACP`, deficient amount (§5.5.8) |
| PRM, LOLH, EUE | `PY 2026-2027 LOLE Study Report` | Tables ES-1, ES-2, 1-1 |
| RBDC literal curves | Planning Resource Auction document folder | The curve file, posted before the auction. Its contents could not be read |
| Adder and ratio | RA page | `RBDC Opt-Out Adder %`, `Initial UCAP/ISAC ratio`, `Initial SAC Values` |
| Offers | RA page | ZRC price-quantity pairs, anonymized, one month after the auction |
| Procurement and excess | IMM State of the Market | Tables 14, 15: `Capacity Procured`, `Offered Not Cleared`, `LOLE Target`, `Excess Cleared` |

**2027/28 schedule (Appendix K).** 2026-12-15: adder and initial UCAP/ISAC ratio. On 2026-12-28 the public Resource Adequacy page linked neither, so their values are not here. 2027-01-15: initial Opt Out plan. 2027-02-17: last day for a RERRA to deny an Opt Out plan. 2027-03-10: the LSE confirms its Opt Out plan. 2027-03-19: last pre-PRA data. 2027-03-26, 08:00 EPT: window opens. 2027-03-31, 18:00 EPT: window closes. 2027-04-28: results. 2027-04-29: CDC applied. 2027-05-28: offer details.

What is not public: LSE-level Final PRMR, Initial PRMR and unit SAC sit in the Module E Capacity Tool (MECT), which requires a login. PRA items appear on the participant's statement. No public source was found for CDC volumes. No PRA report appeared in MISO's market report catalog, and there is no known Python client.
:::
