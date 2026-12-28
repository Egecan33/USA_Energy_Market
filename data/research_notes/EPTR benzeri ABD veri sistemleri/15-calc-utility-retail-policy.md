# US utility rates, transmission charges, retail bills and policy incentives: how each number is calculated

State of knowledge as of 2026-11-01. Written so someone who knows PTF, SMF, YEKDEM and eptr2 can reproduce each number by hand. Each calculation follows one order: what it produces, the formula, the source, how markets differ, a worked example, where it is published, and the closest Turkish calculation from [00-baseline-eptr2.md](00-baseline-eptr2.md).

Evidence tags, same as the baseline. **[P]** confirmed by a primary source I read (statute, regulation, tariff, manual, filing, court opinion, operator page). **[L]** confirmed by my own run or live test on 2026-11-01. **[S]** secondary, or a page I did not open myself. **[S, repo note]** means a fact carried from an earlier note in `data/research_notes/` whose underlying source I did not re-open. "Illustrative" means the inputs are mine and only the rule is sourced. Lines under "Inferences" are my reasoning.

Method limits, stated once:
- The session's shared web search budget ran out after two queries, so this note rests on direct fetches of known URLs and on URL leads in earlier repo notes. I did not route around the limit.
- These returned errors and I did not work around them: `ercot.com` (403), `puc.texas.gov` (403), `pge.com` (403), `ferc.gov` (403), `sdge.com` (403), `eversource.com` (403), `nj.pseg.com` (403), `emp.lbl.gov/projects` (403), `cpuc.ca.gov` (name did not resolve), `docs.misoenergy.org` guessed paths (404). Anything that depended on them is listed under Gaps.
- Every worked example ran in Python. Reproduce with `uv run --no-project --with scipy python <script>` from a scratch directory. Code and raw output sit at the end of each question's findings. Tariff text extracted from PDFs was checked against page images where equations did not extract.

## How is a utility revenue requirement built, and how does it become a rate per kWh?

### Takeaway
A regulated US utility's revenue requirement is expenses plus depreciation plus non-income taxes plus a return on rate base plus the income tax on the equity part of that return. A FERC formula rate runs the same sum as a fixed annual template with a true-up. I reproduced a real 2027 filing line by line: income tax matched to the dollar, and the return matched within 0.003%, which the rounded 2.95% debt cost explains. An illustrative utility goes from $7.56bn of rate base to a $2.74bn requirement and a residential rate of $12.50 per month plus 12.24¢/kWh. Turkey has no public equivalent in the baseline. The closest things are EPDK's distribution charge, which I could not open in numeric form, and the revision logic of YEKDEM and GDDK.

### Cited Findings

#### Calculation 1: the revenue requirement (rate base, WACC, depreciation, taxes)

**1. What it produces, who pays.** The annual dollars a utility may collect. Customers pay through rates; investors and lenders receive the return. RAP's guide states the base identity as "Rate Base Investment x Rate of Return + Operating Expenses = Revenue Requirement" **[P]** — [RAP Guide, Figure 8-1](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)

**2. Formula.**

$$RR = OM + Dep + T_{other} + T_{inc} + R \times RB - RC$$

$$RB = GP - AD - ADIT + CWC + MS + PP + CWIP_{allowed}$$

$$R = w_d k_d + w_p k_p + w_e k_e$$

$$T = 1 - \frac{(1-SIT)(1-FIT)}{1 - SIT \times FIT \times p} \times (1-TEP)$$

$$CIT = \frac{T}{1-T}\left(1 - \frac{WCLTD}{R}\right), \qquad T_{inc} = CIT \times R \times RB = RB \times w_e k_e \times \frac{T}{1-T}$$

| Term | Meaning | Unit |
|---|---|---|
| $RR$ | Revenue requirement | \$/yr |
| $OM$ | Operating and maintenance expense, including fuel where recovered in base rates | \$/yr |
| $Dep$ | Book depreciation expense | \$/yr |
| $T_{other}$ | Property, payroll and other non-income taxes | \$/yr |
| $T_{inc}$ | Income tax allowance on the equity return | \$/yr |
| $R$ | Weighted cost of capital (after-tax WACC) | fraction |
| $RB$ | Rate base | \$ |
| $RC$ | Revenue credits (rent, other revenue) | \$/yr |
| $GP$, $AD$ | Gross plant in service, accumulated depreciation | \$ |
| $ADIT$ | Accumulated deferred income taxes, a zero-cost source of funds, so subtracted | \$ |
| $CWC$ | Cash working capital; the template uses one-eighth of O&M | \$ |
| $MS$, $PP$ | Materials and supplies, prepayments | \$ |
| $w_d, w_p, w_e$ | Capital structure shares of debt, preferred, common equity | fraction |
| $k_d, k_p, k_e$ | Cost of debt, preferred, return on equity (ROE) | fraction/yr |
| $WCLTD$ | Weighted cost of long-term debt, $w_d k_d$ | fraction |
| $FIT$, $SIT$ | Federal and state income tax rates | fraction |
| $p$ | Share of federal tax deductible for state purposes | fraction |
| $TEP$ | Tax-exempt ownership share | fraction |

The last equality for $T_{inc}$ is my simplification of lines 34 and 35. It shows that the tax term does not depend on the cost of debt.

**3. Source.** Transource West Virginia, PJM OATT Attachment H-26, formula template for the 12 months ended 2027-12-31. Lines 34 and 35 on page 3 read "T=1 - {[(1 - SIT) * (1 - FIT)] / (1 - SIT * FIT * p)} * (1-TEP)" and "CIT=(T/1-T) * (1-(WCLTD/R))". Notes give FIT 21.0%, SIT 6.5%, p 0%, TEP 0%, and require a "13 month average balance, except ADIT" **[P]** — [H-26 template](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/twv/attachment-b-2027-ptrr-template-pdf.pdf). Plant enters at original cost, "used and useful" and prudence govern inclusion **[S, repo note]** — [RAP Guide](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf)

**4. How it differs between markets.**
- States regulate distribution and, in vertically integrated states, generation. FERC regulates transmission. The sum is the same; the ROE and the test year differ.
- Average authorized electric ROE: 9.84% in H1 2026 and for full-year 2025; 9.74% in 2024 **[S, repo note]** — [S&P Global, 2026-09-03](https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/09/average-gas-roe-edges-down-as-electric-holds-firm-in-h1-2026)
- FERC transmission ROE. MISO: FERC replaced a 12.38% return with a 9.98% base, and the D.C. Circuit on 2026-06-05 denied in part and dismissed in part the owners' petitions and denied Louisiana's **[P]** — [MISO Transmission Owners v. FERC, No. 25-1045](https://media.cadc.uscourts.gov/opinions/docs/2026/06/25-1045-2176977.pdf). New England: base cut to 9.57% from 10.57% on 2026-03-18 **[S, repo note]** — [Utility Dive](https://www.utilitydive.com/news/ferc-rwe-pjm-interconnection-iso-ne-roe-eversource/815296/)
- This H-26 template uses a 10.50% return and states "no change in ROE may be made absent a filing with FERC" **[P]** — [H-26 template](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/twv/attachment-b-2027-ptrr-template-pdf.pdf)

**5. Worked example A, a real filing, recomputed [P inputs, L arithmetic].**

| Step | Calculation | Result | Filed |
|---|---|---:|---:|
| Debt share | 26,273,677 / 66,060,139 | 39.7724% | 39.8% |
| Equity share | 39,786,463 / 66,060,139 | 60.2276% | 60.2% |
| Weighted debt | 39.7724% × 2.95% | 1.1733% | 1.17% |
| Weighted equity | 60.2276% × 10.50% | 6.3239% | 6.32% |
| $R$ | Sum | 7.4972% | 7.50% |
| $T$ | 1 − 0.935 × 0.79 | 26.135% | 26.14% |
| $CIT$ | 0.35382 × (1 − 1.1733/7.4972) | 29.845% | 29.84% |
| Rate base | 75,199,426 − 9,354,992 + 76,770 | 65,921,204 | 65,921,205 |
| Return | Rate base × R | 4,942,236 | 4,942,395 |
| Income tax | Rate base × 6.3239% × T/(1−T) | 1,475,007 | 1,475,007 |
| O&M, depreciation, property tax | 348,835 + 1,539,285 + 826,110 | 2,714,230 | Same |
| Gross requirement | Sum with filed return | 9,131,632 | 9,131,632 |
| Net of true-up | 9,131,632 − 828,011 | **8,303,621** | 8,303,621 |

- The return differs by $159 because 2.95% is rounded. The filed return implies 2.9506%.
- Cash working capital: 348,835 / 8 = 43,604, as filed.
- Requirement over rate base is 13.85% a year, which is the utility's fixed charge rate in that year.

**Worked example B, illustrative utility, $M.** Gross plant 13,000; accumulated depreciation 4,500; ADIT 1,250; non-fuel O&M 620, so CWC 77.5; materials 200; prepayments 30. Debt 47% at 5.00%, equity 53% at 9.80%.
1. Rate base = 13,000 − 4,500 − 1,250 + 77.5 + 200 + 30 = **7,557.5**.
2. $R$ = 2.35% + 5.194% = 7.544%. Return = 570.1, of which interest 177.6 and equity 392.5.
3. $T$ = 26.135%, $CIT$ = 24.360%, income tax = 138.9. Pre-tax WACC = 9.382%.
4. $RR$ = 620 + 900 fuel + 416 depreciation + 130 other taxes + 570.1 + 138.9 − 40 credits = **2,735.0**.
5. On 24,000 GWh that is **11.396¢/kWh**.
6. Sensitivity: 50 bp of ROE = 7,557.5 × 0.53 × 0.005 / (1 − T) = 27.1, or 0.113¢/kWh.

**6. Where it appears in published data.** FERC Form 1, with the template's page references: transmission O&M 321.112.b, depreciation 336.7.b&d, property tax 263.10.i, preferred stock 112.3.c **[P]** — [H-26 template](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/twv/attachment-b-2027-ptrr-template-pdf.pdf). PJM posts each owner's populated worksheets on its formula rates page, which AMP's filing says include "fully populated Microsoft Excel files with formulas intact" **[P]** — [AMPT 2026 PTRR narrative](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2026/amp/2026-ptrr-narrative.pdf)

**7. Closest Turkish calculation.** The baseline has no utility cost-of-service calculation. The nearest item is the market operator's revenue ceiling (Art. 116), split by k + l + m + n = 1, which is a revenue cap rather than a return on rate base. EPDK describes the distribution charge as covering network build, repair, maintenance and operating and investment costs **[P]** — [EPDK SKTT FAQ](https://www.epdk.gov.tr/Detay/Icerik/16-38/son-kaynak-tedarik-tarifesi-sktt-sikca-sorulan-). What differs: a US ROE is litigated in public with a named company's capital structure, and every line is traceable to Form 1. I could not open the Turkish equivalent decision.

#### Calculation 2: FERC formula rate and true-up

**1. What it produces, who pays.** An annual transmission revenue requirement that updates without a new rate case. PJM network customers and, for regional projects, the allocated zones pay.

**2. Formula, from the template's page 1.**

$$ATRR_{net} = GRR - RC + PPA + TU$$

$$ATRR_{zonal} = ATRR_{net} - RR_{Sch12} + INC_{nonSch12}$$

$$r_{PTP}^{year} = \frac{ATRR_{zonal}}{NSPL}, \quad r^{month}=\frac{r^{year}}{12}, \quad r^{week}=\frac{r^{year}}{52}, \quad r^{day,on}=\frac{r^{year}}{260}, \quad r^{day,off}=\frac{r^{year}}{365}$$

$$r^{hour,on}=\frac{r^{year}}{4160}, \qquad r^{hour,off}=\frac{r^{year}}{8760}$$

$$TU_y \approx (ATRR^{actual}_{y-2} - Rev^{collected}_{y-2}) \times (1+i)^{2}$$

$GRR$ is gross revenue requirement, $RC$ revenue credits, $PPA$ prior period adjustments, $TU$ true-up with interest, $RR_{Sch12}$ the part collected under Schedule 12, $INC$ approved incentives, $NSPL$ network service peak load in MW, $i$ the interest rate per year. The $TU$ line is my simplification: the template gives the result in "Attachment 3, line 4, Col. G+H", and I did not read that attachment.

**3. Source.** H-26 page 1 lines 1 to 26 **[P]** — [H-26 template](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/twv/attachment-b-2027-ptrr-template-pdf.pdf). AMP's narrative describes the Section 1(b) protocol duty to let interested parties "replicate the calculation" **[P]** — [AMPT narrative](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2026/amp/2026-ptrr-narrative.pdf)

**4. How it differs between markets.** PJM has one attachment per owner: H-26 for Transource, H-14A for AEP, H-32B for AMP, H-11A for FirstEnergy South. SMECO is a stated rate, not a formula: $17,086,212 fixed since 2018-05-01, with only the divisor changing **[P]** — [Attachment H-9C](https://agreements.pjm.com/eTariff/transformedTariffs/oatt/Sections/30388.html). ERCOT uses commission-approved cost of service with interim updates, not formula rates **[P]** — [16 TAC 25.192 proposal text](https://www.sos.texas.gov/texreg/archive/July242026/Proposed%20Rules/16.ECONOMIC%20REGULATION.html)

**5. Worked example.** Transource West Virginia's 2027 net ATRR is 8,303,621, and line 11 assigns all 8,303,621 to Schedule 12, so zonal ATRR and its point-to-point rate are zero **[P, L]**. Illustrative true-up: projected 100.0, actual 104.0, 8% interest for two years, so the next rate adds 4.00 × 1.1664 = **4.666**.

**6. Published data.** PJM formula rates page, per AMP's narrative: `pjm.com/markets-and-operations/billing-settlements-and-credit/formula-rates`. AMP's 2026 result: PTRR $25,590,052.76 ATSI, $3,718,681.97 AEP, $3,356,360.80 Dayton **[P]** — [AMPT narrative](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2026/amp/2026-ptrr-narrative.pdf)

**7. Closest Turkish calculation.** The shape matches YEKDEM's versioned unit cost and GDDK: estimate first, correct later. Turkey's correction reaches back up to 12 billing periods and is booked as a later invoice item (baseline). What differs: a formula rate true-up carries interest and flows into next year's rate for all customers, while GDDK reallocates between named participants.

#### Calculation 3: AFUDC, the return during construction

**1. What it produces, who pays.** A capitalized cost of funding construction, added to plant and recovered later through rate base.

**2. Formula.**

$$A_i = s\frac{S}{W} + d\frac{D}{D+P+C}\left(1-\frac{S}{W}\right), \qquad A_e = \left[1-\frac{S}{W}\right]\left[p\frac{P}{D+P+C} + c\frac{C}{D+P+C}\right]$$

$A_i$ is the gross borrowed-funds rate, $A_e$ the equity-funds rate. $S$ is average short-term debt, $s$ its rate, $D$ long-term debt, $d$ its rate, $P$ preferred stock, $p$ its rate, $C$ common equity, $c$ its rate, $W$ average construction work in progress. Balances are in dollars, rates per year.

**3. Source.** 18 CFR Part 101, Electric Plant Instruction 3(17) **[P]** — [18 CFR 101](https://www.law.cornell.edu/cfr/text/18/part-101)

**4. How it differs between markets.** FERC formula rates may instead put construction work in progress in rate base, shown as line 25 "CWIP" in the template, which earns a current return **[P]** — [H-26 template](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/twv/attachment-b-2027-ptrr-template-pdf.pdf)

**5. Worked example, illustrative.** $S$ 200, $W$ 1,000, $s$ 5%, $D$ 3,552, $C$ 4,006, $d$ 5%, $c$ 9.8%, $M. $A_i$ = 2.880%, $A_e$ = 4.155%, total 7.035%, so **$70.4M a year** on $1,000M of construction **[L]**.

**6. Published data.** FERC Form 1 construction schedules. I did not read a filed example.

**7. Closest Turkish calculation.** None in the baseline.

#### Calculation 4: from revenue requirement to a rate per kWh

**1. What it produces, who pays.** Class revenue targets and tariff prices. Each customer class pays its allocated share.

**2. Formula.**

$$RR_c = \sum_{f} RR_f \times a_{f,c}, \qquad CC_c = \frac{RR_{C}\,a_{C,c}}{12\,N_c}, \qquad p_c = \frac{RR_c - 12\,N_c\,CC_c}{E_c}$$

$f$ is the function (energy, demand, customer), $a_{f,c}$ class $c$'s share of that function, $N_c$ customers, $E_c$ class energy in kWh, $CC_c$ the monthly customer charge in \$, $p_c$ the volumetric price in \$/kWh.

**3. Source.** The structure is standard practice; RAP's guide covers it under cost of service and rate design, and RAP notes approaches "vary widely from state to state", with "little guidance" from theory on joint and common costs **[P]** — [RAP Guide, chapter 8](https://www.raponline.org/wp-content/uploads/2023/09/rap-lazar-electricity-regulation-US-june-2016.pdf). The allocation shares below are my inputs. NARUC's cost allocation manual was not read.

**4. How it differs between markets.** California added an income-graduated fixed charge: PG&E's Base Services Charge began 2026-03-01 at $24.15 a month for most customers **[S, a search summary only; PG&E's site answered 403 on 2026-12-28, so no primary text was read]**. FPL charges $10.52 and an inclining second block **[P]** — [FPL tariff, Sheet 8.201](https://www.fpl.com/content/dam/fplgp/us/en/rates/pdf/electric-tariff-section8.pdf)

**5. Worked example, illustrative.** Continuing example B: energy 960, customer 210, demand 1,565.0.

| Class | Energy share | Demand share | Customer share | Allocated $M | Average ¢/kWh |
|---|---:|---:|---:|---:|---:|
| Residential | 38% | 48% | 75% | 1,273.5 | 13.964 |
| Commercial | 34% | 33% | 23% | 891.2 | 10.921 |
| Industrial | 28% | 19% | 2% | 570.4 | 8.487 |

Residential: customer charge = 157.5M / (1,050,000 × 12) = **$12.50/month**. Volumetric = (1,273.5 − 157.5) / 9,120 GWh = **12.237¢/kWh**. A 1,000 kWh bill = **$134.87**.

**6. Published data.** EIA Form 861 and the EIA retail averages. 2025 US averages: residential 17.30¢, commercial 13.41¢, industrial 8.62¢, all sectors about 13.63¢/kWh **[P]** — [EIA](https://www.eia.gov/energyexplained/electricity/prices-and-factors-affecting-prices.php)

**7. Closest Turkish calculation.** The national tariff by subscriber group. EPDK says the distribution charge "aynı abone grubundaki tüm tüketicilere aynı şekilde uygulanır" and that "Ulusal tarife kapsamında devlet desteği uygulanmaktadır" **[P]** — [EPDK SKTT FAQ](https://www.epdk.gov.tr/Detay/Icerik/16-38/son-kaynak-tedarik-tarifesi-sktt-sikca-sorulan-). What differs: US class shares come from a filed cost-of-service study, and a state subsidy in the energy line has no general US parallel.

#### Code and output for this question **[L]**

```python
# Q1. Revenue requirement. A: replicate a real FERC formula rate. B: illustrative rate case to a cents/kWh rate.
def T_comp(FIT,SIT,p=0.0,TEP=0.0):           # Attachment H-26 p.3 line 34
    return 1-((1-SIT)*(1-FIT))/(1-SIT*FIT*p)*(1-TEP)
def CIT(T,WCLTD,R):                          # line 35
    return T/(1-T)*(1-WCLTD/R)
# A. Transource West Virginia, Attachment H-26, rate year 2027
RB=65_921_205; OM=348_835; DEP=1_539_285; OT=826_110
D=26_273_677; E=39_786_463; kd=.0295; ke=.1050
wd,we=D/(D+E),E/(D+E)
WCLTD,REQ=wd*kd,we*ke; R=WCLTD+REQ
T=T_comp(.21,.065); C=CIT(T,WCLTD,R)
RET=RB*R; TAX=RET*C; GROSS=OM+DEP+OT+TAX+RET
print(f"H-26 wd={wd:.4%} we={we:.4%} WCLTD={WCLTD:.4%} R={R:.4%} T={T:.4%} CIT={C:.4%} 1/(1-T)={1/(1-T):.4%}")
print(f"H-26 return={RET:,.0f} (filed 4,942,395)  incometax={TAX:,.0f} (filed 1,475,007)  gross={GROSS:,.0f} (filed 9,131,632)")
kd_imp=(4_942_395/RB-REQ)/wd
print(f"H-26 implied unrounded debt cost {kd_imp:.4%}; tax shortcut RB*we*ke*T/(1-T)={RB*REQ*T/(1-T):,.0f}")
print(f"H-26 net ATRR={9_131_632-828_011:,.0f}; CWC check 1/8*O&M less acct-566 amort = {(348_835-0)/8:,.0f} (filed 43,604)")
print(f"H-26 rate base check: {75_199_426-9_354_992+76_770:,.0f}; RR/RB={9_131_632/RB:.2%}")
# B. Illustrative vertically integrated utility ($M)
gross=13000; accdep=4500; adit=-1250; mats=200; prepay=30
om_nonfuel=620; fuel=900; dep=416; othertax=130; revcr=-40
cwc=om_nonfuel/8
rb=gross-accdep+adit+cwc+mats+prepay
wd,kd,we,ke=.47,.05,.53,.098
WC,REQ=wd*kd,we*ke; R=WC+REQ
T=T_comp(.21,.065); C=CIT(T,WC,R)
ret=rb*R; tax=ret*C
rr=om_nonfuel+fuel+dep+othertax+ret+tax+revcr
sales=24000  # GWh
print(f"RC rb={rb:,.1f} R={R:.3%} T={T:.3%} CIT={C:.3%} ret={ret:,.1f} tax={tax:,.1f} RR={rr:,.1f} avg={rr/sales*100:.3f} c/kWh")
print(f"RC after-tax interest={rb*WC:,.1f} equity return={rb*REQ:,.1f} pre-tax WACC={R+R*C:.3%}")
dROE=rb*we*.005/(1-T); print(f"RC 50bp ROE = {dROE:,.1f} M = {dROE/sales*100:.3f} c/kWh")
En=fuel+60; Cu=210; De=rr-En-Cu
shE={'Res':.38,'Com':.34,'Ind':.28}; shD={'Res':.48,'Com':.33,'Ind':.19}; shC={'Res':.75,'Com':.23,'Ind':.02}
gwh={k:v*sales for k,v in shE.items()}; cust={'Res':1_050_000,'Com':140_000,'Ind':2_000}
for k in shE:
    cl=En*shE[k]+De*shD[k]+Cu*shC[k]
    print(f"RC {k}: E={En*shE[k]:,.1f} D={De*shD[k]:,.1f} C={Cu*shC[k]:,.1f} total={cl:,.1f} avg={cl/gwh[k]*100:.3f} c/kWh")
    if k=='Res':
        cc=Cu*shC[k]*1e6/(cust[k]*12); vol=(cl-Cu*shC[k])/gwh[k]*100
        print(f"RC Res customer charge=${cc:.2f}/mo volumetric={vol:.3f} c/kWh; 1,000 kWh bill=${cc+10*vol:.2f}")
print(f"RC En={En} Cu={Cu} De={De:,.1f}")
# True-up: projected vs actual with two years of interest
proj,act,i=100.0,104.0,.08
print(f"TrueUp under-collection {act-proj:.2f}; with interest {(act-proj)*(1+i)**2:.3f}")
# AFUDC, 18 CFR Part 101, Electric Plant Instruction 3(17)
S_,W_,s_,D_,P_,C_,d_,c_=200,1000,.05,3552,0,4006,.05,.098
Ai=s_*(S_/W_)+d_*(D_/(D_+P_+C_))*(1-S_/W_); Ae=(1-S_/W_)*(c_*(C_/(D_+P_+C_)))
print(f"AFUDC Ai={Ai:.3%} Ae={Ae:.3%} total={Ai+Ae:.3%} on $1,000M CWIP = ${(Ai+Ae)*W_:.1f}M/yr")
```

```text
H-26 wd=39.7724% we=60.2276% WCLTD=1.1733% R=7.4972% T=26.1350% CIT=29.8449% 1/(1-T)=135.3821%
H-26 return=4,942,236 (filed 4,942,395)  incometax=1,475,007 (filed 1,475,007)  gross=9,131,473 (filed 9,131,632)
H-26 implied unrounded debt cost 2.9506%; tax shortcut RB*we*ke*T/(1-T)=1,475,007
H-26 net ATRR=8,303,621; CWC check 1/8*O&M less acct-566 amort = 43,604 (filed 43,604)
H-26 rate base check: 65,921,204; RR/RB=13.85%
RC rb=7,557.5 R=7.544% T=26.135% CIT=24.360% ret=570.1 tax=138.9 RR=2,735.0 avg=11.396 c/kWh
RC after-tax interest=177.6 equity return=392.5 pre-tax WACC=9.382%
RC 50bp ROE = 27.1 M = 0.113 c/kWh
RC Res: E=364.8 D=751.2 C=157.5 total=1,273.5 avg=13.964 c/kWh
RC Res customer charge=$12.50/mo volumetric=12.237 c/kWh; 1,000 kWh bill=$134.87
RC Com: E=326.4 D=516.5 C=48.3 total=891.2 avg=10.921 c/kWh
RC Ind: E=268.8 D=297.4 C=4.2 total=570.4 avg=8.487 c/kWh
RC En=960 Cu=210 De=1,565.0
TrueUp under-collection 4.00; with interest 4.666
AFUDC Ai=2.880% Ae=4.155% total=7.035% on $1,000M CWIP = $70.4M/yr
```

### Inferences
- **A fast audit of any FERC transmission filing is one line:** income tax = rate base × weighted equity × T/(1−T). Debt cost cannot change it. For a 26.135% tax rate that multiplier is 0.3538, so each $1 of equity return costs customers about $1.35.
- **ROE moves bills less than rate base does.** In example B, 50 bp is 0.113¢/kWh. The same rate base carried at 13.85% a year, as in the real filing, means each new $1bn adds about $138M a year in early years.
- **The tax term favours debt-heavy structures for customers.** Moving share from equity to debt lowers both the return and the gross-up, which is why capital structure fights recur.

### Gaps
- NARUC's Electric Utility Cost Allocation Manual and its rate design manual: not read, so allocation methods such as 4CP, 12CP and average-and-excess are described only through the tariffs I read.
- MISO Attachment O and SPP Attachment H text: my guessed URLs returned 404 and search was unavailable. From memory, both follow the same logic, but I could not confirm it.
- Attachment 3 of H-26, which holds the true-up interest calculation, and the FERC interest rate in 18 CFR 35.19a.
- Turkey's distribution revenue regulation, reasonable return rate and TEİAŞ revenue cap: EPDK's pages loaded, but the tariff documents sit behind scripted listings I could not open.

## How are transmission charges computed?

### Takeaway
US transmission is a fixed annual cost divided by a peak-based billing determinant, so the money each customer pays depends on their load in a few hours. The divisor differs by market: PJM uses one annual coincident peak, ISO-NE uses each month's peak, ERCOT uses the average of four summer peaks today; a rule for twelve was adopted 2026-12-17 according to T&D World (adopted text not read). PJM capacity runs on a separate five-peak ticket. On real 2026 rates, a 500 MW load in the AEP zone pays $69.4M a year, a 2.5 kW household's capacity costs $268 a year, and a 45 MW Texas load saves $2.86M a year by curtailing through four intervals. Turkey's tariff, as far as I could read, has no equivalent peak-hour exposure.

### Cited Findings

#### Calculation 5: network integration transmission service (NITS) and point-to-point rates

**1. What it produces, who pays.** A zonal $/MW-year rate. Load-serving entities pay for their share of zonal peak, and the amount is credited to transmission owners. PJM adds that owners "do not actually pay themselves" and that the charge is offset by an equal credit **[P]** — [PJM Manual 27, Section 5.2.2](https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf)

**2. Formula.**

$$r_z = \frac{ATRR_z}{NSPL_z}, \qquad C_{i,d} = PLC^{N}_{i,d} \times \frac{r_z}{365}$$

$$SF_d = \frac{NSPL^{alloc}_{area}}{\sum_i Upload_{i,d}}, \qquad Credit_{TO} = \sum_i C_i \times \frac{ATRR_{TO}}{ATRR_z}, \qquad r_{PTP} = \frac{ATRR}{\overline{CP}_{12}}$$

$r_z$ is the zonal rate in \$/MW-yr, $ATRR_z$ the zonal requirement in \$/yr, $NSPL_z$ the zonal network service peak load in MW, $PLC^{N}_{i,d}$ customer $i$'s daily network peak load contribution in MW including losses, $SF_d$ the daily scaling factor, $\overline{CP}_{12}$ the average of twelve monthly peaks in MW.

**3. Source.** PJM Manual 27, revision 103, effective 2025-07-23, Sections 5.2.1 to 5.3. "Daily Network Service Charge = Daily Peak Load Contribution * (Annual Zonal Network Integration Transmission Service rate / Number of days per year)". NSPL comes from "the preceding 12 months ending October 31", is published by November 15, and is effective January 1 **[P]** — [Manual 27](https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf). Manual 19 calls this "1CP zonal load contributions for Network Service billing" **[P]** — [Manual 19, revision 39, 2026-06-30](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)

**4. How it differs between markets.**

| Market | Billing determinant | Charge | Status |
|---|---|---|---|
| PJM | One zonal coincident peak in the 12 months to October 31 | Daily, rate/365 | [P] Manual 27 |
| ISO-NE | "hourly load ... coincident with the coincident aggregate load of all Network Customers served in each Local Network in the hour in which the coincident load is at its maximum for the month" | Monthly Regional Network Load × Local Network RNS Rate | [P] [OATT II.21.1, II.21.2](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_2/oatt/sect_ii.pdf) |
| ERCOT | Average of June to September peaks, today | Monthly, postage-stamp | [P] Calculation 6 |
| MISO, SPP, NYISO, CAISO | Not confirmed | Not confirmed | See Gaps |

ISO-NE excludes load offset by non-Generator-Asset resources and behind-the-meter output, and sets the rate to zero for qualifying storage charging load (II.21.2, II.21.3) **[P]** — [ISO-NE OATT](https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_2/oatt/sect_ii.pdf)

**5. Worked examples, real filings [P inputs, L arithmetic].**

| Filing | Calculation | Result | Filed |
|---|---|---:|---:|
| [SMECO 2026](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2026/smeco/smeco-annual-nits-filing.pdf) | 17,086,212 / 6,015.50 | $2,840.36/MW-yr | $2,840.36 |
| [FirstEnergy South 2025](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2025/south-fe-op-co/sfc-2025-atrr-summary-h-11a-pdf.pdf), network | 150,009,602 / 8,937.6 | $16,784.10/MW-yr | $16,784.10 |
| Same, point-to-point | 150,009,602 / 7,677.0 | $19,540.13/MW-yr | $19,540.13 |
| Same, monthly | 19,540.13 / 12 | $1,628.34 | $1,628.34 |
| Same, on-peak hourly | 19,540.13 / 4,160 | $4.70/MWh | $4.70 |
| Same, Schedule 1A | 1,670,803 / 50,298,413 | $0.0332/MWh | $0.0332 |

[AEP zone 2026](https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-integration-trans-service-january-2026.pdf): $138,848.55/MW-yr on a zonal requirement of $3,292,129,176.97 **[P]**, and [PJM's October 2026 table](https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-integration-trans-service-october-2026.pdf) shows the same rate. Schedule 1A is $0.0233/MWh **[P]** — [AEP summary](https://docs.aep.com/docs/requiredpostings/TariffFilings/2025/2026EastOpCoAnnualProjection/04%202026%20Projected%20AEP%20Summary%20v2.doc). Corrected 2026-12-28: this note first used $60,050.97, which covers AEP's operating companies only ($1,423,820,533). Load in the zone also pays AEP's transmission companies ($1,864,589,962) and AMP Transmission ($3,718,682). So:
1. Implied NSPL = 3,292,129,176.97 / 138,848.55 = 23,710.2 MW, the figure the H-26 template cites.
2. A 500 MW load pays 500 × 138,848.55 / 365 = $190,203.49 a day, or **$69.42M a year**.
3. A household with an illustrative 2.0 kW share pays $277.70 a year, $23.14 a month, or 2.65¢/kWh at 874 kWh a month.

**6. Published data.** PJM posts zonal NSPLs by November 15 and rates under Billing, Settlements and Credit **[P]** — [Manual 27](https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf). PJM's zonal rate equals the sum of owners' requirements over one NSPL, and the rate-setting filings cite it: the 2027 template uses "AEP East Zone Network Service Peak Load (1 CP) 23,710" **[P]** — [H-26 template](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2027/twv/attachment-b-2027-ptrr-template-pdf.pdf)

**7. Closest Turkish calculation.** TEİAŞ's transmission tariff, whose page links to EPDK **[P]** — [TEİAŞ Tarifeler](https://www.teias.gov.tr/tarifeler). EPDK says the retail distribution charge covers delivery "iletim ve dağıtım sistemi üzerinden". The baseline adds that capacity mechanism cost enters the transmission tariff (Art. 5(3)). What differs: US rates are published per zone as a formula output, and the customer's own peak sets the bill. I could not confirm whether any Turkish customer pays on kW at system peak.

#### Calculation 6: ERCOT 4CP and the proposed 12CP

**1. What it produces, who pays.** A postage-stamp allocation of all ERCOT transmission cost. Distribution service providers pay each transmission owner, then pass costs to retail through the Transmission Cost Recovery Factor (TCRF). Large customers pay per kW of their own 4CP. ERCOT-wide cost for 2025 was about $5.4bn **[S]** — [NRG comments citing Docket 57491](https://www.nrg.com/assets/documents/energy-policy/nrg-comments-on-transmission-cost-recovery-puct-staff-rfc-1-090925.pdf)

**2. Formula, today.**

$$r_{TSP} = \frac{TCOS_{TSP}}{4CP_{ERCOT}}, \qquad C_{DSP,m} = \sum_{TSP} \frac{r_{TSP}}{12} \times 4CP_{DSP,y-1}, \qquad 4CP = \frac{1}{4}\sum_{m=Jun}^{Sep} D_{m}$$

$$TCRF_{class} = \frac{\left\{\left[\sum_i (NWTR_i \times NL_i) - \sum_i (BWTR_i \times NL_i)\right] \times \tfrac{1}{2} \times ALLOC\right\} + ADJ}{BD}$$

$$ADJ = \sum_{p=1}^{6}\left[EXP_p - (REV_p - ADJP1_p - ADJP2_p)\right]$$

$TCOS_{TSP}$ is commission-approved cost of service in \$/yr, $D_m$ demand in the system peak interval of month $m$ in kW, $NWTR_i$ and $BWTR_i$ the new and base wholesale rates in \$/kW-yr, $NL_i$ the utility's 4CP load in kW, $ALLOC$ the class share, $BD$ the class billing determinant over six months in kWh or kW, $EXP_p$ and $REV_p$ transmission expense and TCRF revenue in period $p$, $ADJP1_p$ and $ADJP2_p$ one-sixth of earlier adjustments.

**Status, 2026-12-28.** [T&D World, 2026-12-18](https://www.tdworld.com/policy/news/55426106/puct-enacts-new-ercot-large-load-transmission-cost-rules-raising-btm-flexibility-concerns-ahead-2028-demand-surge) reports that the PUCT adopted 12CP on 2026-12-17 **[S]**. No official text was found on ercot.com on 2026-12-28, and the PUCT order was not read. ERCOT's [report of 2026-12-10](https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf), PDF p. 17, still says the PUCT is reviewing the allocation **[P]**. The formula below is the method as proposed; the final order can differ.

**Formula, proposed.** $r_{TSP} = TCOS_{TSP} / 12CP_{ERCOT}$, with the DSP billed on the previous year's 12CP, and the TCRF numerator becoming the whole cost:

$$TCRF_{class} = \frac{\left[\sum_i (NTSR_i \times DSPL) \times \tfrac{1}{2} \times ALLOC\right] + ADJ}{BD}, \qquad BD^{large}_{min} = \max(\text{contract peak},\ NCP,\ 12CP)$$

**3. Source.**
- Current rule **[P]**: "average of the 4CP demand that is coincident with the ERCOT 4CP", June to September — [16 TAC 25.192](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-192), [16 TAC 25.193](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-193). Interval length today is 15 minutes per NRG **[S]** — [NRG](https://www.nrg.com/assets/documents/energy-policy/nrg-comments-on-transmission-cost-recovery-puct-staff-rfc-1-090925.pdf)
- Proposal **[P]**, Texas Register 2026-07-24, Project 58000: "replace the four coincident peak (4CP) methodology with a 12 coincident peak (12CP) methodology", with 12CP intervals defined as "The set of 12 30-minute intervals composed of the ERCOT system monthly peak demand interval for each of the 12 calendar months from October 1 of one year through September 30 of the subsequent year". Comments were due 2026-08-11 — [Texas Register](https://www.sos.texas.gov/sites/default/files/register/issue-603fee82-2026-07-24/html/July242026/Proposed%20Rules/16.ECONOMIC%20REGULATION.html) (address changed; read again 2026-12-28), TCRF figure 202602812-1.pdf (read 2026-11-01; its old address now returns 404)
- Method and start as proposed **[P]**: load definitions in §25.192(b)(2)-(4), p. 10; ERCOT files the values by December 1 each year, §25.192(f)(1), p. 18; start in §25.192(l), p. 26, with no calendar date: 12CP begins with the order in the next docket that sets the annual transmission charges — [PUCT Project 58000, proposal for publication, 2026-07-09, 37 pages, hosted by ERCOT](https://www.ercot.com/files/docs/2026/07/23/PUCT-Project-58000-pfp_adopted-9-July-2026.pdf). The Texas Register copy numbers the start rule (l)(1)
- Large load billing, proposed §25.193(d): the greater of contracted peak, highest non-coincident peak in the past year, or 12CP, "for a period of no less than 20 years" **[P]** — same source
- Background: SB 6 requires rule changes by 2026-12-31, and staff's draft report with six recommendations came out 2026-03-16 **[S]** — [K&L Gates, 2026-03-30](https://www.klgates.com/Request-for-Comments-on-Texas-PUCT-Draft-Report-Regarding-Transmission-Cost-Recovery-in-the-ERCOT-Region-3-30-2026)
- Tariff application **[P]**: "the monthly per unit cost (TCRF) multiplied times the Retail Customer's appropriate monthly billing determinant (kWh, [4CP kW] [4CP kVA] or [NCP kW] [NCP kVA])" — [AEP Texas tariff, Section 6.1.1.4.1](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Sept_29_2026_RAR_ITR.pdf)

**4. How it differs between markets.** ERCOT is the only market here with one statewide postage stamp and an explicit four-interval target. Rates, AEP Texas Rider TCRF effective 2026-09-29: residential $0.017194/kWh; secondary above 10 kW $6.232736 per average 4CP kW plus an NCP variant at $4.139791/kW; primary $6.441555 or $6.374133; transmission service $5.956038 **[P]**. Class allocators: residential 47.309%, transmission 9.307% **[P]** — [AEP Texas tariff](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Sept_29_2026_RAR_ITR.pdf). NRG cites a range from Oncor's $3.395215 to TNMP's $7.109469 per kW, as of its 2025 comments **[S]**.

**5. Worked example.**

Real rate, illustrative load. A 50 MW flat load on AEP Texas transmission service, $5.956038 per kW-month:
1. Average 4CP of 45,000 kW: 45,000 × 5.956038 = $268,022 a month, **$3.216M a year**.
2. Curtailed to 5,000 kW in all four intervals: $29,780 a month, **$0.357M a year**.
3. Saving: **$2.859M a year**, from four intervals of action.
4. Sanity check: $5.4bn over an assumed 75,000 MW = $72.00/kW-yr, or $6.00/kW-month, close to the filed $5.956. The 75,000 MW is my assumption **[L]**.

TCRF, illustrative inputs tuned near the filed value. ΣNWTR×NL = $1,160M, ΣBWTR×NL = $300M, ALLOC 47.309%, ADJ $2M, BD 12.0 billion kWh: (860M × 0.5 × 0.47309 + 2M) / 12.0bn = **$0.017119/kWh**, against the filed $0.017194 **[L]**.

Same customer under each determinant. Illustrative monthly coincident loads, January to December, MW: 70, 68, 66, 72, 80, 92, 95, 96, 90, 78, 70, 72.

| Determinant | Normal MW | If curtailed to 10 MW June to September |
|---|---:|---:|
| 1CP (PJM style) | 96.00 | 80.00, only if the annual peak still falls in summer |
| 4CP (ERCOT today) | 93.25 | 10.00 |
| 12CP (ERCOT proposal, ISO-NE style average) | 79.08 | 51.33 |

At Texas's $5.956 rate the curtailing customer pays $0.71M under 4CP and $3.67M under 12CP. A new large load with 100 MW contracted, 95 MW NCP and 79 MW 12CP would bill on 100 MW: **$7.15M a year**, regardless of curtailment **[L]**.

**6. Published data.** ERCOT files each DSP's 4CP with the commission by December 1 under the rule **[P]**. PUCT's annual Transmission Charge Matrix holds TSP rates, per NRG's Docket 57491 citation **[S]**. ERCOT's 4CP report page returned 403 to me, so I cannot give its exact field names.

**7. Closest Turkish calculation.** No Turkish charge in the baseline depends on a consumer's load in a handful of system peak intervals. The closest load-side behavioural charge is consumption KÜPST, starting 2027-01-01 with tolerances 0.75 and 0.30 and multiplier 0.01. What differs: KÜPST punishes deviation from a plan, while 4CP rewards being absent at peak.

#### Calculation 7: PJM peak load contribution and the capacity charge

**1. What it produces, who pays.** Each customer's share of PJM capacity cost. The electric distribution company assigns a Peak Load Contribution ("capacity ticket"), and the LSE pays daily.

**2. Formula.**

$$PLC_c \approx \frac{1}{5}\sum_{h \in 5CP} L_{c,h} \times LF \times k_{EDC}$$

$$FZSF_z = \frac{FinalZonalUCAP_z}{FPR \times AdjZWNSP_z}, \qquad UCAP_{i,d} = OPL_{i,d} \times FZSF_z \times FPR, \qquad Charge_{i,d} = UCAP_{i,d} \times P_z$$

$L_{c,h}$ is the customer's metered load in each of the five peak hours in MW, $LF$ a loss factor, $k_{EDC}$ the utility's scaling to its weather-normalized zonal peak. $FZSF_z$ is the final zonal scaling factor, $FPR$ the forecast pool requirement, $AdjZWNSP_z$ the adjusted zonal weather-normalized summer peak in MW, $OPL_{i,d}$ the LSE's obligation peak load, the sum of its customers' PLCs in MW, $UCAP_{i,d}$ the daily unforced capacity obligation in MW, $P_z$ the zonal capacity price in \$/MW-day. The first line is a typical form, not a rule: PJM says allocation uses "EDC-specific methodologies that typically employ the customer's shares of RTO actual peaks".

**3. Source.**
- Manual 18, revision 63, effective 2026-09-24, Sections 7.3 to 7.5: "DailyUCAPOblig = ObligPeakLoad*FinalZonalPRMScalingFactor*FPR", spelled PRM in the extracted text, though the term is the Final Zonal RPM Scaling Factor. "The EDC is also responsible for allocating the Obligation Peak Load ... by calculating Peak Load Contributions (i.e., 'capacity tickets')" **[P]** — [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)
- Manual 19, Section 4.3: "the five highest non-holiday weekday RTO unrestricted daily peaks (5CP)", June 1 to September 30, with load drop estimates added back, and "5CP data are typically released in mid-October" **[P]** — [Manual 19](https://www.pjm.com/-/media/DotCom/documents/manuals/m19.pdf)
- Prices. 2026/27: $329.17/MW-day UCAP across all zones, at the cap, FPR 0.917, IRM 19.1% **[P]** — [2026/27 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-bra-report.pdf). 2027/28: $333.44, FPR 0.926. 2028/29: $325.00, FPR 0.9401, all at the cap, with the cap $256.75/MW-ICAP **[P]** — [2028/29 BRA report](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2028-2029/2028-2029-bra-results-report.pdf)

**4. How it differs between markets.** PJM separates two tickets: 1CP for transmission, 5CP for capacity. I saw neither in Turkey. ERCOT has no capacity auction in the sources I read, which leaves 4CP as its main peak-based wholesale charge. MISO and NYISO capacity allocation was not read.

**5. Worked example.** 2026/27 price and FPR are real. Loads, loss factor, $k_{EDC}$ of 0.97 and scaling factor of 1.02 are illustrative.
1. Five peak hours: 4.8, 5.1, 4.6, 5.0, 4.9 MW. Mean 4.880 MW.
2. Losses 1.03: 5.0264 MW. Utility scaling 0.97: PLC **4.8756 MW**.
3. UCAP = 4.8756 × 1.02 × 0.917 = 4.5604 MW.
4. Daily charge = 4.5604 × 329.17 = **$1,501.13**, or **$547,913 a year**, $112.38 per kW of PLC.
5. Each 1 MW taken off the five-peak average saves **$112,277 a year**.
6. Household with 2.5 kW PLC: **$280.95 a year**, $23.41 a month, 2.68¢/kWh at 874 kWh a month. At the 2024/25 price of $28.92 the same household paid $24.68 **[S for that price, repo note]**.
7. Update 2026-12-28, final values. After the Third Incremental Auction PJM posted an FPR of 0.9291, an AEP zone scaling factor of 0.961985 and a Final Zonal Capacity Price of $329.08 for 2026/27 **[P]** — [results workbook, sheet FZSF-FZCP](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2026-2027/2026-2027-3ia-results.xlsx). With them the household in item 6 pays **$268.39 a year**, $22.37 a month, 2.56¢/kWh. Calculation 9 uses these values.

**6. Published data.** PJM BRA reports, planning parameters and zonal scaling factors. PJM publishes 5CP dates in mid-October. PLCs by customer are not public. They go from the EDC to the LSE by December 31 before the delivery year **[P]** — [Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf)

**7. Closest Turkish calculation.** The capacity mechanism, eq. (1) to (6) in the baseline. In Turkey TEİAŞ pays a monthly budget to eligible plants and the cost goes into the transmission tariff. In PJM load buys a cleared product at a daily price, and each customer's share follows its own peak. Scale: Turkey's June 2026 list was 1.01bn TL. On an assumed 28 TWh of monthly consumption that is about 36 TL/MWh, or $0.72/MWh. The PJM household pays about $26.80/MWh, about 37 times more per MWh **[L; the 28 TWh is my assumption]**.

#### Calculation 8: regional cost allocation (PJM DFAX, Order 1920)

**1. What it produces, who pays.** The share of a new project's annual cost that each zone pays. Network customers then pay "in proportion to their Network Service Peak Load share in that Zone" **[P]** — [Manual 27, Section 10.3](https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf)

**2. Formula.**

$$U_z = DFAX_z \times Peak_z, \quad DFAX_z = 0 \text{ if } \lvert DFAX_z \rvert < 0.01$$

$$S^{DFAX}_z = w_{\sigma} \times \frac{\lvert U_z \rvert}{\sum_{k \in \sigma} \lvert U_k \rvert}, \qquad \sigma = \text{sign}(U_z)$$

$$S^{final}_z = 0.5 \times LRS_z + 0.5 \times S^{DFAX}_z \quad \text{(regional and necessary lower voltage, at least \$5M)}$$

$$S^{final}_z = S^{DFAX}_z \quad \text{(lower voltage, at least \$5M)}, \qquad S^{final}_{host} = 1 \quad \text{(lower voltage, under \$5M)}$$

$DFAX_z$ is the zone's distribution factor on the upgrade, dimensionless, $Peak_z$ zonal peak in MW, $w_\sigma$ the share of net energy flow in that direction from an 8,760-hour production cost run, $LRS_z$ the load-ratio share on network peak load.

**3. Source.** Manual 14B, revision 59, effective 2026-04-22, Attachment A: "50% of the cost of the upgrade will be assigned annually on a load-ratio share" and "50% ... on a directionally-weighted solution-based DFAX methodology", the 0.01 threshold, CETO participation factors, and the 8,760-hour run **[P]** — [Manual 14B](https://www.pjm.com/-/media/DotCom/documents/manuals/m14b.pdf)

**4. How it differs between markets.** ERCOT socializes everything through the postage stamp. PJM splits. MISO's and SPP's region-wide methods were not confirmed by primary text. Order 1920: FERC received more than three dozen compliance proposals by mid-June 2026 and the Fourth Circuit heard argument on 2026-09-15, decision pending **[S, repo note]**. PJM's owners and states failed to agree. They asked FERC for a schedule where owners file a long-term cost allocation method under FPA Section 205 with "a separate attached proposal by the PARSEC" **[P]** — [PJM joint motion, 2026-09-25](https://www.pjm.com/-/media/DotCom/documents/ferc/filings/2026/20260925-rm21-17-000.pdf)

**5. Worked example, illustrative.** A $1,000M regional project with a 13% carrying charge costs $130M a year. Direction weights 70% forward, 30% reverse.

| Zone | Peak MW | DFAX | Use MW | DFAX share | Load ratio | Final | $M/yr | $/MW-yr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 20,000 | +0.12 | 2,400 | 53.33% | 40% | 46.67% | 60.67 | 3,033 |
| B | 15,000 | +0.05 | 750 | 16.67% | 30% | 23.33% | 30.33 | 2,022 |
| C | 10,000 | −0.08 | −800 | 30.00% | 20% | 25.00% | 32.50 | 3,250 |
| D | 5,000 | +0.004, set to 0 | 0 | 0% | 10% | 5.00% | 6.50 | 1,300 |

Zone D pays only because of the load-ratio half. The 13% is close to the real filing's 13.85% **[L]**.

**6. Published data.** PJM bills "Transmission Enhancement Charges". Project lists with revenue requirements sit in owners' filings, such as AEP's $45,487,327 of RTEP projects for 2026 and FirstEnergy South's 44-line summary **[P]** — [AEP summary](https://docs.aep.com/docs/requiredpostings/TariffFilings/2025/2026EastOpCoAnnualProjection/04%202026%20Projected%20AEP%20Summary%20v2.doc), [FE South H-11A](https://www.pjm.com/-/media/DotCom/markets-ops/trans-service/jan-to-dec/2025/south-fe-op-co/sfc-2025-atrr-summary-h-11a-pdf.pdf)

**7. Closest Turkish calculation.** None. The baseline shows one national PTF, with congestion visible only as code-1 instruction cost (`congestion-cost`) and residuals through zero balance. A Turkish equivalent of DFAX would be needed only if transmission investment were priced to beneficiaries, and nothing I read does that.

#### Code and output for this question **[L]**

```python
# Q2. Transmission charges
# A. NITS rate = ATRR / NSPL. Replicate three filed numbers.
print(f"SMECO {17_086_212/6015.50:,.2f} $/MW-yr (filed 2,840.36)")
print(f"FE South NITS {150_009_602/8937.6:,.2f} (filed 16,784.10); PTP {150_009_602/7677.0:,.2f} (filed 19,540.13); /12={150_009_602/7677.0/12:,.2f} (filed 1,628.34); /4160={150_009_602/7677.0/4160:.2f}; /8760={150_009_602/7677.0/8760:.2f}")
nits=138_848.55; atrr=3_292_129_176.97  # zone total, corrected 2026-12-28
print(f"AEP implied NSPL {atrr/nits:,.1f} MW")
print(f"AEP 500 MW LSE daily {500*nits/365:,.2f}; 30-day {30*500*nits/365:,.2f}; year {500*nits:,.0f}")
h=0.002; print(f"AEP household NSPL 2.0 kW: ${h*nits:,.2f}/yr ${h*nits/12:.2f}/mo {h*nits/(874*12)*100:.2f} c/kWh at 874 kWh/mo")
print(f"Sched 1A check SFC {1_670_803/50_298_413:.4f} $/MWh (filed 0.0332)")
# B. PJM capacity: PLC to dollars
fiveCP=[4.8,5.1,4.6,5.0,4.9]; avg=sum(fiveCP)/5; lf=1.03; edc=0.97
tick=avg*lf; plc=tick*edc
zsf,fpr,px=1.02,.917,329.17
ucap=plc*zsf*fpr; day=ucap*px
print(f"PLC avg5CP={avg:.3f} x loss={tick:.4f} x edc={plc:.4f} UCAP={ucap:.4f} $/day={day:,.2f} $/yr={day*365:,.0f} $/kW-PLC-yr={day*365/(plc*1000):.2f}")
hh=.0025; c=hh*zsf*fpr*px*365; print(f"Household 2.5 kW: ${c:.2f}/yr ${c/12:.2f}/mo {c/(874*12)*100:.2f} c/kWh; at 2024/25 28.92: ${hh*zsf*fpr*28.92*365:.2f}/yr")
print(f"Value of 1 MW cut in avg 5CP: ${1*lf*edc*zsf*fpr*px*365:,.0f}/yr")
# C. ERCOT 4CP, AEP Texas Rider TCRF eff 2026-09-29, Transmission Service
r=5.956038; L=50_000
for kw in (45_000,5_000):
    print(f"4CP avg {kw:,} kW: ${r*kw:,.0f}/mo ${12*r*kw:,.0f}/yr")
print(f"4CP avoided ${12*r*40_000:,.0f}/yr; rate as $/kW-yr {12*r:.2f}; per MWh at 100% LF on 45MW: ${12*r*45_000/(45*8760):.2f}")
t=5.4e9; print(f"ERCOT TCOS 5.4bn / assumed 75,000 MW = ${t/75_000_000:.2f}/kW-yr = ${t/75_000_000/12:.2f}/kW-mo")
# TCRF formula, illustrative
nwtr,bwtr,alloc,adj,bd=1160e6,300e6,.47309,2e6,12.0e9
tcrf=((nwtr-bwtr)*.5*alloc+adj)/bd
print(f"TCRF illustrative {(nwtr-bwtr)*.5*alloc+adj:,.0f} / {bd:,.0f} = {tcrf:.6f} $/kWh (filed residential 0.017194)")
# D. Same customer, four billing determinants (MW at each system peak of the month)
m=[70,68,66,72,80,92,95,96,90,78,70,72]  # Jan..Dec coincident load, illustrative
oneCP=max(m); fourCP=sum(m[5:9])/4; twelve=sum(m)/12
print(f"1CP={oneCP} 4CP={fourCP:.2f} 12CP={twelve:.2f}")
m2=m[:]; 
for i in (5,6,7,8): m2[i]=10
print(f"Curtail Jun-Sep: 1CP(if peak falls in Jul/Aug)={max(m2)} 4CP={sum(m2[5:9])/4:.2f} 12CP={sum(m2)/12:.2f}")
print(f"12CP vs 4CP change in Texas $: 4CP {12*r*1000*10:,.0f}/yr; 12CP {12*r*1000*sum(m2)/12:,.0f}/yr")
mb=max(100,95,sum(m)/12); print(f"Min billing demand contract 100, NCP 95: {mb} MW -> ${12*r*1000*mb:,.0f}/yr")
# E. PJM RTEP allocation, Manual 14B Attachment A logic
peak={'A':20000,'B':15000,'C':10000,'D':5000}
dfax={'A':.12,'B':.05,'C':-.08,'D':.004}
fw,rv=.70,.30
use={k:(0 if abs(v)<.01 else v*peak[k]) for k,v in dfax.items()}
F=sum(v for v in use.values() if v>0); Rv=-sum(v for v in use.values() if v<0)
dshare={k:(fw*v/F if v>0 else rv*(-v)/Rv if v<0 else 0) for k,v in use.items()}
lr={k:peak[k]/sum(peak.values()) for k in peak}
final={k:.5*lr[k]+.5*dshare[k] for k in peak}
ARR=1000e6*.13
for k in peak:
    print(f"RTEP {k}: use={use[k]:.0f} dfax%={dshare[k]:.2%} lr%={lr[k]:.2%} final%={final[k]:.2%} ${final[k]*ARR/1e6:.2f}M ${final[k]*ARR/peak[k]:,.0f}/MW-yr")
print(f"RTEP lower-voltage (100% DFAX) A share {dshare['A']:.2%}")
```

```text
SMECO 2,840.36 $/MW-yr (filed 2,840.36)
FE South NITS 16,784.10 (filed 16,784.10); PTP 19,540.13 (filed 19,540.13); /12=1,628.34 (filed 1,628.34); /4160=4.70; /8760=2.23
AEP implied NSPL 23,710.2 MW
AEP 500 MW LSE daily 190,203.49; 30-day 5,706,104.79; year 69,424,275
AEP household NSPL 2.0 kW: $277.70/yr $23.14/mo 2.65 c/kWh at 874 kWh/mo
Sched 1A check SFC 0.0332 $/MWh (filed 0.0332)
PLC avg5CP=4.880 x loss=5.0264 x edc=4.8756 UCAP=4.5604 $/day=1,501.13 $/yr=547,913 $/kW-PLC-yr=112.38
Household 2.5 kW: $280.95/yr $23.41/mo 2.68 c/kWh; at 2024/25 28.92: $24.68/yr
Value of 1 MW cut in avg 5CP: $112,277/yr
4CP avg 45,000 kW: $268,022/mo $3,216,261/yr
4CP avg 5,000 kW: $29,780/mo $357,362/yr
4CP avoided $2,858,898/yr; rate as $/kW-yr 71.47; per MWh at 100% LF on 45MW: $8.16
ERCOT TCOS 5.4bn / assumed 75,000 MW = $72.00/kW-yr = $6.00/kW-mo
TCRF illustrative 205,428,700 / 12,000,000,000 = 0.017119 $/kWh (filed residential 0.017194)
1CP=96 4CP=93.25 12CP=79.08
Curtail Jun-Sep: 1CP(if peak falls in Jul/Aug)=80 4CP=10.00 12CP=51.33
12CP vs 4CP change in Texas $: 4CP 714,725/yr; 12CP 3,668,919/yr
Min billing demand contract 100, NCP 95: 100 MW -> $7,147,246/yr
RTEP A: use=2400 dfax%=53.33% lr%=40.00% final%=46.67% $60.67M $3,033/MW-yr
RTEP B: use=750 dfax%=16.67% lr%=30.00% final%=23.33% $30.33M $2,022/MW-yr
RTEP C: use=-800 dfax%=30.00% lr%=20.00% final%=25.00% $32.50M $3,250/MW-yr
RTEP D: use=0 dfax%=0.00% lr%=10.00% final%=5.00% $6.50M $1,300/MW-yr
RTEP lower-voltage (100% DFAX) A share 53.33%
```

### Inferences
- **Peak-hour exposure is a financial product in the US.** A 1 MW change at the right hours is worth about $71,500 a year in ERCOT today and about $112,000 a year on the PJM capacity ticket. No Turkish consumer has that signal in anything I read. For Tideseed, a US data product would centre on predicting these hours, the same way eptr2's cost layer centres on KÜPST.
- **The 12CP proposal cuts the value of a four-interval strategy.** In my example the curtailing customer's bill goes up five-fold, and the large-load minimum removes the option entirely for new large loads.
- **The tariff's "1/2" exists because the wholesale rate is annual and the update is six-monthly.** A reader using annual billing determinants has to drop it.
- **The AEP zone rate moved 6.6% while its requirement moved 13.3%.** From [2025](https://www.pjm.com/-/media/DotCom/markets-ops/settlements/network-integration-trans-service-2025.pdf) to 2026 the rate went from $130,204.25 to $138,848.55 and the requirement from $2,905.9M to $3,292.1M. So the NSPL denominator rose 6.2%, or about 1,390 MW, by my arithmetic. Load growth is holding the rate down. Corrected 2026-12-28 from the operating companies' figures.

### Gaps
- **ERCOT final rule.** Adopted 2026-12-17 according to T&D World **[S]**; the adopted text was not read (update 2026-12-28). On 2026-11-01 I could not confirm adoption. The file name of the ERCOT-hosted copy says "adopted 9 July 2026", but the Texas Register text is a proposal with comments due 2026-08-11. That file returned 403.
- **Actual ERCOT 4CP values and intervals for 2026, and the current TCOS,** because `ercot.com` and `puc.texas.gov` returned 403.
- **MISO** Schedules 9, 26 and 26-A, **SPP** Schedule 11 and Highway/Byway, **NYISO** TSC and NTAC, **CAISO** Transmission Access Charge. I recall that CAISO's TAC is a per-MWh charge and that MISO's MVP usage rate is per MWh, but I could not confirm either, so I give no formula.
- FERC's pro forma OATT Section 34 wording: `ferc.gov` returned 403, and the Tacoma copy extracted as images only.
- PJM's definition of the final zonal net load price: I used the BRA clearing price, which is close but not identical.
- ISO-NE's current RNS rate in dollars.

## What is inside a retail bill, and how do net metering and net billing work?

### Takeaway
A bill is the same three layers everywhere: wires, supply, and riders. In a restructured state the wires layer is regulated and the supply layer is a competitive offer or default service. In a vertically integrated state one utility bills everything, and riders update fuel and special costs between rate cases. On real tariffs, AEP Texas delivery on 1,000 kWh is about $58 to $60, before any energy, and FPL's whole bill before taxes is $133.50. Net billing replaces volume netting with value netting: on my illustrative month a California-style bill goes from $58.88 to $253.30, and a battery optimized with a real solver recovers almost all of the lost daily value.

### Cited Findings

#### Calculation 9: restructured bill

**1. What it produces, who pays.** The monthly bill of a customer with a separate wires company. The customer pays the retailer or default supplier. In Texas the retail electric provider bills an all-in price and passes delivery through.

**2. Formula.**

$$Bill = F_{TDU} + E \sum_j w_j + E \times p_{supply} + Taxes, \qquad p_{supply} \approx \frac{(LMP \times LF + A + S)\times E + Cap + RPS}{E}$$

$F_{TDU}$ is fixed delivery charges in \$/month, $E$ monthly kWh, $w_j$ each volumetric delivery line in \$/kWh, $p_{supply}$ the supply price, $LMP$ energy price in \$/kWh, $LF$ losses, $A$ ancillaries, $S$ Schedule 1A type charges, $Cap$ the capacity charge in \$ for the month, $RPS$ the compliance cost in \$.

**3. Source.** AEP Texas Tariff for Electric Delivery Service. Residential: customer charge $1.27, metering charge $1.97, distribution system charge $0.032966/kWh **[P]**. Riders: TCRF $0.017194/kWh effective 2026-09-29; EECRF $0.001101 effective 2026-03-01; DCRF $0.003660; ADFIT credit $0.000070 **[P]** — [AEP Texas tariff, Sections 6.1.1.1.1, 6.1.1.4](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Sept_29_2026_RAR_ITR.pdf). National Grid Massachusetts residential Basic Service: fixed 17.185¢/kWh for 2026-08-01 to 2027-01-31; variable 16.204¢ in November, 18.477¢ in December, 20.086¢ in January **[P]** — [National Grid](https://www.nationalgridus.com/media/pdfs/billing-payments/electric-rates/ma/resitable.pdf)

**4. How it differs between markets.**

| Regime | Default supply | Wires | Who sets supply price |
|---|---|---|---|
| ERCOT competitive area | None; customer picks a retail provider. Provider of Last Resort is the fallback **[P]** — [16 TAC 25.43](https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-43), read 2026-12-28 | TDU tariff, passed through | Retail contract |
| Massachusetts | Basic Service, fixed or monthly variable | Distribution company | Published rate; procurement method not read |
| New Jersey | BGS auctions in a ladder | Distribution company | Auction [S, repo note] |
| California | Utility or community choice aggregator | Investor-owned utility | Commission, or the CCA board [S, repo note] |

**5. Worked examples.**

Texas, AEP Central, 1,000 kWh **[P rates, L arithmetic]**:

| Line | Calculation | $ |
|---|---|---:|
| Customer and metering | 1.27 + 1.97 | 3.24 |
| Distribution | 1,000 × 0.032966 | 32.97 |
| TCRF | 1,000 × 0.017194 | 17.19 |
| EECRF | 1,000 × 0.001101 | 1.10 |
| DCRF | 1,000 × 0.003660 | 3.66 |
| **Delivery I traced** | | **58.16** |

A broker lists all-in AEP Central at $3.24 plus 5.6898¢, or $60.14. So 0.1977¢/kWh sits in riders I did not read on 2026-11-01. Closed 2026-12-28: SRC 0.1217¢, ADFIT −0.0070¢ and Mobile TEEE 0.0830¢ sum to exactly 0.1977¢, and the TC-3 Refund has been zero since 2026-04-30 **[P]** — [AEP Texas tariff, 2026-11-06 edition](https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Nov_6-2026-TC3.pdf) **[S for the broker figure]** — [ElectricityPlans](https://www.electricityplans.com/texas/tdu-delivery-charges/). With an illustrative 9.5¢ energy price the bill is $153.16, or 15.32¢/kWh, and wires are 38%.

PJM stack, one household, illustrative energy and ancillaries, real 2026/27 final capacity values and AEP zone NITS, 874 kWh. Capacity and NITS corrected 2026-12-28:

| Line | Calculation | $/month | ¢/kWh |
|---|---:|---:|---:|
| Energy | 0.874 MWh × $45 × 1.05 losses | 41.30 | 4.73 |
| Capacity | Calculation 7, item 7 | 22.37 | 2.56 |
| Ancillaries | 0.874 × $2 | 1.75 | 0.20 |
| Schedule 1A | 0.874 × $0.0233 | 0.02 | 0.00 |
| RPS | 0.874 × $5.14 (Pennsylvania's figure, Calculation 19) | 4.49 | 0.51 |
| **Supply stack** | | **69.92** | **8.00** |
| Transmission, NITS | Calculation 5 | 23.14 | 2.65 |
| **With transmission** | | **93.06** | **10.65** |

Distribution, taxes, retail margin and hedging costs are not included. This is a build-up, not a real bill. It mixes a Pennsylvania RPS cost with AEP zone transmission to show the method.

**6. Published data.** EIA Form 861 for revenue and sales by provider; average 2025 bill 874 kWh at 17.23¢ **[S, repo note]**. State commission tariff books. Massachusetts posts Basic Service history in the file above.

**7. Closest Turkish calculation.** EPDK: "Elektrik enerjisi için nihai bedel; aktif enerji bedeli, dağıtım (şebeke) bedeli ve vergilerin toplamından oluşmaktadır", with Elektrik ve Havagazı Tüketim Vergisi and KDV as the taxes **[P]** — [EPDK SKTT FAQ](https://www.epdk.gov.tr/Detay/Icerik/16-38/son-kaynak-tedarik-tarifesi-sktt-sikca-sorulan-). The US "default service" maps onto Turkish **son kaynak tedariki**. For 2026 the limit is 4,000 kWh a year for households and 15,000 kWh for public and private services, other industry and lighting groups; above it, customers without a bilateral get a cost-reflective dynamic tariff **[P]**. Differences: a US default customer typically pays a procurement result fixed for months, while a high-consumption SKTT customer pays a price built from hourly market prices. US bills show capacity and transmission. A Turkish bill rolls transmission into the distribution line, and capacity cost goes through the transmission tariff.

#### Calculation 10: vertically integrated bill

**1. What it produces, who pays.** One utility's bundled bill. Base rates come from the rate case; "billing adjustments" are clauses that track specific costs.

**2. Formula.**

$$Bill = BC + \sum_{b}\left[E_b \times (p_b + \sum_k a_{k,b})\right] + Taxes$$

$BC$ is the base charge in \$/month, $E_b$ the kWh in block $b$, $p_b$ the base energy price, $a_{k,b}$ clause $k$'s factor in that block.

**3. Source.** FPL Sheet 8.201 and Sheet 8.030, effective 2026-01-01: base charge $10.52; 7.865¢ for the first 1,000 kWh, 8.865¢ beyond; fuel 2.893¢ and 3.893¢; conservation 0.148¢; capacity 0.052¢; environmental 0.345¢; storm protection 0.995¢; minimum bill $30.00 **[P]** — [FPL tariff, Section 8](https://www.fpl.com/content/dam/fplgp/us/en/rates/pdf/electric-tariff-section8.pdf)

**4. How it differs between markets.** Former Gulf Power customers also pay a Transition Rider, 0.421¢ for RS-1 in 2026, the final year of its five-year schedule **[P]**. Other integrated utilities use similar clause lists, and I read no others.

**5. Worked example [P rates, L arithmetic].**

| Line | 1,000 kWh | 1,200 kWh |
|---|---:|---:|
| Base charge | 10.52 | 10.52 |
| Base energy | 78.65 | 96.38 |
| Fuel | 28.93 | 36.72 |
| Conservation | 1.48 | 1.78 |
| Capacity | 0.52 | 0.62 |
| Environmental | 3.45 | 4.14 |
| Storm protection | 9.95 | 11.94 |
| **Before taxes and fees** | **$133.50** | **$162.10** |
| ¢/kWh | 13.350 | 13.508 |

Fuel plus base energy is about 81% of the 1,000 kWh bill. Note that the second block is 2¢ higher, an inclining block.

**6. Published data.** State commission clause dockets and the utility tariff book. EIA-861 for average revenue.

**7. Closest Turkish calculation.** The national tariff, which also bundles active energy and is revised by the regulator. What differs: FPL's clauses each have a public factor, so a reader can see fuel at 2.893¢ separately, and each clause reconciles to actual cost. Turkey's tariff is set centrally by group, with the support EPDK describes.

#### Calculation 11: net metering and net billing

**1. What it produces, who pays.** The rooftop customer's bill. Under net metering, exported kWh offset imported kWh at the retail rate. Under net billing they are paid an export value. Other customers bear the difference.

**2. Formula.**

$$Bill_{NEM} = p \times \max\left(\sum_t (imp_t - exp_t),\ 0\right) + F$$

$$Bill_{NBT} = \sum_t p_t\, imp_t - \sum_t e_t\, exp_t + F$$

$$\min_{imp,exp,ch,dis,soc} \sum_t (p_t\, imp_t - e_t\, exp_t)$$

$$\text{s.t. } imp_t - exp_t - ch_t + dis_t = L_t - PV_t, \quad soc_t = soc_{t-1} + \eta\, ch_t - \frac{dis_t}{\eta}, \quad 0 \le soc_t \le Cap, \quad 0 \le ch_t, dis_t \le Pow$$

$imp_t$, $exp_t$ are hourly kWh, $p_t$ the import price, $e_t$ the export price in \$/kWh, $F$ fixed charges, $L_t$ load, $PV_t$ solar output, $ch_t$, $dis_t$ battery charge and discharge, $soc_t$ state of charge in kWh, $\eta$ one-way efficiency, $Cap$ energy and $Pow$ power limits.

**3. Source.** California Court of Appeal, opinion of 2026-03-09 describing CPUC Decision 22-12-056: under the successor tariff, "imported and exported power under the successor tariff are calculated separately (i.e., 'no netting of consumption and production')", and customers are "billed for the difference between the value of the power imported and exported, rather than the difference in quantity". The calculator "calculates seven types of avoided costs: generation capacity, energy, transmission and distribution capacity, ancillary services, Renewables Portfolio Standard, greenhouse gas emissions, and high global warming potential gases". The tariff adopted a five-year "glide path" adder, higher for CARE, disadvantaged community and tribal customers **[P]** — [opinion copy hosted by a litigant](https://biologicaldiversity.org/programs/energy-justice/pdfs/Court-of-Appeal-Decision-on-Remand-Net-Energy-Metering.pdf). I could not open the decision or Schedule NBT themselves.

**4. How it differs between markets.** California is the leading net billing case. Installer-reported average export credits for 2025-26 applicants: PG&E 3.9¢, SCE 4.6¢, SDG&E 3.7¢/kWh, against bundled rates near 39¢ **[S, repo note]**. Other state rules were not read in this pass.

**5. Worked example, illustrative prices near those reported.** Monthly: 1,000 kWh generated, 700 imported, 550 exported, so 1,150 kWh used. $p$ = 39.25¢, $e$ = 3.9¢.

| Regime | Calculation | Bill |
|---|---|---:|
| No solar | 1,150 × 0.3925 | $451.38 |
| Net metering | 150 × 0.3925 | $58.88 |
| Net billing | 700 × 0.3925 − 550 × 0.039 | $253.30 |

Single illustrative sunny day, solved with HiGHS through `scipy.optimize.linprog`. Load 21.0 kWh, PV 28.4 kWh, 13.5 kWh and 5 kW battery, 95% one-way efficiency, cyclic state of charge. Import price 34¢ with 52¢ for hours 16 to 20. Export price 2¢ to 30¢.

| Case | Day bill | Import kWh | Export kWh |
|---|---:|---:|---:|
| No PV | $8.69 | 21.0 | 0 |
| PV, no battery | $5.40 | 13.5 | 20.9 |
| PV plus optimized battery | **$0.03** | 0.7 | 6.7 |

The solver cycles 12.8 kWh through the battery and saves $5.37 that day **[L]**. Battery cost is not included.

**6. Published data.** Utility tariff books and the CPUC's Avoided Cost Calculator, neither of which I could open. EIA-861's net metering tables exist, but I did not read them.

**7. Closest Turkish calculation.** YEKDEM's unlicensed lines from the baseline: $YEKBED_m = LÜYTOB - TELMT - \sum\sum(LÜNET \times PTF \times p)$. So Turkish unlicensed surplus is valued against PTF with a coefficient, which is closer to net billing than to classic net metering. What differs: the California export value is an hourly avoided-cost schedule locked for years, while PTF is an hourly market price. I could not read the current netting period in the Turkish unlicensed regulation.

#### Code and output for this question **[L]**

```python
import numpy as np
from scipy.optimize import linprog
# A. Restructured: AEP Texas Central residential, 1,000 kWh, tariff pages eff. 2026 (delivery only)
cust,meter=1.27,1.97
dist,tcrf,eecrf,dcrf=.032966,.017194,.001101,.003660
k=1000
wires=cust+meter+k*(dist+tcrf+eecrf+dcrf)
print(f"AEPTX fixed={cust+meter:.2f} var={dist+tcrf+eecrf+dcrf:.6f} $/kWh delivery@1000={wires:.2f}; broker all-in var .056898 => {3.24+56.898:.2f}; riders not read={(.056898-(dist+tcrf+eecrf+dcrf))*100:.4f} c/kWh")
en=.095; print(f"Texas illustrative energy 9.5c: bill={wires+k*en:.2f} avg={(wires+k*en)/k*100:.2f} c/kWh; wires share={wires/(wires+k*en):.1%}")
# B. PJM restructured stack per household month, 874 kWh, AEP zone, illustrative LMP
kwh=874; lmp=45.0; loss=1.05; anc=2.0
energy=kwh/1000*lmp*loss; capac=.0025*.961985*.9291*329.08*365/12; nits=.002*138848.55/12; sch1a=kwh/1000*.0233
rps=kwh/1000*5.14
print(f"PJM stack energy={energy:.2f} capacity={capac:.2f} NITS={nits:.2f} sch1A={sch1a:.2f} anc={kwh/1000*anc:.2f} RPS={rps:.2f}")
sup=energy+capac+sch1a+kwh/1000*anc+rps; print(f"Supply-side sum={sup:.2f} = {sup/kwh*100:.2f} c/kWh; with NITS {(sup+nits)/kwh*100:.2f}")
# C. Vertically integrated: FPL RS-1, sheets 8.201 and 8.030, 1,200 kWh
base=10.52
def fpl(k):
    k1=min(k,1000); k2=max(k-1000,0)
    energy=k1*.07865+k2*.08865
    fuel=k1*.02893+k2*.03893
    cons,cap,env,stp=k*.00148,k*.00052,k*.00345,k*.00995
    return dict(base=base,energy=energy,fuel=fuel,cons=cons,cap=cap,env=env,stp=stp)
for k in (1000,1200):
    d=fpl(k); t=sum(d.values())
    print(f"FPL {k} kWh", {a:round(b,2) for a,b in d.items()}, f"total={t:.2f} avg={t/k*100:.3f} c/kWh")
# D. NEM vs net billing, monthly
ret,exp=.3925,.039
gen,imp,xp=1000,700,550; use=imp+gen-xp
print(f"Monthly use={use} NEM net={imp-xp} ${ (imp-xp)*ret:.2f}; NBT ${imp*ret-xp*exp:.2f}; no PV ${use*ret:.2f}")
# E. One-day LP: battery under hourly import and export prices (illustrative)
H=24
load=np.array([.5,.4,.4,.4,.4,.6,.9,1.0,.7,.5,.5,.6,.6,.6,.7,.9,1.3,1.8,2.0,1.9,1.6,1.2,.9,.6])
pv=np.array([0,0,0,0,0,0,.2,.8,1.8,2.9,3.7,4.1,4.2,3.9,3.2,2.2,1.1,.3,0,0,0,0,0,0])
imp_p=np.array([.34]*16+[.52]*5+[.34]*3)
exp_p=np.array([.05,.05,.05,.05,.05,.05,.04,.03,.02,.02,.02,.02,.02,.02,.03,.05,.10,.20,.30,.25,.12,.07,.06,.05])
def bill_nobatt():
    n=load-pv; i=np.maximum(n,0); e=np.maximum(-n,0)
    return float(i@imp_p-e@exp_p),i.sum(),e.sum()
b0=bill_nobatt(); nem=float((load-pv)@imp_p)
print(f"PV only: bill ${b0[0]:.2f} import {b0[1]:.1f} export {b0[2]:.1f}; load {load.sum():.1f} pv {pv.sum():.1f}; hourly-NEM-at-retail ${nem:.2f}; no PV ${float(load@imp_p):.2f}")
cap,pw,eta=13.5,5.0,.95
# vars: imp(24) exp(24) ch(24) dis(24) soc(24)
n=5*H; I,X,C,D,S=0,H,2*H,3*H,4*H
c=np.zeros(n); c[I:I+H]=imp_p; c[X:X+H]=-exp_p
Aeq=[];beq=[]
for t in range(H):
    r=np.zeros(n); r[I+t]=1; r[X+t]=-1; r[C+t]=-1; r[D+t]=1; Aeq.append(r); beq.append(load[t]-pv[t])
    r=np.zeros(n); r[S+t]=1; r[C+t]=-eta; r[D+t]=1/eta
    if t>0: r[S+t-1]=-1
    else:   r[S+H-1]=-1          # cyclic day
    Aeq.append(r); beq.append(0)
bounds=[(0,None)]*(2*H)+[(0,pw)]*(2*H)+[(0,cap)]*H
res=linprog(c,A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=bounds,method='highs')
print(f"LP status={res.status} {res.message[:40]} bill ${res.fun:.2f} saves ${b0[0]-res.fun:.2f}/day; import {res.x[I:I+H].sum():.1f} export {res.x[X:X+H].sum():.1f}; throughput {res.x[D:D+H].sum():.1f}")
```

```text
AEPTX fixed=3.24 var=0.054921 $/kWh delivery@1000=58.16; broker all-in var .056898 => 60.14; riders not read=0.1977 c/kWh
Texas illustrative energy 9.5c: bill=153.16 avg=15.32 c/kWh; wires share=38.0%
PJM stack energy=41.30 capacity=22.37 NITS=23.14 sch1A=0.02 anc=1.75 RPS=4.49
Supply-side sum=69.92 = 8.00 c/kWh; with NITS 10.65
FPL 1000 kWh {'base': 10.52, 'energy': 78.65, 'fuel': 28.93, 'cons': 1.48, 'cap': 0.52, 'env': 3.45, 'stp': 9.95} total=133.50 avg=13.350 c/kWh
FPL 1200 kWh {'base': 10.52, 'energy': 96.38, 'fuel': 36.72, 'cons': 1.78, 'cap': 0.62, 'env': 4.14, 'stp': 11.94} total=162.10 avg=13.508 c/kWh
Monthly use=1150 NEM net=150 $58.88; NBT $253.30; no PV $451.38
PV only: bill $5.40 import 13.5 export 20.9; load 21.0 pv 28.4; hourly-NEM-at-retail $-1.22; no PV $8.69
LP status=0 Optimization terminated successfully. (H bill $0.03 saves $5.37/day; import 0.7 export 6.7; throughput 12.8
```

### Inferences
- **A US bill is itemized enough to rebuild from tariffs.** The Texas and Florida examples above are the shape of a calculator: inputs are public, and only taxes and a few riders were left out. This is the retail analogue of eptr2's cost layer.
- **Net billing makes the customer an hourly price-taker, as with the Turkish imbalance logic,** but the export price is administered. The optimal battery behaviour is the same arbitrage a Turkish storage plant runs on PTF spreads.
- **Volumetric recovery of fixed costs is what makes net metering expensive.** About 35¢ of the 39¢ a California customer avoids by self-consuming is not avoided cost, if the 3.9¢ export value is right.

### Gaps
- Massachusetts delivery rates, PECO, PPL, ComEd and PSE&G tariffs: blocked or not found. I give no real restructured all-in bill outside Texas.
- Florida gross receipts and franchise taxes are not in the sheets I read, so the FPL totals stop before taxes. Texas sales tax and the PUC assessment are also excluded.
- AEP Texas riders: closed 2026-12-28, see Calculation 9. NDC, 0.0186¢, is billed only in June.
- California's actual hourly export rates, the current ACC vintage, and the glide path amounts.
- Turkish tariff numbers by group, and the SKTT margin formula. EPDK's fatura module exists at a scripted URL I did not attempt.

## How do the federal tax credits work after the 2025 budget law, and how is LCOE computed with and without them?

### Takeaway
Public Law 119-21 of 2025-07-04 keeps the structure of 45Y and 48E but ends them for wind and solar that start construction after 2026-07-04 and are placed in service after 2027, and adds foreign-entity tests for nearly everything. Other technologies keep credits for projects starting through 2033. For 2026 the 45Y rate is 3.1¢/kWh and 48E is 30%. LCOE either uses a closed-form fixed charge rate or solves a cash flow for a target IRR. I reproduced Lazard's published $36.7/MWh wind case at $36.69 with a root-finder. The headline finding is sensitivity: the same PTC takes that wind case to about zero at a 40% tax rate and to $9.50 at 25.7%, so a subsidized LCOE tells you as much about the assumed tax rate as about the project.

### Cited Findings

#### Calculation 12: Section 45Y production credit

**1. What it produces, who pays.** A federal income tax credit per kWh for 10 years from placed-in-service. Taxpayers generally fund it through forgone revenue. The owner, or a buyer under Section 6418, receives it.

**2. Formula.**

$$Credit_y = kWh_y \times A_y \times (1 + 0.10\,EC + 0.10\,DC) \times \phi, \qquad f_y = \frac{GDPD_{y-1}}{GDPD_{1992}}$$

$$A^{base}_y = \text{round}_{0.05}(0.3\,f_y), \qquad A^{alt}_y = \text{round}_{0.1}(1.5\,f_y)$$

$kWh_y$ is electricity produced and sold, or for an independently metered facility sold, consumed or stored; $A_y$ the applicable amount in ¢/kWh; $EC$ and $DC$ are 0 or 1 for energy community and domestic content; $\phi$ the phase-out percentage; $f_y$ the inflation factor; $GDPD$ the GDP implicit price deflator. The alternative amount applies to facilities under 1 MW AC, or meeting wage and apprenticeship rules, or starting before the 60-day date.

**3. Source.** 26 USC 45Y as amended, and the 2026 notice: factor 128.986 / 62.707 = 2.0570, base 0.6¢, alternative 3.1¢ **[P]** — [91 FR 56942, 2026-09-04](https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf), [26 USC 45Y](https://www.law.cornell.edu/uscode/text/26/45Y). One sentence of that notice says "calendar year 2025"; the numbers and later text make clear 2026 is meant.

**4. How it differs: termination and phase-out.**
- Wind and solar: "This section shall not apply with respect to any applicable facility placed in service after December 31, 2027", for facilities whose construction begins "after the date which is 12 months after the date of enactment" **[P]** — [P.L. 119-21 Sections 70512, 70513](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm)
- A wind or solar project starting by 2026-07-04 can use the four-calendar-year continuity safe harbor. Physical work is "the sole method" outside the 1.5 MW exception **[P]** — [Notice 2025-42 Sections 3.01, 4.04](https://www.irs.gov/pub/irs-drop/n-25-42.pdf)
- Other technologies: the "applicable year" is 2032. Construction starting in 2033 gets 100%, 2034 gets 75%, 2035 gets 50%, later 0% **[P]** — [26 USC 45Y(d)](https://www.law.cornell.edu/uscode/text/26/45Y)

**5. Worked example [P rate, illustrative plant].**
1. 0.3 × 2.0570 = 0.6171, rounds to 0.60¢. 1.5 × 2.0570 = 3.0855, rounds to 3.1¢.
2. 300 MW wind at 40%: 300,000 kW × 0.40 × 8,760 = 1,051,200 MWh.
3. Credit: 1,051,200 MWh × $31 = **$32.59M a year**.
4. With energy community and domestic content: 3.1 × 1.2 = 3.72¢, **$39.10M a year**. The domestic bonus is computed without the energy community bonus, so the two add.

**6. Published data.** IRS notice each year in the Federal Register. Energy community lists: [Notice 2026-39](https://www.irs.gov/pub/irs-drop/n-26-39.pdf) **[P]**. Facility-level credits are not public.

**7. Closest Turkish calculation.** YEKDEM's licensed plant formula from the baseline: $YEKBED_i = \sum\sum\sum(UEVM \times y \times [YEKF - (PTF \times j)])$. What differs: 45Y is a fixed one-way adder, paid by the Treasury through tax liability, on top of the market price. YEKDEM is a two-way difference settled against PTF, which can be negative, and paid by suppliers and so by consumers. A 45Y plant keeps the upside; a YEKDEM plant pays back when PTF × j is above YEKF.

#### Calculation 13: Section 48E investment credit and depreciation

**1. What it produces, who pays.** A one-time credit on qualified investment at placed-in-service.

**2. Formula.**

$$ITC = B \times (r + b_{EC} + b_{DC} + b_{LI}), \qquad DepBasis = B \times \left(1 - \frac{r+b}{2}\right)$$

$B$ is qualified investment in \$, $r$ is 6% or 30%, $b_{EC}$ and $b_{DC}$ are 2 or 10 points, $b_{LI}$ the low-income increase.

**3. Source.** [26 USC 48E](https://www.law.cornell.edu/uscode/text/26/48E) **[P]** for 6%, 30% and the 2 or 10 point energy community increase. The 50% basis reduction appears in ATB's factor below **[P]**. Storage: 48E(e)(4)(C) says the termination "shall not apply with respect to any energy storage technology which is placed in service at any applicable facility" **[P]** — [P.L. 119-21 Section 70513](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm)

**Depreciation.** Section 70509 struck subclause (I) of Section 168(e)(3)(B)(vi), for construction beginning after 2024 **[P]**. The Code as published still lists "any qualified facility (as defined in section 45Y(b)(1)(A)), any qualified property ... or any energy storage technology" as 5-year property in clause (viii) **[P]** — [26 USC 168(e)(3)(B)](https://www.law.cornell.edu/uscode/text/26/168). So my reading is that the repeal removed the old Section 48 energy property route, and 45Y and 48E property stays 5-year. The earlier repo note left this open. Lazard's 2026 model also uses 5-year MACRS **[P]**. This is a reading of the text, not tax advice. Section 168(k)(10) lets a taxpayer elect 40% or 60% in place of "100 percent" for the first taxable year ending after 2025-01-19, which shows 100% is now the base bonus rate **[P]**.

**4. How it differs.** Domestic content thresholds step up by construction date; the first step is 40%, or 20% for offshore wind, for starts before 2025-06-16 **[P]** — [26 USC 48E(a)(3)(B)](https://www.law.cornell.edu/uscode/text/26/48E). OBBBA adds a 100% recapture rule for certain payments to specified foreign entities within 10 years **[S, repo note]**.

**5. Worked example, illustrative, $130M project.**

| Rate | Credit $M | Depreciable basis $M | Sold at 92¢ $M |
|---|---:|---:|---:|
| 6% | 7.80 | 126.10 | 7.18 |
| 30% | 39.00 | 110.50 | 35.88 |
| 40% | 52.00 | 104.00 | 47.84 |
| 50% | 65.00 | 97.50 | 59.80 |

**6. Published data.** None at project level. Crux publishes transfer market data, below.

**7. Closest Turkish calculation.** None for capital grants in the baseline. YEKDEM's local content amounts (Art. 18(3), (4)) are the nearest analogue of a domestic content bonus. What differs: the Turkish amount pays per kWh, and the US bonus changes the credit rate.

#### Calculation 14: Section 45X manufacturing credit

**1. What it produces, who pays.** A credit per unit produced and sold.

**2. Formula.**

$$45X = Q \times u \times \phi_y$$

$Q$ is units, $u$ the unit rate, $\phi_y$ 100% through 2029, 75% in 2030, 50% in 2031, 25% in 2032, 0% after.

| Component | Rate | Component | Rate |
|---|---|---|---|
| PV cell | 4¢/Wdc | Polysilicon | $3/kg |
| PV module | 7¢/Wdc | Wafer | $12/m² |
| Battery cell | $35/kWh | Battery module | $10/kWh, or $45 without cells |
| Inverter, central | 0.25¢/Wac | Inverter, utility | 1.5¢/Wac |
| Inverter, commercial | 2¢/Wac | Inverter, residential | 6.5¢/Wac |
| Microinverter | 11¢/Wac | Torque tube | 87¢/kg |
| Structural fastener | $2.28/kg | Backsheet | 40¢/m² |
| Critical minerals | 10% of cost | Metallurgical coal | 2.5% of cost |

**3. Source.** [26 USC 45X(b)](https://www.law.cornell.edu/uscode/text/26/45X) **[P]**. Changes: wind components end after 2027; critical minerals phase down 2031 to 2033; metallurgical coal added and ends after 2029; integrated components need 65% US direct material cost for taxable years after 2026 **[P]** — [P.L. 119-21 Section 70514](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm)

**4. How it differs.** Federal, so no market difference. The foreign-entity test applies; solar component thresholds are 50% in 2026 rising to 85% after 2029 **[P]** — [26 USC 7701(a)(52)](https://www.law.cornell.edu/uscode/text/26/7701)

**5. Worked example, illustrative.** 1 GW module line: 1e9 W × $0.07 = **$70M**. Cell line: **$40M**. A 10 GWh battery plant making cells and modules: 10e6 kWh × $45 = **$450M**, $337.5M in 2030, $112.5M in 2032.

**6. Published data.** None by plant. Company filings only.

**7. Closest Turkish calculation.** The local content additions in YEKDEM again. What differs: 45X pays the factory, while the Turkish rule pays the generator that buys local.

#### Calculation 15: foreign-entity test and transferability

**1. What it produces, who pays.** A pass or fail on the credit, and a cash price for it.

**2. Formula.**

$$MACR = \frac{TDC - PFE_{TDC}}{TDC} \ge \tau_y, \qquad Cash = Credit \times \pi$$

$TDC$ is total direct costs of manufactured products and components, $PFE_{TDC}$ the part from prohibited foreign entities, $\tau_y$ the threshold, $\pi$ the sale price per dollar of credit.

| Threshold by construction start | 2026 | 2027 | 2028 | 2029 | After |
|---|---:|---:|---:|---:|---:|
| Qualified facility | 40% | 45% | 50% | 55% | 60% |
| Energy storage | 55% | 60% | 65% | 70% | 75% |

**3. Source.** Notice 2026-15, Section 3.01: the taxpayer subtracts "the sum of all PFE Direct Costs (PFE Total Direct Costs) from the sum of all Direct Costs (Total Direct Costs) and then" divides by Total Direct Costs, and calculates "a separate Clean Electricity MACR for each qualified facility or EST" **[P]** — [Notice 2026-15](https://www.irs.gov/pub/irs-drop/n-26-15.pdf). Thresholds **[P]** — [26 USC 7701(a)(52)](https://www.law.cornell.edu/uscode/text/26/7701)

Transfer **[P]** — [26 USC 6418](https://www.law.cornell.edu/uscode/text/26/6418): consideration "shall be required to be paid in cash", "shall not be includible in gross income of the eligible taxpayer", and for the buyer "shall not be deductible". "No election may be made ... by a transferee taxpayer with respect to any portion of an eligible credit which has been previously transferred". After OBBBA a taxpayer may not transfer certain credits to a specified foreign entity. 45X, 45Y and others are listed eligible credits.

**4. How it differs.** Pricing: about 91 to 93¢ on the dollar **[S, repo note]**. Crux reports premiums of $0.015 for non-PFE ITCs and $0.020 for non-PFE PTCs, and about $4bn of PFE-exposed credits closed in H1 2026, about 20% of the market **[S]** — [Crux, H2 2026](https://www.cruxclimate.com/blog/tax-credit-investors-need-to-know-in-h2-2026)

**5. Worked example, illustrative.** Total direct costs $100M, $55M from a prohibited foreign entity. MACR = 45%. A generator starting in 2026 passes at 40%, and storage starting in 2026 fails at 55%. On the $39M ITC from Calculation 13, a sale at 92¢ yields **$35.88M** tax-free. The buyer's $3.12M discount is its return for taking tax risk.

**6. Published data.** Crux market reports, secondary. No public transaction tape.

**7. Closest Turkish calculation.** None. A YEKDEM entitlement is not sold as an instrument. The nearest idea is a PPA at a discount to PTF.

#### Calculation 16: LCOE with and without credits

**1. What it produces, who pays.** A constant price per MWh that recovers all cost at the required return. Nobody pays it. It is a comparison metric, and the wedge between subsidized and unsubsidized LCOE shows who funds what.

**2. Formula, closed form (ATB).**

$$LCOE = \frac{FCR \times CAPEX + FOM}{CF \times 8760} + VOM + FUEL - PTC$$

$$FCR = CRF \times ProFinFactor, \qquad CRF = \frac{WACC}{1 - (1+WACC)^{-t}}$$

$$ProFinFactor = \frac{1 - TR \times PVD \times (1 - ITC/2) - ITC}{1 - TR}, \qquad PVD = \sum_y \frac{FD_y}{[(1+WACC)(1+i)]^{y}}$$

$$PTC = \frac{PTC_{full}}{1 - TR} \times \frac{CRF}{CRF_{10yrs}}$$

$CAPEX$ in \$/kW, $FOM$ in \$/kW-yr, $CF$ capacity factor, $VOM$, $FUEL$ in \$/MWh with a 1,000 unit conversion, $TR$ tax rate, $FD_y$ the depreciation fraction in year $y$, $i$ inflation, $t$ life in years, $ITC$ the credit fraction, $PTC_{full}$ in \$/MWh.

**Formula, cash flow (Lazard).** Find $P$ such that

$$\sum_{y=1}^{T}\frac{EBITDA_y(P) - DS_y - t\,(EBITDA_y(P) - Dep_y - Int_y) + Cr_y}{(1+k_e)^{y-0.5}} = E_0$$

where $EBITDA_y(P) = Gen \times P - OM_y$, $DS_y$ is level debt service, $Int_y$ interest, $Dep_y$ tax depreciation, $Cr_y$ tax credits, $E_0$ equity invested, $k_e$ the cost of equity. $t$ is the tax rate. Half-year discounting is Lazard's stated convention.

**3. Source.** ATB equations **[P]** — [NLR ATB 2024](https://atb.nlr.gov/electricity/2024/equations_&_variables). Lazard's 2026 LCOE+ report, LCOE version 19.0, page 25: "solving for the $/MWh value that results in a levered IRR equal to the assumed cost of equity", with 60% debt at 8%, 40% equity at 12%, 30 years, 5-year MACRS, 40% tax, half-year convention **[P]** — [Lazard LCOE+](https://www.lazard.com/media/kcfconhf/lazards-lcoeplus_vf.pdf)

**4. How it differs.** ATB is pre-tax, real and closed-form. Lazard is nominal, cash-flow and levered. Lazard's subsidized cases also assume tax equity in the capital structure, so they are not simply my model with a credit added. By my reading of chart text on its page 8, low ends are solar $40, with ITC $27, with PTC $16; onshore wind $37, with PTC $11 **[P for numbers, my reading for pairing]**.

**5. Worked example A, Lazard's onshore wind low case, recomputed.** 300 MW, 55% capacity factor, $1,900/kW, $24.5/kW-yr rising 2.25%, 60% debt at 8%, 40% equity at 12%, 40% tax, 30 years, 5-year MACRS.
1. Capex $570M, debt $342M, equity $228M, annual generation 1,445,400 MWh, debt service $30.4M.
2. `brentq` on the equity NPV gives **$36.69/MWh**, against Lazard's printed $36.7 **[L]**.
3. Equity flows at $36.7 **[L]**: −228.0, 53.6, 80.7, 51.4, 33.6, 33.4 ... −6.1 in year 30. Lazard shows −228.0, 53.7, 81.0, 51.5, 33.7, 33.5 ... −6.2. IRR at $36.7 is 12.01%.

| Case, my model | Tax 40% | Tax 25.7% |
|---|---:|---:|
| No credit | 36.69 | 40.97 |
| PTC $31, 10 years, rising 2% | −2.28 | 9.50 |
| ITC 30% | 18.45 | 25.19 |

At 40%: flat PTC $0.45; ITC 40% $12.37; PTC sold at 92¢ $0.84; ITC 30% sold at 92¢ about $19.91, with a simplified basis effect **[L]**.

**Worked example B, ATB closed form, illustrative utility solar.** $1,300/kW, construction finance factor 1.03, 25% capacity factor, $20/kW-yr, nominal WACC 7.7%, inflation 2.5%, tax 25.7%, 30 years, 5-year MACRS.
1. Real WACC = 1.077/1.025 − 1 = 5.07%. $CRF$ = 0.0656. $CRF_{10}$ = 0.1300.
2. $PVD$ = 0.8173. $ProFinFactor$ = (1 − 0.257 × 0.8173) / 0.743 = 1.0632. $FCR$ = 0.0697.
3. $LCOE$ = (0.0697 × 1,339 + 20) / (0.25 × 8.76) = **$51.77/MWh**.

| Case | LCOE $/MWh |
|---|---:|
| No credit, 5-year MACRS | 51.77 |
| ITC 30% | 37.28 |
| ITC 40% | 32.45 |
| PTC $31 | 30.71 |
| ITC 30%, sold at 92¢ | 38.44 |
| No credit, 15-year straight line | 55.05 |

**6. Published data.** ATB (NREL, now NLR, per its domain) and Lazard annually. LBNL reports for empirical PPA prices were not read here.

**7. Closest Turkish calculation.** There is no published LCOE step in the baseline. A YEKDEM price (YEKF) plays the part of a target price, and the capacity mechanism's TMB is a fixed plus variable cost. What differs: the US credit reduces LCOE through tax, and tax rate assumptions move it a lot; a Turkish feed-in price is a direct price. Also, US plants can offer negative: the floor is $VOM - REC - PTC/(1-t)$. At 21% tax and $31 PTC that is −$39.24/MWh, or −$40.24 with $4 VOM and a $5 REC **[L, illustrative]**. PTF's floor of 0 means a Turkish plant cannot express this.

#### Code and output for this question **[L]**

```python
import numpy as np
from scipy.optimize import brentq
# A. 45Y inflation arithmetic (91 FR 56942)
f=round(128.986/62.707,4); print(f"factor {128.986/62.707:.5f} -> {f}")
b=.3*f; a=1.5*f; print(f"base {b:.4f}->{round(b/.05)*.05:.2f} alt {a:.4f}->{round(a/.1)*.1:.1f}")
amt=3.1; mwh=300e3*.40*8760/1000
print(f"Wind 300MW 40% = {mwh:,.0f} MWh; PTC ${mwh*amt*10/1e6:,.2f}M/yr; +EC {amt*1.1:.2f}c; +DC {amt*1.2:.2f}c ${mwh*amt*12/1e6:,.2f}M")
# B. 48E
basis=130e6
for rate in (.06,.30,.40,.50):
    itc=basis*rate; dep=basis-.5*itc
    print(f"ITC {rate:.0%}: credit ${itc/1e6:.2f}M depr. basis ${dep/1e6:.2f}M sale at .92 ${itc*.92/1e6:.2f}M")
# C. 45X
print(f"45X 1 GW module ${.07*1e9/1e6:.0f}M; cell ${.04*1e9/1e6:.0f}M; 10 GWh battery cell+module ${(35+10)*10e6/1e6:.0f}M; 2030 at 75% ${(35+10)*10e6*.75/1e6:.1f}M; 2032 25% ${(35+10)*10e6*.25/1e6:.1f}M")
# D. MACR
tdc,pfe=100,55; macr=(tdc-pfe)/tdc; print(f"MACR {macr:.0%}: generation 2026 needs 40 pass={macr>=.40}; storage 55 pass={macr>=.55}")
# E. Lazard v19 onshore wind low-case replication
macrs=[.2,.32,.192,.1152,.1152,.0576]
def eq_cf(P,tax,life=30,mw=300,cf=.55,capex=1900,fom=24.5,esc=.0225,dfrac=.6,kd=.08,ptc=None,ptc_yrs=10,ptc_esc=.02,itc=0.0,hours=8760):
    cap=mw*capex/1000.  # $M
    D=cap*dfrac; Eq=cap-D
    gen=mw*cf*hours/1000. # 000 MWh
    pmt=D*kd/(1-(1+kd)**-life)
    flows=[-Eq]; bal=D
    dep_b=cap*(1-.5*itc)
    for y in range(1,life+1):
        rev=gen*P/1000.
        om=mw*fom/1000.*(1+esc)**(y-1)
        ebitda=rev-om
        inte=bal*kd; prin=pmt-inte; bal-=prin
        dep=dep_b*macrs[y-1] if y<=6 else 0.
        ti=ebitda-dep-inte
        tx=-ti*tax
        cr=0.
        if ptc is not None and y<=ptc_yrs: cr=gen*ptc*(1+ptc_esc)**(y-1)/1000.
        if itc and y==1: cr+=cap*itc
        flows.append(ebitda-pmt+tx+cr)
    return np.array(flows)
def npv(fl,r,half=True):
    t=np.arange(len(fl),dtype=float)
    if half: t[1:]-=.5
    return float((fl/(1+r)**t).sum())
def solve(ke=.12,half=True,**kw):
    tax=kw.pop('tax',.40)
    return brentq(lambda P:npv(eq_cf(P,tax,**kw),ke,half),-200,500)
for tax in (.40,.402):
    for half in (True,False):
        print(f"Lazard wind tax={tax} half={half}: P={solve(tax=tax,half=half):.2f}")
fl=eq_cf(36.7,.40)
print("Year1..5 equity flows at 36.7:",np.round(fl[:6],1), "yr30",round(fl[30],1))
print(f"IRR check at 36.7: {brentq(lambda r:npv(fl,r),.0,.5):.3%}")
TAX=.40
un=solve(tax=TAX)
print(f"Unsub {un:.2f}; PTC 31 $/MWh 10y flat {solve(tax=TAX,ptc=31,ptc_esc=0):.2f}; PTC esc2% {solve(tax=TAX,ptc=31):.2f}; PTC+adder 34 esc {solve(tax=TAX,ptc=34):.2f}; ITC30 {solve(tax=TAX,itc=.30):.2f}; ITC40 {solve(tax=TAX,itc=.40):.2f}")
# transfer haircut at 92 cents
print(f"PTC sold at .92 (esc2%): {solve(tax=TAX,ptc=31*.92):.2f}; ITC30 sold .92: {solve(tax=TAX,itc=.276):.2f} (basis effect approx)")
TAX2=.257
print(f"tax 25.7%: unsub {solve(tax=TAX2):.2f} PTC esc {solve(tax=TAX2,ptc=31):.2f} ITC30 {solve(tax=TAX2,itc=.30):.2f}")
# F. ATB closed form, utility PV illustrative
def atb(occ=1300,cff=1.03,cf=.25,fom=20,vom=0,fuel=0,wacc_nom=.077,i=.025,tr=.257,life=30,itc=0.,ptc=0.,sched=macrs):
    w=(1+wacc_nom)/(1+i)-1
    crf=w/(1-(1+w)**-life); crf10=w/(1-(1+w)**-10)
    pvd=sum(fd/((1+w)*(1+i))**(y+1) for y,fd in enumerate(sched))
    pff=(1-tr*pvd*(1-itc/2)-itc)/(1-tr)
    fcr=crf*pff; capex=cff*occ
    pt=ptc/(1-tr)*crf/crf10
    l=(fcr*capex+fom)/(cf*8.76)+vom+fuel-pt
    return dict(w=w,crf=crf,crf10=crf10,pvd=pvd,pff=pff,fcr=fcr,capex=capex,ptc_lev=pt,lcoe=l)
b=atb(); print({k:round(v,4) for k,v in b.items()})
print(f"ATB ITC30 {atb(itc=.30)['lcoe']:.2f} ITC40 {atb(itc=.40)['lcoe']:.2f} PTC31 {atb(ptc=31)['lcoe']:.2f} ITC30@.92 {atb(itc=.276)['lcoe']:.2f}")
sl15=[1/15]*15
print(f"ATB no credit, 15y SL instead of 5y MACRS: {atb(sched=sl15)['lcoe']:.2f}")
# Negative bid floor implied by PTC
for t in (.21,.257,.40): print(f"Offer floor at tax {t}: -{31/(1-t):.2f} $/MWh")
```

```text
factor 2.05696 -> 2.057
base 0.6171->0.60 alt 3.0855->3.1
Wind 300MW 40% = 1,051,200 MWh; PTC $32.59M/yr; +EC 3.41c; +DC 3.72c $39.10M
ITC 6%: credit $7.80M depr. basis $126.10M sale at .92 $7.18M
ITC 30%: credit $39.00M depr. basis $110.50M sale at .92 $35.88M
ITC 40%: credit $52.00M depr. basis $104.00M sale at .92 $47.84M
ITC 50%: credit $65.00M depr. basis $97.50M sale at .92 $59.80M
45X 1 GW module $70M; cell $40M; 10 GWh battery cell+module $450M; 2030 at 75% $337.5M; 2032 25% $112.5M
MACR 45%: generation 2026 needs 40 pass=True; storage 55 pass=False
Lazard wind tax=0.4 half=True: P=36.69
Lazard wind tax=0.4 half=False: P=38.49
Lazard wind tax=0.402 half=True: P=36.62
Lazard wind tax=0.402 half=False: P=38.42
Year1..5 equity flows at 36.7: [-228.    53.6   80.7   51.4   33.6   33.4] yr30 -6.1
IRR check at 36.7: 12.012%
Unsub 36.69; PTC 31 $/MWh 10y flat 0.45; PTC esc2% -2.28; PTC+adder 34 esc -6.05; ITC30 18.45; ITC40 12.37
PTC sold at .92 (esc2%): 0.84; ITC30 sold .92: 19.91 (basis effect approx)
tax 25.7%: unsub 40.97 PTC esc 9.50 ITC30 25.19
{'w': 0.0507, 'crf': 0.0656, 'crf10': 0.13, 'pvd': 0.8173, 'pff': 1.0632, 'fcr': 0.0697, 'capex': 1339.0, 'ptc_lev': 0.0, 'lcoe': 51.7726}
ATB ITC30 37.28 ITC40 32.45 PTC31 30.71 ITC30@.92 38.44
ATB no credit, 15y SL instead of 5y MACRS: 55.05
Offer floor at tax 0.21: -39.24 $/MWh
Offer floor at tax 0.257: -41.72 $/MWh
Offer floor at tax 0.4: -51.67 $/MWh
```

### Inferences
- **The July 2026 line converted a tax question into a construction-evidence question.** Projects that started by 2026-07-04 need four years of continuity evidence, so the market for safe-harbored equipment and documentation becomes a data subject of its own.
- **A subsidized LCOE needs the tax rate printed beside it.** The PTC is worth PTC/(1−t) pre-tax. Going from 25.7% to 40% moves the wind case by about $12/MWh in my model.
- **The lost credit raises solar LCOE by about 39% on ATB's math** (37.28 to 51.77), or about $14.50/MWh. Whether that reaches bills depends on the market's marginal price, not on LCOE.
- **Transfer haircut is small against the credit.** Selling at 92¢ costs about $1.16/MWh in the ATB example.

### Gaps
- **Direct pay (Section 6417)** rules and volumes.
- **Section 48E low-income bonus and full domestic content ladder.** I read the start of the ladder only.
- **Remaining PFE guidance.** Notice 2026-15 is interim. Effective control and FIE guidance were outstanding per the earlier repo note, with a statutory date of 2026-12-31 for tables.
- **Lazard's subsidized cash flows.** I did not reproduce its $11 wind figure. My model has no tax equity tier.
- **PJM or ERCOT evidence of negative offers tied to PTC value.** The floor formula is my derivation.
- **Section 45 PTC for 2026** for older facilities: not read.

## How do RECs, RPS, RGGI, California cap-and-invest, LCFS and RINs enter power and fuel prices?

### Takeaway
Each instrument adds a cost in the same way: emissions rate or obligation share times an instrument price. On current prices a gas combined cycle carries $15.37/MWh in RGGI and $12.03/MWh in California, unspecified imports into California carry $14.18/MWh, Pennsylvania's RPS costs $5.14/MWh of retail sales, LCFS adds about 25¢ a gallon to CARBOB and 28¢ to diesel, and RINs add about 34¢ a gallon plus the cellulosic line. The price paid and the climate benefit are separate questions: these are arithmetic on published numbers, and they say nothing about whether the cost is fully passed through.

### Cited Findings

#### Calculation 17: emissions rate × allowance price, RGGI

**1. What it produces, who pays.** A cost in a fossil generator's offer. Sources hold one allowance per short ton of CO2 over a three-year control period. Load pays through the market price; states receive auction revenue.

**2. Formula.**

$$E = \frac{HR \times EF_{lb}}{2000}, \qquad Adder = E \times A, \qquad Offer = HR \times F + Adder + VOM, \qquad \Delta LMP \approx m \times E_{marg} \times A$$

$E$ is short tons per MWh, $HR$ heat rate in MMBtu/MWh, $EF_{lb}$ the fuel's lb CO2/MMBtu, $A$ the allowance price in \$/short ton, $F$ fuel price in \$/MMBtu, $VOM$ in \$/MWh, $m$ the share of hours gas is marginal, $E_{marg}$ the marginal unit's rate. The last line is an approximation of mine.

**3. Source.** RGGI program page: "A CO2 allowance represents a limited authorization to emit one short ton"; sources of 25 MW or more; 2026 cap 90,012,784 allowances; CCR trigger $18.22 and ECR trigger $8.41, both rising 7% a year **[P]** — [RGGI Elements](https://www.rggi.org/program-overview-and-design/elements). EIA factors: natural gas 116.65 lb/MMBtu (52.91 kg), bituminous coal 205.57 lb/MMBtu **[P]** — [EIA](https://www.eia.gov/environment/emissions/co2_vol_mass.php)

Prices **[P]** — [RGGI prices](https://www.rggi.org/auctions/auction-results/prices-volumes):

| Auction | Date | Clearing price | Sold | Proceeds |
|---|---|---:|---:|---:|
| 73 | 2026-09-09 | $37.65 | 28,537,847 | $1,074.4M |
| 72 | 2026-06-03 | $35.00 | 18,349,699 | $642.2M |
| 71 | 2026-03-11 | $24.99 | 26,088,154 | $651.9M |
| 70 | 2025-12-03 | $26.73 | 15,230,235 | $407.1M |
| 67 | 2025-03-12 | $19.76 | 23,527,000 | $464.9M |

**4. How it differs.** Virginia resumed RGGI on 2026-07-01 **[P]** — [Auction 73 release](https://www.rggi.org/sites/default/files/Uploads/Auction-Materials/73/PR091126_Auction73.pdf). Pennsylvania's effort ended with its November 2025 budget **[S, repo note]**. From 2027 the Third Program Review applies: cap 90,215,808 tons, falling 11,089,900 a year on average through 2033, CCR tiers at $19.50 and $29.25, minimum reserve price $9.00 **[P]** — [RGGI Program Review](https://www.rggi.org/program-overview-and-design/program-review)

**5. Worked example.** $A$ = $37.65; plant data illustrative **[L]**.

| Unit | HR | $E$ ton/MWh | Adder $/MWh |
|---|---:|---:|---:|
| Gas CC | 7.0 | 0.4083 | **15.37** |
| Gas CT | 10.5 | 0.6124 | 23.06 |
| Coal | 10.0 | 1.0278 | 38.70 |

Offer for the CC at $3.50 gas and $3 VOM: $27.50 with no carbon, $35.57 at $19.76, $37.70 at $24.99, **$42.87** at $37.65. If gas is marginal 85% of hours, the rough LMP effect is $13.07/MWh.

**6. Published data.** RGGI CO2 auction results; market monitor quarterly reports. The monitor's Q2 2026 report says futures sat above the $29.25 trigger, implying the market expects both CCR tiers to deplete in 2027 **[P]** — [Potomac Economics, Q2 2026](https://www.rggi.org/sites/default/files/Uploads/Market-Monitor/Quarterly-Reports/MM_Secondary_Market_Report_2026_Q2.pdf)

**7. Closest Turkish calculation.** A future ETS cost in a gas plant's PTF offer would have this exact form. The baseline notes ETS data is reserved to Climate Law Art. 10(2) and is outside Decision 14968. In TL at 49.77 per USD, $15.37/MWh is about 765 TL/MWh. Against a 3,000 TL PTF that is a 25% move if fully passed on.

#### Calculation 18: California cap-and-invest

**1. What it produces, who pays.** The same adder for in-state plants, and a first-deliverer cost on imports. Utilities receive free allowances, which they consign to auction, and the proceeds fund bill credits.

**2. Formula.**

$$CO_2e_{covered} = CO_2e_{unspecified} + (CO_2e_{specified} - CO_2e_{specified,notcovered}) - CO_2e_{RPSadj} - CO_2e_{linked}$$

$$CO_2e_{unsp} = MWh \times EF_{unsp} \times TL, \qquad CO_2e_{sp} = MWh \times TL \times EF_{sp}, \qquad Adder = \frac{CO_2e}{MWh} \times A$$

$EF_{unsp}$ = 0.428 MT CO2e/MWh, $TL$ = 1.02, $A$ the allowance price in \$/metric ton.

**3. Source.** 17 CCR 95852 and 95111(b)(1) **[P]**, through Cornell's copy, which may lag amendments — [95852](https://www.law.cornell.edu/regulations/california/17-CCR-95852), [95111](https://www.law.cornell.edu/regulations/california/17-CCR-95111). August 2026 Joint Auction #48: current settlement $32.48, advance $32.75, reserve price $27.94 **[P]** — [CARB results](https://ww2.arb.ca.gov/sites/default/files/2026-08/nc-aug_2026_summary_results_report.pdf). 2026 ceiling items: Reserve Tier 1 $65.31, Tier 2 $83.92, price ceiling $102.52 **[P]** — [CARB cost containment](https://ww2.arb.ca.gov/our-work/programs/cap-and-trade-program/cost-containment-information). 2026 changes: laws of 2025 extended the program through 2045, CARB adopted updates on 2026-05-29, and the Climate Credit for electricity bills rises from $8bn to $10bn through 2030 as proposed in April **[P]** — [CARB news](https://ww2.arb.ca.gov/news/carb-adopts-updates-californias-cap-and-invest-program-support-affordability-and-align-climate), [CARB fact sheet](https://ww2.arb.ca.gov/sites/default/files/2026-04/nc-CAI_FS_2026.pdf)

**4. How it differs.** Metric tons, not short tons. An economy-wide cap covering about 80% of emissions, not power only. A price floor and a hard ceiling. Linked with Québec.

**5. Worked example [P price, L arithmetic].**

| Case | t/MWh | $/MWh |
|---|---:|---:|
| Gas CC, 7.0 × 52.91 kg | 0.3704 | **12.03** |
| Unspecified import, 0.428 × 1.02 | 0.4366 | **14.18** |
| Import at floor $27.94 | 0.4366 | 12.20 |
| Import at Tier 1 | 0.4366 | 28.51 |
| Import at ceiling | 0.4366 | 44.76 |

Fuel at the same price: 8.49 kg/gal gasoline is **27.6¢/gal**, and 10.19 kg/gal diesel is **33.1¢/gal** **[L]**.

**6. Published data.** CARB auction summary reports and notices. The November 2026 notice is posted **[P]** — [notice](https://ww2.arb.ca.gov/sites/default/files/2026-09/nc-nov_2026_notice.pdf). CAISO price-formation fields for GHG were not read.

**7. Closest Turkish calculation.** As above, with one design note. California gives allowances to utilities for customers' benefit, so bills show both a higher energy price and a credit. A Turkish design choice on free allocation would decide if that second line exists.

#### Calculation 19: RECs and RPS

**1. What it produces, who pays.** A compliance cost per MWh of retail sales, paid by suppliers and passed to customers. Renewable generators receive certificate revenue on top of energy revenue.

**2. Formula.**

$$Cost = \sum_{k} s_k \times Sales \times P_k, \qquad \frac{Cost}{Sales} = \sum_k s_k P_k, \qquad P_k \le ACP_k$$

$s_k$ is the obligation share of tier $k$, $Sales$ retail MWh, $P_k$ the certificate price in \$/MWh, $ACP_k$ the alternative compliance payment.

**3. Source.** Pennsylvania AEPS 2025 annual report, for 2024-06-01 to 2025-05-31: Tier I 8% of retail sales, of which at least 0.5% solar; Tier II 10%. Solar 682,693 credits at $33.20; Tier I 10,638,582 at $29.29; Tier II 13,654,235 at $26.92; total cost of purchased credits $701,874,446. ACP for Tier I and II is $45 **[P]** — [PA AEPS 2025 report](https://pennaeps.com/wp-content/uploads/2026/04/aeps-2025-report_2-5-25_final_-1.pdf), [AEPS historical pricing](https://pennaeps.com/aeps-historical-pricing/)

**4. How it differs.** Tiers, carve-outs and ACPs are state by state. SREC prices are "typically capped by a fine or solar alternative compliance payment" **[S]** — [Xpansiv](https://ms.xpansiv.com/markets/rps/srec/). Voluntary RECs are a different market. Tier II prices rose from about $0.10 to over $26 after Act 114 of 2020 **[P]** — same report.

**5. Worked example [P, L].**
1. Sales implied by Tier II: 13,654,235 / 0.10 = 136,542,350 MWh. This is my inference.
2. Check: solar credits / sales = 0.500%, as required. Tier I excluding solar = 7.79%.
3. Parts: solar $0.166, Tier I $2.282, Tier II $2.692.
4. Total: $701.87M / 136.54 TWh = **$5.14/MWh**, or **0.514¢/kWh**.
5. My product of prices and credits gives $701,841,481, within $33,000 of the filed total, from rounded prices.
6. Ceiling check: Tier II at the $45 ACP would be $4.50/MWh, against $2.69 now.

**6. Published data.** State annual reports; PJM-EIS GATS for tracking. PJM-area REC broker quotes are not public.

**7. Closest Turkish calculation.** YEKDEM is the economic twin: a cost spread on consumption. Calculation 21 compares them. YEK-G is the certificate twin, at about 2.5 to 2.77 TL per certificate on 2026-10-21 per the baseline's live test, or about $0.05, against Pennsylvania's $29.29 Tier I. YEK-G is voluntary, which explains most of that gap.

#### Calculation 20: LCFS and RINs

**1. What it produces, who pays.** A per-gallon cost on fossil fuels and a credit on low-carbon fuels, including power for EVs. Refiners and importers pay; low-carbon suppliers and EV charging operators receive.

**2. Formula, LCFS.**

$$Credits/Deficits = (CI_{standard} - CI_{reported}) \times E_{displaced} \times C, \qquad CI_{reported} = \frac{CI_i}{EER}, \qquad E_{displaced} = E_i \times EER$$

$$Cost_{gal} = (CI_i - CI_{standard}) \times ED \times 10^{-6} \times P_{LCFS}$$

$CI$ in gCO2e/MJ, $E$ in MJ, $C = 10^{-6}$ MT/gCO2e, $EER$ the energy economy ratio, $ED$ energy density in MJ/gal, $P_{LCFS}$ in \$/MT.

**Formula, RINs.**

$$RVO_{k,i} = Std_{k,i} \times (GV_i + DV_i) + D_{k,i-1}$$

$$Std_{RF,i} = 100 \times \frac{RFV_{RF,i} + SRERV_{RF,i}}{(G_i - RG_i) - GE_i + (D_i - RD_i) - DE_i}$$

$$Cost_{gal} = s_{CB}P_{D3} + (s_{AB}-s_{CB})P_{D4} + (s_{RF}-s_{AB})P_{D6}$$

$GV_i$, $DV_i$ are the party's non-renewable gasoline and diesel gallons, $D_{k,i-1}$ deficit carryover, $RFV$ the required volume in gallon-RINs, $SRERV$ the small refinery exemption reallocation volume, $G$, $D$ projected gasoline and diesel, $RG$, $RD$ renewable content, $GE$, $DE$ exempt volumes, $s$ the percentage standards as fractions, $P$ RIN prices. I price other advanced at the D4 price, a simplification.

**3. Source.**
- LCFS **[P]**: credit and deficit equation, benchmarks, Table 4 energy densities and Table 7-1 values, from CARB's final regulation order, a redline. Gasoline benchmark 75.16 and diesel 80.17 for 2026; 73.72 and 78.63 for 2027; 9.91 and 10.57 from 2045. CARBOB 100.60, ULSD 105.76, California grid 65.07 for 2026 ([CARB, 2026-03-17](https://ww2.arb.ca.gov/sites/default/files/classic/fuels/lcfs/fuelpathways/comments/2026_elec_update.pdf)). Corrected 2026-12-28: this note first used 81.00, the regulation's default, which is updated every year (70.05 for 2025). The other digits were read from strikeout text and then checked in [CARB's clean text](https://ww2.arb.ca.gov/sites/default/files/2025-08/2025_lcfs_fro_oal-approved_unofficial_08112025.pdf). CARBOB 119.53 MJ/gal, diesel 134.47 MJ/gal, electricity 3.60 MJ/kWh. From 2027-05-15 an Automatic Acceleration Mechanism can pull benchmarks forward a year if the credit bank exceeds 3 times average quarterly deficits, among other tests — [CARB order](https://ww2.arb.ca.gov/sites/default/files/barcu/regact/2024/lcfs2024/fro_atta-1.pdf). Cornell's copy of 95484 still shows the older 84.52 for 2026, so that copy lags. EER 3.4 for light-duty EVs **[P]** — [17 CCR 95486.1](https://www.law.cornell.edu/regulations/california/17-CCR-95486.1)
- LCFS price: September 2026 average $81 per credit, range $55 to $88 **[P]** — [CARB monthly report](https://ww2.arb.ca.gov/sites/default/files/2026-10/September%202026%20-%20Monthly%20LCFS%20Credit%20Transfer%20Activity.pdf)
- RFS **[P]**: percentages 0.79 cellulosic, 5.24 biomass-based diesel, 6.42 advanced, 15.50 total for 2026; 0.84, 5.37, 6.61, 15.78 for 2027 — [40 CFR 80.1405](https://www.law.cornell.edu/cfr/text/40/80.1405). RVO formula — [40 CFR 80.1407](https://www.law.cornell.edu/cfr/text/40/80.1407). 2026 volumes 1.36, 8.86, 10.82, 25.82 billion RINs, excluding reallocation, and the percentage equations read from the page image — [91 FR 16390, 16488, 2026-04-01](https://www.govinfo.gov/content/pkg/FR-2026-04-01/pdf/2026-06275.pdf). This rule removes eRINs.
- RIN prices: about $2.36 D4 and $2.25 D6 at end-August 2026 **[S, repo note]**. EPA's own weekly series exists, but is chart-only in the page I fetched — [EPA](https://www.epa.gov/fuels-registration-reporting-and-compliance-help/rin-trades-and-price-information)

**4. How it differs.** LCFS is California; Washington and Oregon programs were not read. RFS is national. EPA proposed in October 2026 to reallocate more exempted volumes, which would change the 2026-27 percentages **[S, repo note]**.

**5. Worked example [P inputs, L arithmetic].**

LCFS, 2026 benchmark, $81:
1. CARBOB: (100.60 − 75.16) × 119.53 × 10⁻⁶ = 0.003041 MT/gal, so **24.6¢/gal**.
2. ULSD: (105.76 − 80.17) × 134.47 × 10⁻⁶ = 0.003441 MT/gal, so **27.9¢/gal**.
3. Check: at the 2027 benchmark ULSD is 0.003648 MT/gal, and a reported 31.10¢/gal assessment on 2026-08-31 **[S, repo note]** implies $85.25 per credit, inside September's range.
4. EV on California grid, 1,000 kWh: (75.16 − 65.07/3.4) × (3,600 × 3.4) × 10⁻⁶ = 0.6857 MT, so **$55.54/MWh, or 5.55¢/kWh**. At zero-CI power: 0.9200 MT, **$74.52/MWh**.

RINs, 2026, per obligated gallon:
1. Conventional share = 15.50 − 6.42 = 9.08%. Other advanced = 6.42 − 0.79 − 5.24 = 0.39%.
2. (5.24% + 0.39%) × $2.36 = 13.29¢. 9.08% × $2.25 = 20.43¢.
3. Total **33.72¢/gal before D3**, plus 0.79¢ per $1 of D3.
4. A 1 billion gallon refiner: 155,000,000 RINs, **$337M** before D3.
5. Reverse check of the percentage: 1.36 / 0.0079 = 172.2 billion gallons. Then 15.50% needs 26.68 billion RINs, implying a reallocation of about 0.86 billion on top of 25.82. That is my inference from rounded numbers.

**6. Published data.** CARB monthly and weekly credit reports; LCFS quarterly data; EPA EMTS RIN price and volume dashboards.

**7. Closest Turkish calculation.** None in the baseline. The structure resembles YEKDEM's: an obligated party's volume multiplied by a unit cost. Turkey's fuel obligations were not read.

#### Code and output for this question **[L]**

```python
# Q5. Environmental instruments into power and fuel prices
LB=2000.
gas_lb,bit_lb=116.65,205.57     # EIA lb CO2/MMBtu
gas_kg=52.91                    # EIA kg CO2/MMBtu
A=37.65                         # RGGI Auction 73 $/short ton
for nm,hr,ef in (('CC',7.0,gas_lb),('CT',10.5,gas_lb),('Coal',10.0,bit_lb)):
    t=hr*ef/LB; print(f"RGGI {nm}: {t:.4f} ton/MWh x {A} = ${t*A:.2f}/MWh")
hr,fuel,vom=7.0,3.50,3.0
e=hr*gas_lb/LB
for a in (0,19.76,24.99,37.65):
    print(f"Offer at A={a}: {hr*fuel+e*a+vom:.2f}")
print(f"Marginal-share pass-through: 0.85*{e:.4f}*{A} = {0.85*e*A:.2f} $/MWh")
print(f"RGGI CCR 2027 trigger check 18.22*1.07={18.22*1.07:.2f}; ECR 8.41*1.07={8.41*1.07:.2f}")
# California
P=32.48
ef=7.0*gas_kg/1000
print(f"CA gas CC {ef:.4f} t/MWh ${ef*P:.2f}/MWh; unspecified import 0.428*1.02={0.428*1.02:.5f} t/MWh ${0.428*1.02*P:.2f}/MWh; floor {27.94*0.428*1.02:.2f}; Tier1 {65.31*.428*1.02:.2f}; ceiling {102.52*.428*1.02:.2f}")
print(f"CA gasoline 8.49 kg/gal -> {8.49/1000*P*100:.1f} c/gal; diesel 10.19 -> {10.19/1000*P*100:.1f} c/gal")
# LCFS 2026
C=1e-6; px=81
cb=(100.60-75.16)*119.53*C; ul=(105.76-80.17)*134.47*C
print(f"LCFS CARBOB deficit {cb*1000:.3f} kg... {cb:.6f} t/gal -> ${cb*px:.3f}/gal; ULSD {ul:.6f} t/gal -> ${ul*px:.3f}/gal")
ul27=(105.76-78.63)*134.47*C; print(f"ULSD 2027 {ul27:.6f} t/gal; at $81 {ul27*81*100:.1f} c; implied px for 31.10c = ${.3110/ul27:.2f}")
kwh=1000; E=kwh*3.60; eer=3.4
for ci,nm in ((65.07,'grid'),(0,'zero-CI')):  # grid CI for 2026, corrected 2026-12-28
    cr=(75.16-ci/eer)*(E*eer)*C
    print(f"EV {nm}: {cr:.4f} t per MWh -> ${cr*px:.2f}/MWh = {cr*px/10:.2f} c/kWh")
# RINs 2026
cb_,bbd,adv,tot=.0079,.0524,.0642,.1550
oa=adv-cb_-bbd; conv=tot-adv
d4,d6=2.36,2.25
print(f"RIN shares other-adv {oa:.4f} conv {conv:.4f}; bbd+oa cost {(bbd+oa)*d4*100:.2f} c/gal; conv {conv*d6*100:.2f} c/gal; total before D3 {((bbd+oa)*d4+conv*d6)*100:.2f}")
print(f"1 bn gal RVO {tot*1e9:,.0f} RINs; cost ex D3 ${((bbd+oa)*d4+conv*d6)*1e9/1e6:,.0f}M; D3 per $1 = {cb_*100:.2f} c/gal")
# RPS Pennsylvania reporting year 2025
s,i,ii=(682_693,33.20),(10_638_582,29.29),(13_654_235,26.92)
tot_cost=sum(a*b for a,b in (s,i,ii)); sales=ii[0]/.10
print(f"PA cost check {tot_cost:,.0f} (filed 701,874,446); implied sales {sales:,.0f} MWh; ${tot_cost/sales:.2f}/MWh = {tot_cost/sales/10:.3f} c/kWh")
print(f"PA parts: solar {s[0]*s[1]/sales:.3f} tierI {i[0]*i[1]/sales:.3f} tierII {ii[0]*ii[1]/sales:.3f}; tierI implied share {i[0]/sales:.3%} solar {s[0]/sales:.3%}; cap at ACP on 10%: ${.10*45:.2f}")
# Merchant wind: offer floor and revenue stack
ptc,t,rec,vom=31,.21,5,4
print(f"Wind floor offer VOM-REC-PTC/(1-t) = {vom-rec-ptc/(1-t):.2f} $/MWh")
# RFS percentage standard, reverse check (Table I.A.1-1 volumes, 80.1405 percentages)
den=1.36/.0079; print(f"Implied denominator {den:.1f} bn gal; total need {den*.1550:.2f} bn; implied SRERV_RF {den*.1550-25.82:.2f} bn; BBD {den*.0524-8.86:.2f}; advanced {den*.0642-10.82:.2f}")
```

```text
RGGI CC: 0.4083 ton/MWh x 37.65 = $15.37/MWh
RGGI CT: 0.6124 ton/MWh x 37.65 = $23.06/MWh
RGGI Coal: 1.0278 ton/MWh x 37.65 = $38.70/MWh
Offer at A=0: 27.50
Offer at A=19.76: 35.57
Offer at A=24.99: 37.70
Offer at A=37.65: 42.87
Marginal-share pass-through: 0.85*0.4083*37.65 = 13.07 $/MWh
RGGI CCR 2027 trigger check 18.22*1.07=19.50; ECR 8.41*1.07=9.00
CA gas CC 0.3704 t/MWh $12.03/MWh; unspecified import 0.428*1.02=0.43656 t/MWh $14.18/MWh; floor 12.20; Tier1 28.51; ceiling 44.76
CA gasoline 8.49 kg/gal -> 27.6 c/gal; diesel 10.19 -> 33.1 c/gal
LCFS CARBOB deficit 3.041 kg... 0.003041 t/gal -> $0.246/gal; ULSD 0.003441 t/gal -> $0.279/gal
ULSD 2027 0.003648 t/gal; at $81 29.6 c; implied px for 31.10c = $85.25
EV grid: 0.6857 t per MWh -> $55.54/MWh = 5.55 c/kWh
EV zero-CI: 0.9200 t per MWh -> $74.52/MWh = 7.45 c/kWh
RIN shares other-adv 0.0039 conv 0.0908; bbd+oa cost 13.29 c/gal; conv 20.43 c/gal; total before D3 33.72
1 bn gal RVO 155,000,000 RINs; cost ex D3 $337M; D3 per $1 = 0.79 c/gal
PA cost check 701,841,481 (filed 701,874,446); implied sales 136,542,350 MWh; $5.14/MWh = 0.514 c/kWh
PA parts: solar 0.166 tierI 2.282 tierII 2.692; tierI implied share 7.791% solar 0.500%; cap at ACP on 10%: $4.50
Wind floor offer VOM-REC-PTC/(1-t) = -40.24 $/MWh
Implied denominator 172.2 bn gal; total need 26.68 bn; implied SRERV_RF 0.86 bn; BBD 0.16; advanced 0.23
```

### Inferences
- **All of these are one formula: rate × price.** A US environmental cost layer for eptr2 would be a small table of dated rates and instrument prices, like the imbalance parameter table.
- **Short tons and metric tons matter.** RGGI's $37.65 per short ton is $41.50 per metric ton, so RGGI's September price sat above California's August settlement.
- **A clean electricity attribute can be worth as much as energy in LCFS.** A zero-CI EV charging kWh earns 7.45¢ from the credit alone at $81, which is more than the $45/MWh energy price in my PJM stack.
- **Pass-through is not proven by any of this.** Sibling notes should handle how far these adders reach LMP. My $13.07 is an approximation.

### Gaps
- CAISO's tariff and BPM treatment of the GHG bid adder and default energy bids. The CAISO sibling note also lacks it.
- Actual marginal unit shares for RGGI states, so full pass-through is unverified.
- A D3 RIN price from a primary source, and EPA's weekly data as numbers.
- Closed 2026-12-28: the LCFS maximum price is $275.39 from 2026-06-01 ([CARB](https://ww2.arb.ca.gov/resources/documents/lcfs-credit-clearance-market)), and the CARBOB and ULSD values match [CARB's clean text](https://ww2.arb.ca.gov/sites/default/files/2025-08/2025_lcfs_fro_oal-approved_unofficial_08112025.pdf).
- Other state RPS prices and ACPs. Pennsylvania is the only state I computed.
- Washington's cap-and-invest, New York, and Oregon's clean fuels: not read here.

## How do these compare with the YEKDEM unit cost and Turkish tariff structure?

### Takeaway
YEKDEM and an RPS are the same accounting idea, a net renewable cost spread over consumption, but the forecast YEKDEM cost for July to December 2026 averages 477 TL/MWh, about $9.59/MWh, against Pennsylvania's $5.14. The larger differences are structural. The US bills transmission and capacity by peak, uses tax credits funded by taxpayers, and prices carbon through allowances. Turkey rolls network cost into one line, funds renewables through consumers on a two-way difference, and has one national price. So a US-style calculator needs customer peak data, tariff books and rider tables that have no Turkish counterpart, while a Turkish-style calculator needs settlement rules with few US parallels.

### Cited Findings

#### Calculation 21: YEKDEM unit cost against RPS unit cost

**1. What it produces, who pays.** A cost per MWh of consumption. In Turkey suppliers pay and pass it on. In Pennsylvania electric suppliers pay and pass it on.

**2. Formula.**

$$u_{YEKDEM} = \frac{YEKTOB - YG}{\sum UEÇM}, \qquad u_{RPS} = \frac{\sum_k Credits_k \times P_k}{Sales}$$

The YEKDEM expression is the baseline's derivation. Its terms: $YEKTOB$ total cost, $YG$ income, $UEÇM$ settlement consumption.

**3. Source.** Baseline Section 7. Forecast values under Decision 14718 of 2026-07-02, 423.99, 450.45, 581.14, 526.39, 488.86 and 393.75 TL/MWh for July to December 2026 **[S, public reproduction, via baseline]**. FX: the baseline's live row of 3,633.99 TL = 73.01 USD gives 49.774 TL/USD on 2026-11-01 **[L, via baseline]**. Pennsylvania from Calculation 19 **[P]**.

**4. How it differs.**

| Feature | YEKDEM | US RPS and credits |
|---|---|---|
| Who pays | Suppliers, by consumption share, so consumers | RPS: load. 45Y and 48E: federal taxpayers |
| What the generator gets | Difference between YEKF and PTF × j, two-way | Market price + REC + PTC, one-way |
| Who sets the unit | EPİAŞ on EMRA parameters | State law and a market price |
| Price limit | None on the unit cost in what I read | ACP, $45 in Pennsylvania |
| Certificate | YEK-G, voluntary, about $0.05 | REC, required, $29.29 in Pennsylvania Tier I |
| Revision | Versioned monthly | Annual compliance cycle |

**5. Worked example [L].**
1. Mean forecast = 477.43 TL/MWh = **$9.59/MWh**, range $7.91 to $11.68.
2. November 2026: 488.86 TL = $9.82/MWh, or 16.3% of a 3,000 TL PTF.
3. Pennsylvania: $5.14/MWh = 256 TL/MWh, or 11.4% of a $45 LMP.
4. Baseline's illustrative example recomputed: YEKTOB 2,390m, YG 2,255m, unit **6.75 TL/MWh**. Wind YEKBED +40m, solar −40m. That matches. Its inputs were tuned for a small unit cost, so the size is not comparable to the forecast.

**6. Published data.** `ren-unit-cost`, `ren-total-cost`, `ren-income` in eptr2. US: state annual reports, with no equivalent single monthly national series.

**7. Closest Turkish calculation.** This is it. The point of contrast: a Turkish analyst can fetch one key and get a national monthly unit cost. A US analyst has to compute it state by state from annual reports.

#### Calculation 22: a Turkish tariff against a US bill, line by line

**1. What it produces, who pays.** The same household's bill structure.

**2. Formula.**

$$Bill_{TR} = E(AE + DB) + ETV + KDV, \qquad Bill_{US} = F + E\sum_j w_j + E\,p_{supply} + Taxes$$

$AE$ is the active energy charge, $DB$ the distribution charge, both in TL/kWh, $ETV$ the electricity consumption tax, $KDV$ value added tax.

**3. Source.** EPDK's description, quoted in Calculation 9, and the SKTT limits **[P]**. EPİAŞ's supply price index compares active energy at PTF or imbalance price plus YEKDEM with national tariff cost, setting the national tariff as 100 **[P]** — [EPİAŞ methodology](https://www.epias.com.tr/wp-content/uploads/2018/08/Aktif-Elektrik-Enerjisi-Tedarik-Fiyat-Endeksi-Metodolojisi-1.pdf)

**4. Mapping.** The mapping is my judgment. Turkish facts come from the baseline and EPDK; US facts from the calculations above.

| Turkish item | US counterpart | Key difference |
|---|---|---|
| PTF | Day-ahead LMP | National against nodal |
| SMF and imbalance | Real-time LMP | US real-time price is the settlement price, with no designed wedge |
| KÜPST | No direct counterpart | Deviation penalties exist, but I saw no plan-based twin in these tariffs |
| YEKDEM unit cost | RPS cost per MWh | Consumer-funded in both cases, but a difference payment against certificates |
| YEKF | PTC + REC, or a PPA | Two-way against one-way |
| Kapasite Mekanizması | PJM capacity market | Budget paid by TEİAŞ against auction paid by load on PLC |
| Dağıtım bedeli | Distribution + transmission lines | US splits them, and bills transmission on peak |
| Ulusal tarife | Integrated utility tariff | US clauses show each cost |
| SKTT | Basic Service, BGS, price to compare | Hourly price-based against auction-based |
| Lisanssız surplus at PTF × p | Net billing | Market value against avoided-cost schedule |
| YEK-G | Voluntary REC | Required RECs are a different price level |
| GDDK | Formula rate true-up, resettlement | Participant reallocation against next year's rate |
| ETS, not yet priced in the baseline | RGGI, cap-and-invest | Rate × price in both |

**5. Worked example, illustrative.** All inputs below are assumptions, including the tax rates, which I did not confirm. 250 kWh; active energy 2.60 TL/kWh; distribution 1.00 TL/kWh; consumption tax 5% of active energy; VAT 20%.
- Active 650.00, distribution 250.00, tax 32.50, VAT 186.50, total **1,119.00 TL** **[L]**.
- If the same 250 kWh house paid a PJM capacity charge at 26.8 $/MWh, that is about 1.33 TL/kWh, half of the assumed active energy charge. This gap is what peak-based charges look like in Turkish terms.

**6. Published data.** EPDK's bill module at `lisans.epdk.gov.tr` per its FAQ; I did not test it. `monthly-index` in eptr2 for the supply index.

**7. Closest Turkish calculation.** This section is the comparison.

#### What changed in 2025 and 2026

| Date | Change | Evidence |
|---|---|---|
| 2025-07-04 | P.L. 119-21 enacted: 45Y and 48E wind and solar termination, PFE rules, 45X changes, 25D ended | [P] [Act](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| 2025-08 | Notice 2025-42: physical work test, 1.5 MW exception | [P] [Notice](https://www.irs.gov/pub/irs-drop/n-25-42.pdf) |
| 2025-11 | Pennsylvania ends its RGGI effort | [S, repo note] |
| 2026-01-01 | FPL tariff sheets effective | [P] FPL |
| 2026 | Notice 2026-15: interim MACR safe harbors | [P] [Notice](https://www.irs.gov/pub/irs-drop/n-26-15.pdf) |
| 2026-03-09 | California court upholds net billing tariff again | [P] court copy |
| 2026-03-16 | PUCT staff draft on ERCOT transmission | [S] K&L Gates |
| 2026-04-01 | RFS Set 2 published, eRINs removed, effective 2026-06-15 | [P] [91 FR 16390](https://www.govinfo.gov/content/pkg/FR-2026-04-01/pdf/2026-06275.pdf) |
| 2026-05-29 | CARB adopts cap-and-invest updates | [P] CARB |
| 2026-06-05 | D.C. Circuit decides MISO ROE petitions | [P] Opinion |
| 2026-07-01 | Virginia back in RGGI | [P] RGGI |
| 2026-07-04 | Last construction start day for wind and solar outside the 2027 service limit | [P] Act, Notice |
| 2026-07-24 | Texas proposes 12CP and large load minimum billing | [P] Texas Register |
| 2026-09-04 | 2026 Section 45Y amounts published | [P] FR |
| 2026-09-09 | RGGI record $37.65 | [P] RGGI |
| 2026-09-25 | PJM owners and states report no agreement on Order 1920 cost allocation | [P] PJM motion |
| 2026-09-29 | AEP Texas TCRF update | [P] Tariff |
| 2026-12-17 | T&D World reports that the PUCT adopted 12CP, Project 58000; no official text on ercot.com on 2026-12-28, PUCT order not read | [S] T&D World |
| 2026-12-31 | Texas SB 6 rule deadline, Treasury table deadline | [S] |
| 2027-01-01 | RGGI Third Program Review starts | [P] RGGI |
| 2027-12-31 | Placed-in-service limit for later-start wind and solar | [P] Act |

#### Live fetch log, 2026-11-01 **[L]**

Read-only, no account, a few small requests each. Status codes are from my own fetch script unless noted.

| URL | Result | What came back |
|---|---|---|
| `https://www.rggi.org/auctions/auction-results/prices-volumes` | 200 | Auction table; latest row Auction 73, 2026-09-09, $37.65 |
| `https://ww2.arb.ca.gov/sites/default/files/2026-08/nc-aug_2026_summary_results_report.pdf` | 200, 11 pp | Joint Auction #48, current settlement $32.48 |
| `https://ww2.arb.ca.gov/sites/default/files/2026-10/September%202026%20-%20Monthly%20LCFS%20Credit%20Transfer%20Activity.pdf` | 200, 2 pp | Sep-26 average $81, posted 2026-10-13 |
| `https://www.epa.gov/fuels-registration-reporting-and-compliance-help/rin-trades-and-price-information` | 200 | Method text, last updated 2026-10-15; price series is a chart, so no numbers in the HTML |
| `https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf` | 200, 71 pp | Revision 103 |
| `https://www.pjm.com/-/media/DotCom/documents/manuals/m18.pdf` | 200, 282 pp | Revision 63 |
| `https://insidelines.pjm.com/pjm-auction-procures-134479-mw-of-generation-resources/` | Connection closed | Nothing; I used PJM's BRA reports instead |
| `https://www.aeptexas.com/lib/docs/ratesandtariffs/Texas/AEP_TEXAS_TARIFF_Eff_Sept_29_2026_RAR_ITR.pdf` | 200, 373 pp | Full retail delivery tariff |
| `https://www.fpl.com/content/dam/fplgp/us/en/rates/pdf/electric-tariff-section8.pdf` | 200, 148 pp | Rate schedules and billing adjustments |
| `https://www.govinfo.gov/content/pkg/FR-2026-09-04/pdf/2026-18105.pdf` | 200, 1 p | 2026 Section 45Y amounts |
| `https://atb.nlr.gov/electricity/2024/equations_&_variables` | 200 | ATB equations in LaTeX. The older `atb.nrel.gov` host did not resolve |
| `https://www.ercot.com/mktinfo/data_agg/4cp` | 403 | Nothing, by script and by the indexing tool |
| `https://ftp.puc.texas.gov/public/puct-info/agency/rulesnlaws/subrules/electric/25.192/25.192.pdf` | 403 | Nothing; I used Cornell's copy of the rule |
| `https://www.pge.com/tariffs/assets/pdf/tariffbook/ELEC_SCHEDS_NBT.pdf` | 403 | Nothing |
| `https://www.ferc.gov/explainer-transmission-planning-and-cost-allocation-final-rule` | 403 | Nothing |
| `https://www.cpuc.ca.gov/nbt` | Name did not resolve | Nothing |
| `https://docs.misoenergy.org/legalcontent/Attachment_O_-_Rate_Formula.pdf` | 404 | A guessed path, not a confirmed one |
| `https://www.epdk.gov.tr/Detay/Icerik/3-1327/elektrik-faturalarina-esas-tarife-tablolari` | 200 | Page shell only; the table list loads by script |
| `https://www.teias.gov.tr/tarifeler` | 200 | "2026 Yılı İletim Tarifeleri" links to `https://www.epdk.gov.tr/Detay/Icerik/3-1520/teias`, which returned no tariff text |

#### Code and output for this question **[L]**

```python
# Q6. Turkish comparison
fc=[423.99,450.45,581.14,526.39,488.86,393.75]
fx=3633.99/73.01
m=sum(fc)/6
print(f"USDTRY implied {fx:.3f}; mean forecast YEKDEM {m:.2f} TL/MWh = ${m/fx:.2f}/MWh; range ${min(fc)/fx:.2f}-${max(fc)/fx:.2f}")
print(f"YEKDEM Nov 2026 {fc[4]} TL = ${fc[4]/fx:.2f}/MWh = {fc[4]/30:.1f}% of 3,000 TL PTF; 45 $/MWh LMP in TL {45*fx:,.0f}")
pa=5.14
print(f"PA RPS {pa} $/MWh = {pa*fx:.1f} TL/MWh = {pa/45:.1%} of 45 $ LMP")
# baseline YEKDEM example recomputed
wind=400e3; solar=200e3; ptf=2500; yt=(wind*2600+solar*2300)+890e6; yg=(wind+solar)*ptf+300e3*ptf+5e6
print(f"YEKTOB {yt/1e6:.1f}m YG {yg/1e6:.1f}m unit {(yt-yg)/20e6:.2f} TL/MWh; wind YEKBED {wind*(2600-ptf)/1e6:.1f}m solar {solar*(2300-ptf)/1e6:.1f}m")
# YEK-G live price vs PA REC
print(f"YEK-G 2.5-2.77 TL per certificate = ${2.5/fx:.3f}-${2.77/fx:.3f}; PA Tier I {29.29} $ = {29.29*fx:,.0f} TL")
# RGGI-style adder in TL terms
print(f"RGGI CC 15.37 $/MWh = {15.37*fx:,.0f} TL/MWh; California import 14.18 $ = {14.18*fx:,.0f} TL/MWh")
# Illustrative Turkish bill structure with assumed inputs
ae,db=2.60,1.00; etv,kdv=.05,.20
kwh=250
base=kwh*(ae+db); etvt=kwh*ae*etv; kd=(base+etvt)*kdv
print(f"TR illustrative: active {kwh*ae:.2f} dist {kwh*db:.2f} ETV {etvt:.2f} KDV {kd:.2f} total {base+etvt+kd:.2f}")
print(f"Share of PJM household: capacity 23.41/874 kWh c/kWh {23.41/874*100:.2f}; TL/kWh {23.41/874*fx:.3f}")
# Capacity mechanism vs PJM: June 2026 list 1.01bn TL, assumed 28 TWh monthly consumption (assumption, not sourced)
cm=1_009_999_999.97/28e6
print(f"TR capacity budget {cm:.2f} TL/MWh = ${cm/fx:.2f}/MWh; PJM household capacity {23.41/874*1000:.2f} $/MWh = {23.41/874*1000*fx:,.0f} TL/MWh")
```

```text
USDTRY implied 49.774; mean forecast YEKDEM 477.43 TL/MWh = $9.59/MWh; range $7.91-$11.68
YEKDEM Nov 2026 488.86 TL = $9.82/MWh = 16.3% of 3,000 TL PTF; 45 $/MWh LMP in TL 2,240
PA RPS 5.14 $/MWh = 255.8 TL/MWh = 11.4% of 45 $ LMP
YEKTOB 2390.0m YG 2255.0m unit 6.75 TL/MWh; wind YEKBED 40.0m solar -40.0m
YEK-G 2.5-2.77 TL per certificate = $0.050-$0.056; PA Tier I 29.29 $ = 1,458 TL
RGGI CC 15.37 $/MWh = 765 TL/MWh; California import 14.18 $ = 706 TL/MWh
TR illustrative: active 650.00 dist 250.00 ETV 32.50 KDV 186.50 total 1119.00
Share of PJM household: capacity 23.41/874 kWh c/kWh 2.68; TL/kWh 1.333
TR capacity budget 36.07 TL/MWh = $0.72/MWh; PJM household capacity 26.78 $/MWh = 1,333 TL/MWh
```

### Inferences
- **Turkey's data is easier, and the US's calculation is richer.** One Turkish key returns what US analysts must assemble from fifty annual reports, while a US customer's bill depends on peak events that the Turkish tariff does not price.
- **YEKDEM is higher than Pennsylvania's RPS, but the comparison is partial.** A fair US number adds tax credit cost, which sits outside the bill. A Turkish reader should not read $9.59 against $5.14 as total support.
- **The most portable part of eptr2 is the dated parameter table.** Every calculation in this note has inputs that change on known dates: rate sheets, FR notices, auctions. That matches the baseline's view that the cost layer is the moat.
- **The hardest US input is the customer's peak.** PLCs and 4CP kW are private. A US product would either need meter data from the customer or would estimate peaks.

### Gaps
- **Turkish tariff numbers.** EPDK's Elektrik Faturalarına Esas Tarife Tabloları list loads through a scripted request that my fetch did not trigger. TEİAŞ's 2026 tariff link points to the same site. So I give no real TL/kWh tariff, and the tax rates in the example are unconfirmed assumptions.
- **SKTT formula** and margin, and the current status of the energy fund and TRT lines. EPDK's FAQ names only the consumption tax and KDV as taxes, so I do not list others.
- **Netting rule in the Turkish unlicensed regulation,** which was amended in the 2026 package per the baseline.
- **j and p,** the YEKDEM coefficients, remain unknown, as the baseline says.
- **An average 2026 PTF,** so the 16.3% uses a round 3,000 TL rather than a computed mean.
- **The 28 TWh monthly consumption** in the capacity comparison is my assumption, not a sourced figure. `uecm` needs a ticket.
