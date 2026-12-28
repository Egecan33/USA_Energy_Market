---
id: lmp-bilesenleri
track: fiyat
title: "The three components of LMP"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [lmp-3bara]
source_metadata_lang: tr
sources:
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.2 (ceza faktörü kuralı), §2.5.3.2 (N+1 marjinal kaynak), §2.9 ($3,700 tavanı), §2.17 (ceza değerleri)"
    date: "2026-12-01"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "§2.5(c) (üç bileşenin tanımı, yürürlük 2023-06-01), §5.2.1(c) (day-ahead piyasasının yük ağırlıklı referans barası), §5.6.1 ve §5.6.2 (ceza faktörü, yürürlük 2023-06-01)"
    date: "2026-12-28"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "Section 11, PDF s. 1-2 (yük ağırlıklı referans sabit bir yer değildir)"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "feed ve alan adları, LMP sürümleri, row_is_current"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.1, denklem 5-1 ile 5-11, PDF s. 198-203"
    date: "2026-09-30"
  - title: "SPP Integrated Marketplace Protocols 121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.5.3.1, PDF s. 225-226"
    date: "2026-11-03"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Reference Bus), §17.1.1 (LBMP), §17.1.4 (Transmission Shortage Cost)"
    date: "2026-09-16"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.5(a) (real-time), III.2.6.1(a) (day-ahead)"
    date: "2026-11-01"
  - title: "ISO-NE Tariff, Section I (tanımlar)"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf"
    section: "I.2.2, Energy Component, Congestion Component, Loss Component"
    date: "2026-11-01"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-11-02"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261102.csv"
    section: ".H.INTERNAL_HUB, HE18; 2026-12-28'de okundu"
    date: "2026-11-01"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "INDIANA.HUB, HE 18; 2026-12-28'de okundu"
    date: "2026-11-01"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-10-30"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv"
    section: ".H.INTERNAL_HUB, HE18; 2026-12-28'de okundu"
    date: "2026-10-30"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB, HE 18; 2026-12-28'de okundu"
    date: "2026-10-30"
  - title: "SPP Markets Public Data Guide and Samples v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-LMP-B örnek dosyası, 2026-01-30 HE01"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-788-CD, NP6-787-CD, NP4-183-CD, NP6-86-CD"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 160 (enerji ve rezerv eş optimizasyonu, 2025-12-05)"
    date: "2026-06"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
  - title: "gridstatus, açık kaynak istemci kodu (nyiso.py, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "NYISO alan adları"
  - title: "gridstatus, açık kaynak istemci kodu (caiso.py, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py"
    section: "OASIS LMP_TYPE: LMP, MCE, MCC, MCL, MGHG"
  - title: "Utility Dive görüş yazısı, CAISO ve EDAM analizi (basın)"
    url: "https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/"
    section: "Mayıs 2026 GHG bileşeni"
    date: "2026-06-25"
quiz:
  - q: "In the lesson's triangle network, only the offers change: 30 $/MWh at bus 1 and 50 $/MWh at bus 2. The limit still binds, and both units are still at part load. What is the LMP at bus 3?"
    choices: ["50", "60", "70", "80"]
    answer: 2
    why: "Serving 1 more MW at bus 3 means raising bus 2 by 2 MW and backing bus 1 down by 1 MW: 2 × 50 - 30 = 70. The solver agrees: μ = 60, λ = 70, and LMPs of 30, 50 and 70. 50 is the highest offer, but a bus can price above the highest offer. 60 is the value of μ, not a price."
  - q: "LMPs are 20, 40 and 60. An RTO sets its reference weights at 0.5, 0.5, 0. What are the energy component and the congestion component at bus 3?"
    choices: ["Energy 60, MCC3 0", "Energy 30, MCC3 +30", "Energy 40, MCC3 +20", "Energy 30, MCC3 -30"]
    answer: 1
    why: "The energy component is the average LMP taken with the reference weights: 0.5 × 20 + 0.5 × 40 = 30. MCC3 = 60 - 30 = +30. Working with the shifted factors gives the same answer: MCC = -S' × μ is -10, +10 and +30 for the three buses. The LMPs do not change. That is why a single MCC value means nothing until you know the reference."
  - q: "A row in a NYISO file reads: energy 40.00, losses -1.20, congestion -10.00. What is the LBMP for this row?"
    choices: ["28.80, because adding the three columns is enough", "48.80, because the posted congestion has the opposite sign", "38.80, because congestion does not enter the sum"]
    answer: 1
    why: "The tariff says γ = λ + γL + γC, but the posted column carries the opposite sign. LBMP = energy + loss - posted congestion = 40 - 1.20 + 10 = 48.80. NYISO's LBMP training deck writes the same formula (pp. 8, 32), and EIA's copy of the zone prices confirms it. In a new file, still check the sign against the LBMP column first."
  - q: "Load is 900 MW at bus 3. Bus 1 offers 20 $/MWh and bus 2 offers 40 $/MWh, each with 1,000 MW. Line 1-3 is limited to 500 MW. The solution is g1 = 600, g2 = 300, μ = 60. How much is the congestion rent, and how do you check it?"
    choices: ["$30,000, the same as μ × limit = 60 × 500", "$20,000, 1,000 MW × (40 - 20)", "$54,000, the total paid by load"]
    answer: 0
    why: "Load pays 900 × 60 = 54,000, and generators receive 600 × 20 + 300 × 40 = 24,000. The difference is 30,000, the same as μ × F = 60 × 500. The equality holds in the lossless case with the line exactly at its limit. This money funds FTR payments. What load pays is not the rent itself; the part that goes to generators has to come off first."
  - q: "In the triangle network, a single constraint binds. The LMP is 15 $/MWh at bus 2 and 40 at bus 3, and every offer is positive. What is the LMP at bus 1, and does a unit offering 5 $/MWh at bus 1 run?"
    choices: ["5, the unit stays marginal", "-10, the unit does not run", "15, the two buses get the same price"]
    answer: 1
    why: "With one constraint, LMP = λ - S × μ, and the S values 2/3, 1/3, 0 are evenly spaced, so the LMPs form an arithmetic sequence: LMP1 = 2 × 15 - 40 = -10. The price can go negative while every offer is positive, because 1 MW of extra load at bus 1 relieves the line and displaces more expensive generation. The unit wants 5 dollars and the price is -10, so its output stays at zero."
---

LMP (locational marginal price) is the system cost of delivering one more megawatt to a bus, a priced node on the grid. The ISOs and RTOs (independent system operators and regional transmission organizations) that run the organized US markets produce this price for every bus and every interval. Load pays it for the energy it takes, and generators are paid it for the energy they inject. Virtual and bilateral positions settle on LMP differences. An FTR (financial transmission right, a financial claim written on a congestion spread) pays the difference between congestion components. An LMP is not an offer. It is a dual variable of the optimization problem, which is why a bus can price above every offer in the market. ISOs split the number into three parts: energy, congestion and losses. This lesson uses numbers to show where each part comes from, which sign it carries in the sum, and which one has physical meaning.

## How it works

The ISO takes the offers and the load and finds the cheapest generation plan that respects the grid's limits. This is SCED (security-constrained economic dispatch). The solver does not put a price on individual megawatts. It produces a dual value for each constraint, and the LMP is built from those dual values.

**Energy component.** The price of producing one more megawatt of energy in the system, measured at the reference point. It is the same number at every bus in a given interval. The reference can be a fixed bus or a load-weighted set of buses.

**Congestion component.** A line or other constraint is binding when it reaches its limit. The amount total cost falls when the limit is relaxed by 1 MW is that constraint's shadow price ($\mu$). A shift factor measures each bus's contribution to the constraint: how many MW of a 1 MW injection at the bus flow across it. The congestion component is built from the product of the two. When the constraint does not bind, $\mu = 0$ and the congestion component disappears.

**Loss component.** If 1 MW injected at a bus raises or lowers system losses, that effect is multiplied by the energy price and added to the LMP. Losses get their own treatment in the next lesson. Here we only see where they sit in the sum.

**Only the total is physical.** Change the reference and the energy and congestion components shift, but the LMP stays put. So does the LMP difference between any two buses. That is why products written on differences, such as FTRs and virtuals, hold up.

**Solving by hand.** With $n$ binding constraints you need $n+1$ marginal resources. A marginal resource is a unit running at part load, with a price equal to its offer. Those $n+1$ equations give the values of $\lambda$ and $\mu$. PJM uses the same count in its own solver: Manual 11 §2.5.3.2 compares the number of marginal resources with "N+1".

**Where the money goes.** Load pays at the expensive bus, and generators are paid at the cheap bus. The difference that stays with the ISO is congestion revenue. FTR payments are funded from it.

## Calculation

::: formul
$$LMP_i=\lambda+MLC_i+MCC_i$$

$$MCC_i=-\sum_k S_{i,k}\,\mu_k$$

$$MLC_i=(DF_i-1)\,\lambda=-\frac{\partial L}{\partial P_i}\,\lambda$$

$$S^{(w)}_{i,k}=S^{(r)}_{i,k}-\sum_j w_j S^{(r)}_{j,k},\qquad \lambda^{(w)}=\sum_j w_j\,LMP_j$$

$$CR=\sum_i LMP_i\,d_i-\sum_i LMP_i\,g_i=\sum_k\mu_k F_k$$
:::

The third line covers the case with losses. The last line is for the lossless case and holds when the line is exactly at its limit.

Here is where the formula comes from. The lossless ISO problem has a single energy balance and flow limits written with shift factors:

$$C^{*}(d)=\min_{g}\ \sum_i c_i g_i\quad\text{s.t.}\quad\sum_i g_i=\sum_i d_i\ (\lambda),\qquad\sum_i S_{i,k}(g_i-d_i)\le F_k\ (\mu_k\ge 0),\qquad 0\le g_i\le\bar g_i$$

The Lagrangian is:

$$\mathcal{L}=\sum_i c_i g_i+\lambda\Big(\sum_i d_i-\sum_i g_i\Big)+\sum_k\mu_k\Big(\sum_i S_{i,k}(g_i-d_i)-F_k\Big)+\dots$$

The envelope theorem gives the derivative of the optimal cost with respect to $d_i$ directly: $LMP_i=\partial C^{*}/\partial d_i=\lambda-\sum_k S_{i,k}\mu_k$. For a marginal unit, $c_i=LMP_i$. For the rent identity, substitute the LMP: because $\sum_i(d_i-g_i)=0$, the $\lambda$ term drops out and $\sum_k\mu_k\sum_i S_{i,k}(g_i-d_i)$ is left. $\mu_k$ is nonzero only when the flow equals the limit, so the total becomes $\sum_k\mu_k F_k$.

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LMP_i$ | Price at bus $i$, $\partial C^{*}/\partial d_i$ | \$/MWh | MISO BPM-002 eq. 5-1, NYISO MST §17.1.1 ($\gamma_i$), SPP Protocols §4.5.3.1 |
| $\lambda$ | Energy component. MEC in MISO and SPP, System Energy Price in PJM, $\lambda_R$ in NYISO | \$/MWh | BPM-002 eq. 5-2, 5-9; MST §17.1.1 |
| $MCC_i$ | Marginal congestion component. $\gamma_{Ci}$ in NYISO | \$/MWh | BPM-002 eq. 5-7; SPP §4.5.3.1 |
| $MLC_i$ | Marginal loss component. $\gamma_{Li}$ in NYISO | \$/MWh | BPM-002 eq. 5-5, 5-6; MST §17.1.1 |
| $S_{i,k}$ | Shift factor: flow on constraint $k$ from 1 MW injected at $i$ and withdrawn at the reference. $Sens_{ik}$ in MISO and SPP, $GF_{ik}$ in NYISO | MW/MW | BPM-002 eq. 5-7; MST §17.1.1 |
| $\mu_k$ | Shadow price of constraint $k$, $\mu_k\ge 0$. The cost effect of 1 MW of extra limit | \$/MWh | BPM-002 eq. 5-7; $SP_k$ in SPP |
| $F_k$ | Limit of the binding constraint | MW | Model input |
| $g_i$, $d_i$ | Cleared generation and load | MW | Model output and input |
| $c_i$, $\bar g_i$ | Offer and capacity | \$/MWh, MW | Offer data |
| $DF_i$ | Delivery factor, $DF_i=1-\partial L/\partial P_i$ | MW/MW | MST §17.1.1 |
| $\partial L/\partial P_i$ | Marginal loss sensitivity. $MLSF_i$ in MISO and SPP | MW/MW | BPM-002 eq. 5-5, 5-6; SPP §4.5.3.1 |
| $w_j$ | Reference weight, summing to 1 | unitless | BPM-002 eq. 5-9 |
| $CR$ | Congestion revenue for one interval | \$/h | Derivation, lossless case |

The markets agree on the identity but differ on the reference and the sign.

| Market | Identity | Reference | Watch for |
|---|---|---|---|
| PJM | `total_lmp` = system energy + congestion + marginal loss. M11 and the OA define the three components in words and do not give the $S$ and $\mu$ equation | Load-weighted. OA Schedule 1 §5.2.1(c) calls it the "load weighted reference bus". It moves with the distribution of load (Monitoring Analytics) | The component adds to the LMP |
| MISO | LMP = MEC + MCC + MLC | "fixed market Load distributed Reference Bus". Day-ahead weights are fixed demand bids; real-time weights are the short-term forecast | The file has no MEC row |
| SPP | LMP = MEC + MLC + MCC | Distributed load bus | MEC is set per Balancing Authority Area, so it may not be a single number |
| NYISO | $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$ | **Fixed bus:** NYPA Marcy 345 kV | The posted congestion column has the **opposite sign**: LBMP = energy + loss - posted congestion (NYISO LBMP deck, pp. 8, 32) |
| ISO-NE | LMP = Energy + Congestion + Marginal Loss | A single reference point. The tariff defines the energy component as the LMP at that point and does not say where it is (I.2.2) | Real-time LMP also carries reserve effects (III.2.5(a)). Day-ahead LMP also carries ancillary service costs (III.2.6.1(a)) |
| ERCOT | The report has LMP only, with no component fields | Not read | `ercot.com` could not be opened, so no component formula is given here |
| CAISO | LMP = MCE + MCC + MCL + MGHG | Not read in the sources | The fourth part is the greenhouse gas (GHG) component. The sum could not be tested on data |

MISO builds the same identity in a different order in each market. Day-ahead, the LMP is the shadow price and MCC is the residual: $MCC_i=LMP_i-MEC_r-MLC_i$ (5-10). In real time, MEC is the shadow price and the LMP is the sum (5-11). The published numbers are the same either way.

The bare formula is not the whole of the real calculation. MISO's equation 5-7 includes reserve procurement terms. In PJM, reserve scarcity enters the energy component, and M11 §2.9 caps that component at \$3,700/MWh (\$2,000 + \$1,700); congestion and losses are added on top of it, plus or minus. M11 §2.2 says the Congestion Price can carry part of the reserve penalty factors too. According to the IMM report, ERCOT has co-optimized energy and reserves inside SCED since 2025-12-05. Do not treat prices on either side of that date as having the same structure.

::: dikkat
**$\mu$ is not unbounded.** When a constraint cannot be met, a penalty factor sets the price. PJM M11 §2.2: the Congestion Price "is set to the specified transmission constraint penalty factor". The defaults (Rev. 138, §2.17) are \$30,000/MWh in the day-ahead dispatch run, \$2,000/MWh in the day-ahead pricing run, and \$2,000/MWh in both real-time runs. A real-time constraint shared with a neighboring RTO defaults to \$1,000/MWh or an agreed value (OA Schedule 1 §5.6.2), and PJM can change the value for a single constraint. Under §5.6.1 the factor sets the shadow price in the real-time market only; in day-ahead it keeps the solution feasible. In NYISO, a constraint's price is limited by the Transmission Shortage Cost, for most facilities in six steps: \$200, \$350, \$600, \$1,500, \$2,500, \$4,000 (MST §17.1.4, effective 2026-09-16). In that situation an administrative number, not economics, sets the LMP.
:::

## Example

::: ornek
**Example with illustrative figures.** A triangle of three lines with equal reactance. Unit A at bus 1 offers \$20/MWh with 500 MW. Unit B at bus 2 offers \$40/MWh with 300 MW. Load is 100 MW at bus 2 and 300 MW at bus 3. Line 1-3 is limited to 200 MW; the other lines are unconstrained.

**Step 1, shift factors.** Bus 3 is the reference. The factors that come out of the reactance matrix:

| Line | 1 MW at bus 1 | 1 MW at bus 2 | Bus 3 |
|---:|---:|---:|---:|
| 1-2 | 0.3333 | -0.3333 | 0 |
| 1-3 | 0.6667 | 0.3333 | 0 |
| 2-3 | 0.3333 | 0.6667 | 0 |

Of 1 MW sent from bus 1 to bus 3, 2/3 takes the direct line and 1/3 goes around through bus 2. So $F_{13}=\tfrac23(g_1-d_1)+\tfrac13(g_2-d_2)$.

**Step 2, unconstrained plan.** The cheapest solution takes 400 MW from A and 0 MW from B, at a cost of \$8,000. But $F_{13}=\tfrac23(400)+\tfrac13(-100)=233.33$ MW, which is 33.33 MW over the limit.

**Step 3, constrained plan.** $F_{13}=200$ together with $g_1+g_2=400$ gives $g_1=300$ and $g_2=100$. The cost is \$10,000. Flows are 100 MW on 1-2, 200 MW on 1-3 and 100 MW on 2-3.

**Step 4, dual values.** Both units are at part load, so both are marginal. One constraint, two marginal resources:

$$20=\lambda-\tfrac23\mu,\qquad 40=\lambda-\tfrac13\mu$$

Subtracting gives $\tfrac13\mu=20$, so $\mu=60$ and $\lambda=60$. The prices:

$$LMP_1=60-\tfrac23(60)=20,\qquad LMP_2=60-\tfrac13(60)=40,\qquad LMP_3=60-0=60$$

Bus 3 pays \$60, even though no unit offers above \$40.

**Step 5, test the definition.** Re-solve the model:

| Change | New dispatch A, B | Cost change |
|---|---:|---:|
| +1 MW load at bus 1 | 301, 100 | +\$20 |
| +1 MW load at bus 2 | 300, 101 | +\$40 |
| +1 MW load at bus 3 | 299, 102 | +\$60 |
| 1-3 limit at 201 MW | 303, 97 | -\$60 |

The extra 1 MW at bus 3 requires raising B by 2 MW and backing A down by 1 MW: $2\times40-20=60$. The limit row shows what $\mu=60$ means.

**Step 6, change the reference.** The LMPs stay the same while the components shift. The load-weighted row uses $w=(0,\ 0.25,\ 0.75)$, so $\sum_j w_jS_j=0.0833$ and the shifted factors are 0.5833, 0.25 and -0.0833.

| Reference | Energy | MCC 1 | MCC 2 | MCC 3 | LMP | MCC3 - MCC1 |
|---|---:|---:|---:|---:|---|---:|
| Bus 3 | 60 | -40 | -20 | 0 | 20, 40, 60 | 40 |
| Bus 1 | 20 | 0 | +20 | +40 | 20, 40, 60 | 40 |
| Load-weighted | 55 | -35 | -15 | +5 | 20, 40, 60 | 40 |

MISO's equation 5-9 gives the same load-weighted energy component: $(100\times40+300\times60)/400=55$.

**Step 7, the money.** Load pays $100\times40+300\times60=$ \$22,000. Generators receive $300\times20+100\times40=$ \$10,000. The difference is **\$12,000**, equal to $\mu F=60\times200$. A and B earn zero profit, because each is paid exactly its offer.

**Step 8, adding losses.** A separate bus: $\lambda=40$, $DF=0.97$, $GF=-0.20$ on a single constraint, $\mu=50$.

- Loss: $(0.97-1)\times40=-1.20$. The MISO form gives the same number: $MLSF=0.03$, $MLC=-0.03\times40=-1.20$.
- Congestion: $-(-0.20\times50)=+10.00$.
- LMP: $40-1.20+10.00=$ **48.80**. In a NYISO file, the congestion column would show -10.00 here.

**Step 9, penalty factor.** In the first network, set the limit to 100 MW. B is at full capacity (300 MW), so A has to produce at least 100 MW. The flow is then at least 133.33 MW, 33.33 MW over the limit. Softening the constraint with a \$2,000/MWh penalty gives $\mu=2{,}000$. A is the only marginal unit, so $20=\lambda-\tfrac23(2{,}000)$, which gives $\lambda=1{,}353.33$. The LMPs come out at 20.00, 686.67 and 1,353.33. The offers are still \$20 and \$40. In this simple model, the penalty number sets the price.
:::

The code reached the same result by two independent routes: bus-balance duals (the B-theta form) and the ISO form with shift factors.

::: dikkat
**Congestion rent is not the cost of congestion.** In the example, the line raises production cost from \$8,000 to \$10,000. The real loss is \$2,000. The rent is \$12,000. Rent is a transfer between load and generators, not wasted resources. With a 150 MW limit the rent is \$9,000, and with 230 MW it is \$13,800; at 240 MW the constraint stops binding and the rent falls to zero. Prices do not move at all between 150 and 230 MW, because the marginal units stay the same.

**A negative MCC does not mean cheap.** The signs changed from one row of the table to the next. With bus 1 as the reference, every MCC is zero or positive; with bus 3, zero or negative. Know the reference before you read an MCC. What you can compare is the difference between two buses in the same market. For the same reason, the energy components of two markets with different references do not measure the same thing.

**Price can fall outside the range of offers.** In the lab's negative-LMP preset, offers are \$5, \$15 and \$40, load is 400 MW at bus 3, and the limit is 100 MW. The result is $\mu=75$ and LMPs of -10, 15 and 40. Load added at bus 1 relieves the line, so the price there goes negative. No offer is negative.
:::

## Lab

Start with the "Binding line" preset. Move the limit from 150 MW to 240 MW and watch the LMPs hold steady while the rent grows, then everything drop to \$20 once the limit passes 233.33 MW. After that, look at how the MCCs shift in the reference table.

{{lab:lmp-3bara}}

## Where to find it in the data

::: veri
Each ISO publishes the components under its own names.

| System | Report or feed | Fields |
|---|---|---|
| PJM Data Miner 2 (API key required) | `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da`, with `_rt` for real time |
| PJM, constraints | `da_marginal_value`, `rt_marginal_value`, `da_transconstraints` | Binding constraints and shadow prices |
| MISO Market Reports | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_da_exante_lmp.csv`, `YYYYMMDD_rt_lmp_final.csv` | `Node`, `Type`, `Value`, `HE 1` through `HE 24`. `Value` is one of `LMP`, `MCC`, `MLC`. MEC = LMP - MCC - MLC |
| MISO, constraints | `YYYYMMDD_da_bc.xls` | Binding constraints |
| SPP portal | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv`, and by bus `RTBM-LMP-B-*` | `LMP`, `MLC`, `MCC`, `MEC` |
| NYISO MIS | `damlbmp`, `realtime` CSV | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)` |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_HH-HH.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |
| ERCOT | `NP6-788-CD`, `NP6-787-CD`, `NP4-183-CD`; constraints in `NP6-86-CD` | `LMP`, `SCEDTimestamp`, `settlementPoint`, `busName`; for constraints, `shadowPrice`, `constraintName`. No component fields |
| CAISO OASIS | `PRC_LMP`, `PRC_RTPD_LMP`, `PRC_INTVL_LMP`, `PRC_HASP_LMP` | `LMP_TYPE`: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` |

The PJM names come from PJM's Data Miner 2 API guide. The NYISO and CAISO names come from the code of the `gridstatus` client, a secondary source. No live row from those three systems was opened for this lesson. NYISO's reversed congestion sign was tested on EIA's copy of its zone prices. Day-ahead, congestion differed between zones by at least 5 cents in 9,312 hours from January 2024 to June 2025, and in all of them only the reversed sign gave every zone the same energy price. The same holds in 37,327 five-minute real-time intervals of 2025. PJM's LMP rows are versioned; if you do not use `row_is_current=true`, you will double count.

Actual rows, read from the published files on 2026-12-28 (HE means hour ending):

| File | Location | Energy | Congestion | Loss | LMP |
|---|---|---:|---:|---:|---:|
| ISO-NE DA, 2026-11-02 HE18 | `.H.INTERNAL_HUB` | 67.85 | 0.01 | 0.62 | 68.48 |
| MISO DA ex-post, 2026-11-01 HE18 | `INDIANA.HUB` | 60.74 (derived) | 5.72 | 1.90 | 68.36 |
| ISO-NE DA, 2026-10-30 HE18 | `.H.INTERNAL_HUB` | 39.97 | 0.01 | 0.37 | 40.35 |
| MISO DA ex-post, 2026-10-30 HE18 | `INDIANA.HUB` | 69.73 (derived) | 6.47 | 1.14 | 77.34 |

Run three consistency tests. In the 28,968 rows of ISO-NE's 2026-11-02 file, subtracting the three components from the LMP leaves zero, and each hour has a single energy component across all 1,207 locations. In MISO's 2026-11-01 file, all 2,628 nodes give the same MEC for HE18: 60.74. At MISO's `INDIANA.HUB`, the HE18 ex-ante LMP is 68.27 and the ex-post LMP is 68.36, so the two files are not the same thing.

The hub row's loss component also gives an implied sensitivity: $-1.90/60.74=-0.0313$. In other words, injecting 1 MW of energy at this point lowers losses, relative to the reference, by 0.03 MW on average.

SPP's published sample file shows the identity too, but this file, dated 2026-01-30, comes from a test environment, not from market history. At node `CSWS112_WGORLD1`, DA HE01: $26.9317+0.2877+22.5090=49.7284$. In the same hour MEC was 26.93 in the east and 23.45 in the west, a difference of 3.48 \$/MWh. There, the energy component is set by area.

CAISO's day-ahead GHG component averaged about \$2.28/MWh in May 2026 and was only \$0.14 in the midday block (press source). An illustrative row: $30.00+4.50+0.80+2.28=37.58$ \$/MWh.
:::
