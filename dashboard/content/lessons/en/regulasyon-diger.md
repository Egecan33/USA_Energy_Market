---
id: regulasyon-diger
track: rezerv
title: "Regulation in NYISO, MISO and SPP"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "18 CFR 35.28, compensation for frequency regulation service"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(8)"
  - title: "FERC Order No. 755, Docket RM11-7-000, 76 FR 67260, 2011-10-31, yürürlük 2011-12-30"
    url: "https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf"
    section: "76 FR 67270"
  - title: "NYISO Market Services Tariff (MST), Rate Schedule 3, sayfalar yürürlük 2026-09-16"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "2.18 (Regulation Movement, Regulation Movement Multiplier), 15.3.4.1, 15.3.5.1, 15.3.5.2, 15.3.5.4.1, 15.3.5.4.2, 15.3.6.1, 15.3.7"
  - title: "MISO MS-OP-029 r61, Market Settlements 5 Minute Calculation Guide, yürürlük 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.13, D.13.9, D.13.12, D.18, D.21, D.24"
  - title: "MISO MS-OP-031 r51, Post Operating Processor 5 Minute Calculation Guide, yürürlük 2026-12-01"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.9.4 ile D.9.17 arası"
  - title: "MISO BPM-002 r27, Energy and Operating Reserve Markets, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "4.2.3.2.2, 5.2.3"
  - title: "MISO Tariff Schedule 28, Demand Curves, 46.0.0, yürürlük 2026-08-04"
    url: "https://docs.misoenergy.org/miso12-legalcontent/Schedule_28_-_Demand_Curves_for_Operating_Reserve_and_Regulating_Reserve.pdf"
    section: "IV, V"
  - title: "MISO Market Reports, ASM day-ahead ex post MCP, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_expost_damcp.csv"
    section: "MISO Wide, GENREGMCP, HE 1"
  - title: "MISO Market Reports, ASM real-time MCP final, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_rtmcp_final.csv"
    section: "Miso-Wide, GENREGMCP ve REGMILEAGEMCP, HE 1"
  - title: "SPP Integrated Marketplace Protocols, Revision 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "4.1.5, 4.2.2.1.2, 4.2.2.1.4, 4.5.3.2, 4.5.5, 8.2.5"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-17"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "2.6.4, 2.7.4, 2.7.27, 2.7.28"
  - title: "SPP Tariff, Attachment AE 1.1 R, sayfa yürürlüğü 2026-12-15, ER26-1405-001"
    url: "https://sppviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/5TariffSections/11933.pdf"
    section: "Regulation Mileage Operating Tolerance tanımı, s. 4"
  - title: "SPP Markets Public Data Guide and Samples v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-MCP, RTBM-MCP, Regulation Clearing, Mileage Factor, Regulation Performance by MP ve örnek dosyalar"
  - title: "gridstatus nyiso.py (ikincil kaynak, veri seti adları)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py"
    section: "damasp, rtasp"
quiz:
  - q: "In NYISO a resource has a 30 MW day-ahead schedule and a 30 MW real-time schedule. The day-ahead price is 14 dollars and the real-time price is 12 dollars. KPI is 0.80 and the interval is 300 seconds. What is the performance charge in dollars?"
    choices:
      - "6.60"
      - "7.00"
      - "7.70"
      - "92.40"
    answer: 2
    why: "For MW already covered day-ahead, the price is max(14, 12) = 14. The charge is 0.20 × 30 × 1.1 × 14 × 300/3600 = 7.70 dollars. The 6.60 answer uses the real-time price. The 7.00 answer forgets the 1.1 multiplier. The 92.40 answer forgets the duration factor."
  - q: "In MISO a resource carries 20 MW of regulation in all 12 intervals of the hour. The monthly deploy ratio is 0.50. TARGET_REG_MIL is 13 in every interval. RT_REG_MIL_MCP is 1.00 dollar and the same in every interval. What is RT_ADD_REG_MIL_AMT for the hour in dollars?"
    choices:
      - "3.00"
      - "36.00"
      - "120.00"
      - "156.00"
    answer: 1
    why: "The base movement is 20 × 0.50 = 10. The excess is 13 − 10 = 3 in each interval, or 36 for the hour. This amount is not divided by 12, so it is 36 × 1.00 = 36.00 dollars. The 3.00 answer divides by 12 when it should not. The 156.00 answer does not subtract the base: MISO pays only for movement above the base, not for all of it."
  - q: "In one MISO interval, DESIRED_MIL is 10 and ACT_MIL is 6.5. RT_BI_RR is 5 MW/min and the average base point is 300 MW. What is the result of the Failure Mileage Performance Test?"
    choices:
      - "Fails, because 6.5 is below 70 percent of 10"
      - "Passes: MIL_TOL is 4 MW, and 6.5 > 10 − 4 = 6"
      - "Fails: FOLLOW_PER is 0.65, so the penalty is 35 percent"
      - "Passes, because the test runs only hourly"
    answer: 1
    why: "The test needs either of two conditions. The 70 percent condition requires 7 and is not met. The tolerance condition: MIL_TOL = min(1.5 × 5, max(4, 3)) = 4, so the threshold is 6, and 6.5 > 6 is met. For small movements the fixed 4 MW tolerance is what decides. The test runs per interval; the hourly flag comes from four failed intervals in a row."
  - q: "In one SPP interval a resource has 18 MW of RT Reg-Up, a mileage factor of 0.6 and a mileage MCP of 1.20 dollars. Instructed mileage is 14, actual mileage is 13.4 and the tolerance is 5 percent. What is the excess mileage payment in dollars?"
    choices:
      - "0.26"
      - "0.32"
      - "1.40"
      - "3.84"
    answer: 1
    why: "The threshold is 0.95 × 14 = 13.3. 13.4 is above it, so settled mileage is the instructed value, 14, not the actual one. Expected mileage is 18 × 0.6 = 10.8. The excess is 3.2. The payment is 3.2 × 1.20 / 12 = 0.32 dollars. The 0.26 answer uses the actual value. The 3.84 answer forgets to divide by 12."
  - q: "SPP's cleared Reg-Up stack: A 40 MW at 0.80 dollars, B 30 MW at 1.20 dollars, C 30 MW at 2.00 dollars. Deployment priority is equal and the mileage factor is 0.6. What is the RTBM mileage MCP in dollars?"
    choices:
      - "0.80"
      - "1.20"
      - "1.33"
      - "2.00"
    answer: 1
    why: "The expected marginal MW is total cleared × factor = 100 × 0.6 = 60 MW. The 60th MW of the stack falls in B's block, so the MCP is 1.20 dollars. The highest offer (2.00 dollars) applies only when expected deployment exceeds the cleared MW. In MISO, by contrast, the highest offer always sets the price."
---

Regulation (frequency regulation) is the service in which a resource follows the operator's AGC signal within seconds. AGC (automatic generation control) is the automatic control signal that moves the resource up and down. FERC Order 755 (2011) requires the ISOs and RTOs it approves to pay for regulation in two parts: one payment for capacity and one for movement. The rule gives no equation. So NYISO, MISO and SPP meet the same requirement with three different calculations, and the differences are money. NYISO pays for all the movement it instructs and takes poor following back at 1.1 times the price. MISO and SPP build expected movement into the capacity offer and then settle only the deviation from that expectation. In these markets you cannot read a battery's revenue off the price series, and you cannot carry PJM's formula over either. PJM's calculation is in the lesson "Regulation payments: Order 755 and PJM".

## How it works

### The common requirement

18 CFR 35.28(g)(8) requires payment based on the service actually provided. The payment includes a capacity payment that includes the marginal unit's opportunity cost, and a payment for performance that reflects the quantity of service provided while following the signal accurately. The three markets' answers split on three questions:

1. Who sets the price of movement?
2. How is movement measured: requested or actual?
3. What does poor following cost?

### NYISO: all movement is paid, and shortfalls come back at 1.1 times

1. **Bids.** A resource submits two bids: a Regulation Capacity Bid and a Regulation Movement Bid.
2. **Price.** SCUC runs hourly for day-ahead, and RTD runs by interval in real time. SCUC is the unit commitment model and RTD the five-minute dispatch model. The shadow price of the model's regulation constraint (the value of relaxing the constraint by one MW) also includes forgone energy and reserve margin. The Regulation Capacity Market Price is this shadow price minus the marginal resource's movement bid times the Regulation Movement Multiplier.
3. **Why the subtraction.** The shadow price also carries the cost of movement, and movement is paid separately. The subtraction keeps the same dollar from being paid twice. This sentence is our reading; the tariff gives no reason.
4. **Two-settlement.** The day-ahead schedule is paid at the day-ahead price. The real-time deviation is paid or charged at the real-time price.
5. **Movement payment.** In each RTD interval, the price, the instructed movement and the performance multiplier are multiplied together. Movement is measured by what AGC asked for, not by what the resource did.
6. **Performance charge.** If the performance multiplier is below 1, the resource also pays a charge. The charge runs on 1.1 times the capacity price, so the resource pays back more than the revenue it lost.
7. **Energy.** A Generator providing regulation is paid for energy on the lesser of actual energy and the AGC Base Point. A Limited Energy Storage Resource receives net MWh times the hour's time-weighted LBMP (15.3.6.1). LBMP is NYISO's name for LMP.

### MISO: expected movement in the offer, the difference in settlement

1. **Offers.** A resource submits a Regulating Capacity Offer and a Regulating Mileage Offer. The Regulating Reserve Offer range is 0 to 500 dollars.
2. **Clearing offer.** The engine combines the two offers: the capacity offer plus the Regulation Deployment Factor times the mileage offer. The factor is updated every month. This puts the expected cost of movement into the clearing.
3. **Two prices.** The Regulating Reserve MCP (market clearing price) is set day-ahead and in real time. The Regulation Mileage MCP is set "ONLY for the Real-Time market". It is the highest mileage offer among eligible cleared resources.
4. **Capacity settlement.** Day-ahead MW are paid at the day-ahead MCP. In real time only the difference is paid or charged, in five-minute intervals.
5. **Base movement.** In each interval, RT regulation MW are multiplied by the monthly deploy ratio. That base is already counted in the capacity price and gets no separate payment.
6. **The difference.** If Target Regulating Mileage exceeds the base, the excess is paid at the mileage MCP. If it falls short of the base, the missing part (undeployed mileage) is charged at the same price. If that charge pushes the resource below its offer cost, a make-whole payment applies.
7. **Test.** The Failure Mileage Performance Test compares actual movement with desired movement. If a resource fails four intervals in a row, the hourly flag is set. MISO then takes back all of that hour's additional mileage payment and the hour's net regulation capacity credit, and adds a charge on metered output.

### SPP: two directions, two products, actual telemetry

1. **Two products.** Regulation-Up and Regulation-Down are separate products. Each has its own capacity MCP and mileage MCP. The Reg-Up price is the sum of the shadow prices of the reserve steps. Reg-Down sits outside those steps. The step logic is in the lesson "MISO, NYISO and SPP reserve demand curves". PJM made the same split on 2026-12-01.
2. **Offers.** The Regulation-Up Service Offer is the Regulation-Up Offer plus the Mileage Offer times the Mileage Factor. The regulation offer cap is 500 dollars, and the mileage offer floor is zero (8.2.5).
3. **Factor.** Every month SPP publishes a separate factor for each hour of the day, so there are 24 values. The data come from the previous month, and they are published at least 7 days before the new month starts.
4. **Mileage price.** Cleared MW are ranked first by deployment priority, then by mileage offer. The stack is walked up to total cleared MW times the factor. The offer of the resource at that point becomes the RTBM mileage MCP. RTBM is SPP's five-minute real-time market.
5. **Measurement.** Telemetry is read every 4 seconds. The energy ramp and the contingency reserve ramp are subtracted from output. The movement that remains is credited to regulation. Movement against the direction of the instruction counts as negative. The interval total cannot go below zero.
6. **Settlement.** Expected mileage is cleared MW times the factor. Settled mileage is the instructed value inside the tolerance and the actual value outside it. The excess is paid at the mileage MCP, and the shortfall is charged at the same price. Mileage has its own make-whole charge types, `RegUpMileMwp5minAmt` and its Reg-Down twin (Guide 2.7.27, 2.7.28). They credit a resource when its regulation margin does not offset an unused-mileage charge priced above its mileage offer, or the cost of excess mileage priced below it. This lesson does not work them.

### Dates and scope

The rule texts are the versions read on 2026-12-28: NYISO pages effective 2026-09-16, MISO MS-OP-029 r61 effective 2026-11-11, MS-OP-031 r51 effective 2026-12-01, BPM-002 r27 effective 2026-09-30, SPP Protocols v121 2026-11-03, SPP Guide 3.1 2026-09-17. ISO-NE, CAISO and ERCOT have their own regulation rules, and this lesson does not cover them. The Regulation Mileage Operating Tolerance is set at 5% in Attachment AE 1.1 of SPP's tariff (page effective 2026-12-15).

## Calculation

### NYISO

::: formul
$$P^{cap}=SP^{Reg}-Bid^{Move}_{m}\cdot MM,\qquad P^{Move}_i=Bid^{Move}_{m,i}$$

$$Pay^{DA}=P^{cap,DA}\cdot Q^{DA},\qquad Bal_i=(Q^{RT}_i-Q^{DA})\cdot P^{cap,RT}_i\cdot\frac{S_i}{3600}$$

$$Pay^{Move}_i=P^{Move}_i\cdot Move_i\cdot K_{PI,i},\qquad K_{PI,i}=\frac{PI_i-PSF}{1-PSF}$$

$$Charge_i=\Big[(1-K_{PI,i})\,RTRinc_i\,(-1.1)\,P^{RT}_i+(1-K_{PI,i})\,(RTRcap_i-RTRinc_i)\,(-1.1)\max(P^{DA},P^{RT}_i)\Big]\frac{S_i}{3600}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $SP^{Reg}$ | Shadow price of the regulation constraint, including forgone energy and reserve margin | \$/MW | MST 15.3.4.1, 15.3.5.1 |
| $Bid^{Move}_{m}$ | Movement bid of the marginal resource | \$/ΔMW | MST 15.3.4.1 |
| $MM$ | Regulation Movement Multiplier. It comes from the historical relationship between hourly capacity and the movement AGC instructs | ΔMW/MW | MST 2.18 |
| $P^{cap}$ | Regulation Capacity Market Price | \$/MW | MST 15.3.4.1 |
| $P^{Move}_i$ | Real-Time Regulation Movement Market Price | \$/ΔMW | MST 15.3.5.1 |
| $Q^{DA}$, $Q^{RT}_i$ | Day-ahead and real-time capacity schedule | MW | MST 15.3.5.2 |
| $Move_i$ | Instructed movement: the absolute value of the change in energy over six seconds | ΔMW | MST 2.18 |
| $PI_i$ | Performance index, defined in the ISO Procedures | 0 to 1 | MST 15.3.5.4.1 |
| $PSF$ | Payment scaling factor. It starts at zero and rises if system performance deteriorates | none | MST 15.3.5.4.1 |
| $K_{PI,i}$ | Performance multiplier | none | MST 15.3.5.4.1 |
| $RTRcap_i$ | Regulation capacity selected in real time | MW | MST 15.3.5.4.2 |
| $RTRinc_i$ | The part of it above day-ahead | MW | MST 15.3.5.4.2 |
| $S_i$ | Seconds in the interval | s | MST 15.3.5.4.2 |

Tariff 15.3.5.2 writes the balancing amount as price times difference, with no duration factor. Because the price is hourly, we added $S_i/3600$ to the formula. This is our reading.

If $PSF$ rises above zero, the multiplier gets harsher. Example: for $PI=0.90$ and $PSF=0.20$, $K_{PI}=0.70/0.80=0.875$.

### MISO

::: formul
$$Offer^{Reg}_r=Offer^{cap}_r+f\cdot Offer^{mile}_r,\qquad \mathrm{MCP}_{RegMile}=\max_{r\in\text{eligible cleared}}Offer^{mile}_r$$

$$\mathrm{MCP}_{REG}=OR+RS+RR+GOR+GRS$$

$$\mathrm{RT\_REG\_AMT}=\sum_{i}\frac{(\mathrm{RT\_SET\_REG\_MW}_i-\mathrm{DA\_SET\_REG\_VOL})\cdot\mathrm{RT\_REG\_MCP}_i}{12}$$

$$\mathrm{INST\_REG\_MIL}_i=\max(\mathrm{INST\_TOT\_MIL}_i-\mathrm{INST\_ENG\_MIL}_i,\ 0),\qquad \mathrm{TARGET\_REG\_MIL}_i=\min(\mathrm{INST\_REG\_MIL}_i,\ \mathrm{DESIRED\_MIL}_i)$$

$$\mathrm{ADD\_REG\_MIL\_VOL}_i=\max(\mathrm{TARGET\_REG\_MIL}_i-\mathrm{RT\_SET\_REG\_MW}_i\cdot R,\ 0)$$

$$\mathrm{REG\_MIL\_UNDP\_VOL}_i=\max(\mathrm{RT\_SET\_REG\_MW}_i\cdot R-\mathrm{TARGET\_REG\_MIL}_i,\ 0)$$

$$\mathrm{RT\_ADD\_REG\_MIL\_AMT}=\sum_i\mathrm{ADD\_REG\_MIL\_VOL}_i\cdot\mathrm{RT\_REG\_MIL\_MCP}_i$$

$$\mathrm{REG\_MIL\_UNDP\_AMT}=\sum_i\mathrm{REG\_MIL\_UNDP\_VOL}_i\cdot\mathrm{RT\_REG\_MIL\_MCP}_i$$

$$\mathrm{RT\_ASM\_REG}_{CPN}=-\mathrm{RT\_REG\_AMT}-\mathrm{RT\_ADD\_REG\_MIL\_AMT}+\mathrm{REG\_MIL\_UNDP\_AMT}-\mathrm{RT\_MIL\_TOT\_MWP}$$
:::

The test formulas work per interval:

::: formul
$$\text{Pass}\iff \mathrm{ACT\_MIL}_i>0.7\cdot\mathrm{DESIRED\_MIL}_i\ \ \text{or}\ \ \mathrm{ACT\_MIL}_i>\mathrm{DESIRED\_MIL}_i-\mathrm{MIL\_TOL}$$

$$\mathrm{MIL\_TOL}=\min\big(1.5\cdot\mathrm{RT\_BI\_RR},\ \max(4\text{ MW},\ 0.01\cdot\mathrm{AVG\_BP})\big)$$

$$\mathrm{FOLLOW\_PER}_i=\begin{cases}1 & \mathrm{FMPTF}_i=0\\ \max\Big(\min\big(\tfrac{\mathrm{ACT\_MIL}_i}{\mathrm{DESIRED\_MIL}_i},1\big),0\Big) & \mathrm{FMPTF}_i=1\end{cases}$$

$$\mathrm{MIL\_CHARGE\_AMT}_i=\mathrm{RT\_REG\_MIL\_MCP}_i\cdot\mathrm{ADD\_REG\_MIL\_VOL}_i\cdot(1-\mathrm{FOLLOW\_PER}_i)$$

$$\mathrm{RT\_ASM\_EXE\_DFE\_DEP\_MIL\_HR}=\sum\mathrm{RT\_ADD\_REG\_MIL\_AMT}\cdot\mathrm{FMPTF\_HRLY}+\sum\mathrm{MIL\_CHARGE\_AMT}\cdot(1-\mathrm{FMPTF\_HRLY})$$

$$\mathrm{RT\_ASM\_EXE\_DFE\_DEP\_REG\_HR}=\big[\max(\mathrm{DA\_SET\_REG\_VOL}\cdot\mathrm{DA\_REG\_MCP}+\mathrm{RT\_REG\_AMT}+STR,\ 0)+G\cdot\max(CR,0)\big]\cdot\mathrm{FMPTF\_HRLY}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $f$ | Regulation Deployment Factor. The ratio of average deployed mileage per interval to cleared capacity, converted to hourly by multiplying by 12. Monthly | ΔMW/MW, hourly | BPM-002 4.2.3.2.2 |
| $R$ | `REG_MIL_DPL_RATIO`. The market-wide average, per interval, of target mileage over RT regulation MW. Computed from the 15th of the previous month to the 15th of this month | ΔMW/MW, per interval | MS-OP-031 D.9.11 |
| $Offer^{cap}$ | Regulating Capacity Offer | \$/MWh | BPM-002 4.2.3.2.2 |
| $Offer^{mile}$ | Regulating Mileage Offer | \$/MW of movement | BPM-002 4.2.3.2.2 |
| $OR, RS, RR$ | Shadow prices of the Operating Reserve, Regulating plus Spinning, and Regulating Reserve constraints | \$/MW | BPM-002 5.2.3 |
| $GOR, GRS$ | Shadow prices of the generation-based minimum constraints | \$/MW | BPM-002 5.2.3 |
| `RT_SET_REG_MW` | Regulation cleared in the interval | MW | MS-OP-029 D.18.1 |
| `DA_SET_REG_VOL` | Day-ahead regulation for the hour | MW | MS-OP-029 D.18.1 |
| `RT_REG_MCP` | Real-time Regulating Reserve MCP | \$/MWh | MS-OP-029 D.18.1 |
| `RT_REG_MIL_MCP` | Real-time mileage MCP | \$/MW | MS-OP-029 D.18.1 |
| `INST_TOT_MIL`, `INST_ENG_MIL` | Total movement of the ramped setpoint, and the part due to energy and contingency | MW | MS-OP-031 D.9.5 |
| `DESIRED_MIL` | The movement the resource can make at its own ramp rate, starting from telemetry at the beginning of the interval | MW | MS-OP-031 D.9.4 |
| `ACT_MIL` | Movement toward the setpoint is positive, movement away is negative. 4-second telemetry, corrected for ICCP latency | MW | MS-OP-031 D.9.7 |
| `RT_BI_RR` | The resource's ramp rate | MW/min | MS-OP-031 D.9.4 |
| `AVG_BP` | Average base point | MW | MS-OP-031 D.9.8 |
| `FMPTF` | Interval test flag. 1 if the interval fails. On a failed interval `FOLLOW_PER` is 0 when `DESIRED_MIL` is below 0.01 or `ACT_MIL` is not positive | 0 or 1 | MS-OP-031 D.9.8 |
| `FMPTF_HRLY` | Hourly test flag. 1 if 4 intervals in a row fail | 0 or 1 | MS-OP-031 D.9.9 |
| `DA_REG_MCP` | Day-ahead Regulating Reserve MCP | \$/MWh | MS-OP-029 D.24.1 |
| $STR$ | The hour's net short-term reserve credit. Zero if the resource cleared none | \$ | MS-OP-029 D.24.2 |
| $G$ | The resource's metered injection in the hour, written here as a positive number | MWh | MS-OP-029 D.24.1 |
| $CR$ | `MISO_ASM_EXE_DFE_DEP_RT`: the market's net regulation and short-term reserve cost for the hour, divided by the withdrawal volume that carries it | \$/MWh | MS-OP-029 D.24.2 |
| `RT_MIL_TOT_MWP` | Make-whole for undeployed mileage. The part of the potential payment above the unused net positive margin | \$ | MS-OP-029 D.18.2 |

The additional mileage payment comes from an uplift pool, the Real-Time Total Mileage Uplift (MS-OP-029 D.13.9). The test penalty goes into the same pool. The pool is part of the Real-Time Revenue Neutrality Uplift, which is spread by load ratio share, exports included (D.13, D.13.12). The undeployed charge and the mileage make-whole take another route: they go into the regulation cost distribution, which load pays by Reserve Zone (D.21).

The hourly flag is not the only trigger for the capacity clawback. The same formula applies when the Failure to Follow Dispatch flag is set and there is no excessive energy exemption (D.24.2).

### SPP

The notation below is for Reg-Up; Reg-Down works the same way. $t$ counts 4-second samples. The compact form of the mileage formula is ours.

::: formul
$$Offer^{Svc}_r=Offer^{up}_r+F_h\cdot Offer^{mile}_r$$

$$O^{Reg}_t=O^{tele}_t-O_0-\frac{t\,\Delta E}{75}-\frac{t\,\Delta CR}{150}$$

$$M^{act}_i=\max\Big(0,\ \sum_t d_t\,(O^{Reg}_t-O^{Reg}_{t-1})\Big)$$

$$M^{set}_i=\begin{cases}M^{inst}_i & M^{act}_i\ge(1-\tau)\,M^{inst}_i\\ M^{act}_i & \text{otherwise}\end{cases}$$

$$Q^{un}_i=\max(0,\ Q^{RT}_iF_i-M^{set}_i),\qquad Q^{ex}_i=\min(0,\ Q^{RT}_iF_i-M^{set}_i)$$

$$A^{un}_i=\frac{Q^{un}_iP^{mile}_i}{12},\qquad A^{ex}_i=\frac{Q^{ex}_iP^{mile}_i}{12}$$

$$\mathrm{RtRegUp5minAmt}_i=-\Big(\frac{P^{up}_i\,(Q^{RT}_i-Q^{DA})}{12}-A^{un}_i-A^{ex}_i\Big),\qquad \mathrm{DaRegUpHrlyAmt}=-P^{up,DA}\,Q^{DA}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $F_h$, $F_i$ | Regulation-Up Mileage Factor. Total mileage, computed from the ramped setpoint, divided by system Reg-Up clearing, averaged from interval to hour and from hour to month. 24 values | ratio | Protocols 4.2.2.1.4, Guide 2.7.4 |
| $O^{tele}_t$, $O_0$ | Telemetered output and initial output | MW | Protocols 4.5.5 |
| $\Delta E$ | Change in the Energy Dispatch Instruction. 75 is the number of 4-second samples in five minutes | MW | Protocols 4.5.5(1)(a)(i) |
| $\Delta CR$ | Contingency reserve deployment. 150 is the number of samples in ten minutes | MW | Protocols 4.5.5(1)(a)(ii) |
| $d_t$ | Direction of the instruction at that sample. Movement the other way becomes negative mileage | +1 or −1 | Protocols 4.5.5(3)(a) |
| $M^{act}_i$, $M^{inst}_i$ | Actual and Instructed Regulation-Up Mileage | MW | Guide 2.7.4 |
| $\tau$ | Regulation Mileage Operating Tolerance, 5% | percent | Attachment AE 1.1, Guide 2.7.4 |
| $Q^{RT}_i$, $Q^{DA}$ | RT and day-ahead cleared Reg-Up | MW | Guide 2.7.4 |
| $P^{up}_i$ | Reg-Up MCP, zonal | \$/MW | Protocols 4.5.3.2 |
| $P^{mile}_i$ | RTBM Expected Regulation-Up Mileage MCP | \$/MW | Protocols 4.5.3.2(3) |
| $Q^{ex}_i$ | Excess quantity. It is negative by definition, so subtracting it in the formula makes a payment | MW | Guide 2.7.4 |

In SPP's formula a positive number is a charge and a negative one is a credit. When the energy and regulation instructions point in opposite directions, they are tracked separately and not netted. Mileage can build up even if output does not move at all (4.5.5(3)(b)). You will see this in the example.

The mileage MCP rule: if expected deployment does not exceed cleared MW, the price is the offer at the point in the stack equal to total cleared times the factor. If it does, the price is the highest offer among the cleared resources.

### The capacity price in scarcity

When supply is short, the capacity price comes from the demand curve.

| Market | Curve | Source |
|---|---|---|
| NYISO | Shortage of $d$ MW against the hourly target: 25 dollars for 0 ≤ d < 25, 525 dollars for 25 ≤ d < 80, 775 dollars for d ≥ 80. Nothing is bought above the target | MST 15.3.7 |
| MISO | Regulating Reserve curve: max(100 dollars, the monthly peaker price). Regulating plus Spinning: 98 dollars for any shortage since 2026-08-04; the old 65 dollar step for the first 10 percent is gone. The MCP is the sum of these prices | Tariff Schedule 28 IV, V; BPM-002 5.2.3 |
| SPP | $P^{RegUp}=\min\big(600,\ \max[MC\cdot I_{cap},\ F^{Reg}\cdot B]\big)$. $MC\cdot I_{cap}$ is the marginal resource's clearing cost and applies only in capacity scarcity. $F^{Reg}$ runs from 1 to 5 with the size of the shortage; above 90 percent the price is 600 dollars. $B$ is the Regulation Base Demand Price, calculated monthly from the last three months of offers | Protocols 4.1.5 |

### The three markets and PJM side by side

| Question | NYISO | MISO | SPP | PJM |
|---|---|---|---|---|
| Movement price | Marginal movement bid | Highest offer among eligible cleared resources | Offer at the expected-movement point | Highest adjusted offer |
| Directions | One product | One product | Up and Down separate | Up and Down separate since 2026-12-01 |
| Movement paid | All instructed movement | Above the base | Deviation from expected | All of it, through the ratio |
| Movement measure | Instruction | Target (the lesser of the instruction and what is achievable) | Instruction inside the tolerance, actual outside it | Instruction |
| Score applied to capacity | Not directly; through the charge | No | No | Yes, multiplied by the score |
| Cost of poor following | $(1-K)$ times 1.1 times the price | Undeployed movement, test penalty, clawback of mileage and capacity credit | Undeployed movement, the tolerance cliff | Less credit, zero below 25 percent |

::: dikkat
**MISO's sign is reversed.** In MISO a positive amount is a charge and a negative amount is a credit. That is why the formula has minus signs. If `RT_ASM_REG` looks positive, the resource paid for that hour. SPP uses the same sign. NYISO's performance charge, by contrast, is written directly as a negative number.

**Dividing by 12 depends on the market.** MISO divides the capacity difference by 12 but not the mileage amount. SPP divides both. If you compute one with the other's rule, mileage revenue is off by a factor of 12.

**$f$ and $R$ are not the same number.** MISO's Deployment Factor is hourly, and the deploy ratio is per interval. Under BPM-002 the factor is 12 times the interval average. $f$ goes into the clearing offer and $R$ into settlement.

**In NYISO the price series does not tell you the movement.** The published capacity price already has the marginal movement cost taken out. Adding the capacity and movement prices together and calling it "the regulation price" is wrong, because their units differ.

**MISO's public price files are not settlement data.** The headers of both `asm_rtmcp_prelim` and `asm_rtmcp_final` say "Not settlement quality data". Hours are EST and do not shift for daylight saving time.
:::

## Example

::: ornek
**This is an example.** All inputs in the NYISO part are made up. In the MISO part only three prices are real: 2026-10-30, HE 1 (hour ending 1, 00:00 to 01:00 EST), MISO-wide. The ratio, MW and movements are made up. In the SPP part only the Protocols' own examples are real; the other inputs are made up. The calculations were run in Python.

### NYISO: one RTD interval

Inputs: 30 MW day-ahead at \$14. The real-time schedule is 30 MW at \$12. The movement price is \$0.30. Instructed movement is 40 ΔMW. The interval is 300 seconds. $PI=0.90$, $PSF=0$. $MM=2$ is an assumption.

**Step 1. Where the price comes from.** If the shadow price is 14.60, the capacity price is $14.60-0.30\times 2=14.00$. If it is 12.60 in real time, the price is $12.60-0.30\times 2=12.00$.

**Step 2. The multiplier.** $K_{PI}=(0.90-0)/(1-0)=0.90$.

**Step 3. Capacity.** The interval is worth $30\times 14\times 300/3600=35.00$ dollars. The schedules match, so there is no balancing.

**Step 4. Movement.** $0.30\times 40\times 0.90=10.80$ dollars.

**Step 5. Charge.** $RTRinc=0$. $(1-0.90)\times 30\times(-1.1)\times\max(14,12)\times 300/3600=-3.85$ dollars.

**Step 6. Total.** $35.00+10.80-3.85=41.95$ dollars. With perfect following it would be 47.00 dollars.

| $K_{PI}$ | Capacity | Movement | Charge | Net |
|---:|---:|---:|---:|---:|
| 1.0 | 35.00 | 12.00 | 0.00 | 47.00 |
| 0.9 | 35.00 | 10.80 | −3.85 | 41.95 |
| 0.7 | 35.00 | 8.40 | −11.55 | 31.85 |
| 0.5 | 35.00 | 6.00 | −19.25 | 21.75 |
| 0.0 | 35.00 | 0.00 | −38.50 | −3.50 |

Look at the last row. A resource that does not follow at all pays on net, because the charge is 1.1 times the capacity value. In the same interval, at $K=0.9$ the charge is 11 percent of the capacity value.

**Change: 35 MW in real time.** Balancing is $5\times 12\times 300/3600=5.00$ dollars. The charge has two parts. The extra 5 MW at the real-time price: $0.1\times 5\times(-1.1)\times 12\times 300/3600=-0.55$. The other 30 MW at the higher price: $-3.85$. The total charge is $-4.40$, and the net is $35.00+5.00+10.80-4.40=46.40$ dollars.

### MISO: one hour, real prices

Prices: day-ahead `GENREGMCP` \$18.98, real-time final \$15.47, `REGMILEAGEMCP` \$0.99. Settlement uses interval prices; here we use the same hourly price in all 12 intervals. $R=0.25$ is an assumption, so $f=12\times 0.25=3$.

**Step 1. Clearing offer.**

| Resource | Capacity | Mileage | Total with $f$ | Status |
|---|---:|---:|---:|---|
| A | 12.00 | 0.50 | 13.50 | Cleared |
| B | 13.00 | 0.99 | 15.97 | Cleared |
| C | 9.00 | 3.50 | 19.50 | Not cleared |

C has the cheapest capacity offer, but its mileage offer keeps it out. The mileage MCP is the highest among the cleared resources: 0.99. C's 3.50 does not set the price.

**Step 2. Capacity.** The unit cleared 50 MW day-ahead and 40 MW in every real-time interval.

- Day-ahead credit: $50\times 18.98=949.00$ dollars.
- $\mathrm{RT\_REG\_AMT}=12\times(40-50)\times 15.47/12=-154.70$ dollars.

**Step 3. Base.** $40\times 0.25=10$. In each interval, 10 of movement is already included in capacity.

**Step 4. Case A: the base is exceeded.** Target is 11 in 10 intervals and 10 in 2 intervals. `ADD_REG_MIL_VOL` sums to 10, and `REG_MIL_UNDP_VOL` is zero.

- Additional mileage: $10\times 0.99=9.90$ dollars.
- `RT_ASM_REG` in MISO's sign: $154.70-9.90=+144.80$. So the hour is a charge.
- Net: $949.00-144.80=804.20$ dollars, before make-whole.

**Step 5. Case B: four intervals below the base.** Target is 11 in 8 intervals and 9 in 4. Additional is 8, undeployed is 4.

- Additional mileage 7.92 dollars, undeployed 3.96 dollars.
- `RT_ASM_REG`: $154.70-7.92+3.96=+150.74$.
- Net: 798.26 dollars, before make-whole.

**Step 6. Test.** `DESIRED_MIL` 11, `ACT_MIL` 6, `RT_BI_RR` 5 MW/min, `AVG_BP` 300 MW.

- `MIL_TOL` $=\min(7.5,\ \max(4,\ 3))=4$.
- The 70 percent threshold is 7.7 and the tolerance threshold is 7. Actual 6 clears neither, so the interval fails. Actual 8 would have passed.
- `FOLLOW_PER` $=6/11=0.5455$.
- If the additional volume in that interval is 1, the penalty is $0.99\times 1\times 0.4545=0.45$ dollars.

If four intervals in a row fail, the interval penalty drops out and all of the hour's additional mileage is taken back. In Case A that is 9.90 dollars, and the net falls to 794.30 dollars. The hourly flag also takes back the capacity credit: $\max(949.00-154.70,\ 0)=794.30$ dollars. The unit is left with 0.00 dollars for the hour, before the $G\cdot CR$ charge on its metered output, which we do not compute here.

### SPP: measurement, price, settlement

**Step 1. The Protocols' example.** Start at 100 MW, energy instruction +50 MW, contingency deployment 10 MW.

- Energy ramp $50/75=0.6667$ MW per sample. Reserve ramp $10/150=0.0667$ MW per sample.
- Expected movement is 0.7333 MW. At the first sample output is 100.9 MW.
- Regulation output is 0.1667 MW. The Protocols round it and print .16.

**Step 2. The Protocols' table of opposing instructions.** Energy instruction −15 MW, Reg-Up instruction +15 MW. Output stays flat at 300 MW.

| Sample | Ramped energy | Telemetry | Reg-Up output | Mileage |
|---:|---:|---:|---:|---:|
| 0 | 300.0 | 300 | 0.0 | 0.0 |
| 1 | 299.8 | 300 | 0.2 | 0.2 |
| 2 | 299.6 | 300 | 0.4 | 0.2 |
| 3 | 299.4 | 300 | 0.6 | 0.2 |
| 4 | 299.2 | 300 | 0.8 | 0.2 |

Over four samples 0.8 MW of mileage builds up. The plant never moved.

**Step 3. Clearing offer.** Reg-Up offer \$9, mileage offer \$1.20, factor 1.5: $9+1.5\times 1.20=10.80$ dollars/MW.

**Step 4. Mileage MCP.** The cleared stack is A 40 MW at \$0.80, B 30 MW at \$1.20, C 30 MW at \$2.00. Deployment priority is equal.

- Factor 0.6: expected 60 MW, inside the 100 MW cleared. The 60th MW is in B, so the MCP is 1.20.
- Factor 1.5: expected 150 MW, more than was cleared. The highest offer applies, so the MCP is 2.00.

**Step 5. Settlement, one interval.** Day-ahead 20 MW, RTBM 18 MW, Reg-Up MCP \$12, mileage MCP \$1.20, factor 0.6, instructed 14, tolerance 5 percent. Expected is $18\times 0.6=10.8$. The tolerance threshold is $0.95\times 14=13.3$. The capacity difference is $12\times(18-20)/12=-2.00$ dollars.

| Actual | Settled | Excess | Unused | Mileage amount | Formula result | Effect on the resource |
|---:|---:|---:|---:|---:|---:|---:|
| 13.50 | 14.00 | −3.20 | 0.00 | 0.32 paid | +1.68 | −1.68 |
| 13.30 | 14.00 | −3.20 | 0.00 | 0.32 paid | +1.68 | −1.68 |
| 13.29 | 13.29 | −2.49 | 0.00 | 0.25 paid | +1.75 | −1.75 |
| 11.00 | 11.00 | −0.20 | 0.00 | 0.02 paid | +1.98 | −1.98 |
| 9.00 | 9.00 | 0.00 | 1.80 | 0.18 charged | +2.18 | −2.18 |

Look at the jump between 13.30 and 13.29. A 0.01 MW difference cuts settled mileage by 0.71 MW. The tolerance is a cliff.
:::

## Where to find it in the data

::: veri
**MISO.** The marketreports files need no login. Day-ahead is `YYYYMMDD_asm_expost_damcp.csv`. Real-time is `YYYYMMDD_asm_rtmcp_prelim.csv` at first and `YYYYMMDD_asm_rtmcp_final.csv` later. Columns: node or zone, `MCP Type`, then `HE 1` through `HE 24`, in EST. The regulation rows are `GENREGMCP`, `DEMREGMCP` and `SERREGMCP`. `REGMILEAGEMCP` is only in the real-time file. Once the final file is posted, the prelim address for that day returns 404: on 2026-12-28 that was so for 2026-10-30 and 2026-12-20, while 2026-12-26 still had only the prelim. The 18.98 in the example is from the day-ahead file, and 15.47 and 0.99 are from the final real-time file, read on 2026-12-28. The offer files `_asm_da_co.zip` and `_asm_rt_co.zip` come about 90 days late: on 2026-12-28 the newest was 2026-09-29. Resource-level `RT_ASM_REG` and `RT_ASM_EXE_DFE_DEP` are settlement statement charge types, not public files. The monthly `REG_MIL_DPL_RATIO` is published on the MISO site; we did not find its page.

**SPP.** The Marketplace portal has `DA-MCP` and `RTBM-MCP` by Reserve Zone, hourly and 5-minute. In the Data Guide's sample files the regulation columns are `RegUP` and `RegDN` in `DA-MCP`, and `RegUPService`, `RegDNService`, `RegUpMile` and `RegDNMile` in `RTBM-MCP`. `RTBM-MCP` also has a `BAA` column with the balancing area, `SPP` or `SWPW`. `MILEAGE_FACTOR.csv` carries the hourly factors by balancing area and is overwritten in place, so you have to keep the history yourself. Data Guide v36 (2026-09-17) also lists Regulation Clearing reports for day-ahead and RTBM. `Regulation Performance by MP` masks participant names. Charge types such as `RtRegUp5minAmt` and `RtRegUpExcessMile5minAmt` are on the settlement side. `portal.spp.org` itself did not open from here on 2026-12-28.

**NYISO.** The datasets are `damasp` (day-ahead, hourly) and `rtasp` (real-time, 5-minute). The names come from a secondary source. `mis.nyiso.com` did not open from here on 2026-12-28, so the columns are not verified. We found no public series for $MM$ or for resource-level $PI$.
:::
