# Audit: lesson claims with an ERCOT, NYISO, CAISO or CPUC source (issue #3)

Audited 2026-12-28. Lessons: `ercot-kitlik`, `uzlasma-araligi`, `muzayedesiz-yeterlilik`,
`teklif-siniri-negatif`, `piyasa-haritasi`, `ppa`, `nyiso-isone-veri`, `lmp-dogrulama`,
`gridstatus`, `veri-haritasi`, `surum-saat-tuzaklari`. No lesson was edited.

The last four sections answer questions from the session that edits the lessons. The first three touch
`gazdan-lmp-ye`, `gaz-gunu`, `iletim-bedeli`, `nyiso-isone-kapasite`, `uzlasma-takvimi`, `piyasa-takvimi` and
`scuc-sced`, which are outside the list above. The fourth covers storage in California's Slice of Day test,
for `muzayedesiz-yeterlilik`.

## Method

- Every document was downloaded on 2026-12-28 from the operator's own site, with a plain request
  and no sign-in, and read from its own text. Quotes are a few words at most.
- Verdicts are "right", "wrong, should be ..." or "could not open". "Right" can carry a limit in the
  note. Claims a lesson marks as "not read" are answered under "Open points now answered".
- The ERCOT protocols are Word files. Section 2 and 4 pages are the printed footers. For Section 6
  the page is the one in the file's own contents list, which runs a few pages ahead of the footer in
  the converted copy. Use the section and paragraph number to find a passage. "PDF p." is the page of
  the file.
- The ASDC numbers were recalculated in Python from the protocol formula. They match ERCOT's own
  points within $0.005 over 10,703 points at a VOLL of $5,000 and 10,750 points at $2,000.

## Hosts

| Host | Result on 2026-12-28 |
|---|---|
| www.ercot.com, developer.ercot.com | Open |
| www.nyiso.com, mis.nyiso.com | Open. For `mis` only https was reachable from here |
| www.caiso.com, bpmcm.caiso.com | Open. `bpmcm` holds the Business Practice Manuals |
| www.cpuc.ca.gov, docs.cpuc.ca.gov | Open, after the owner allowed them later the same day |

The first attempt was refused by the session's own network settings, not by the operators. The owner
then approved an environment that allows these hosts.

## Limits

- No market data was fetched, and nothing at all from CAISO OASIS. Claims that need a data row were
  not tested. For MIS only the index pages were read, not the files they list.
- ERCOT's report NP6-576-ER, the table of LOLP parameters by season and time block, now answers
  "Product Not Found".
- NYISO's `Summer-2026-ICAP-Market-Parameters.pdf` was not found on the Installed Capacity page.
- Rules marked "upon system implementation" in the protocols are not in force yet.

## Result

| Lesson | Right | Wrong | Could not open |
|---|---:|---:|---:|
| `ercot-kitlik` | 9 | 5 | 1 |
| `uzlasma-araligi` | 3 | 0 | 0 |
| `muzayedesiz-yeterlilik` | 4 | 3 | 0 |
| `teklif-siniri-negatif` | 1 | 2 | 0 |
| `piyasa-haritasi` | 3 | 1 | 0 |
| `ppa` | 1 | 0 | 0 |
| `nyiso-isone-veri` | 2 | 2 | 0 |
| `lmp-dogrulama` | 1 | 0 | 0 |
| `gridstatus` | 1 | 0 | 0 |
| `veri-haritasi` | 1 | 0 | 0 |
| `surum-saat-tuzaklari` | 1 | 2 | 0 |

## Sources and revisions

| Source | Revision or date |
|---|---|
| [ERCOT Nodal Protocols, Section 2][np2] | December 1, 2026 |
| [ERCOT Nodal Protocols, Section 4][np4] | December 1, 2026 |
| [ERCOT Nodal Protocols, Section 6][np6] | December 1, 2026 |
| [ERCOT Nodal Protocols, Section 9][np9] | December 1, 2026 |
| [NPRR1269][n1269], [NPRR1309][n1309], [NPRR1315][n1315] PUCT Reports | 2025-05-15, 2026-07-09, 2026-07-09 |
| Status pages of NPRR [1290][i1290], [1309][i1309], [1310][i1310], [1315][i1315], [1323][i1323] | Read 2026-12-28 |
| [AORDC regression parameters][aordc] and [ASDC tool][asdc], linked from the [RTC+B task force page][rtcbtf] | 2025-09-22 and 2025-10-08 |
| [ORDC methodology][ordc], zip with a Word file | October 1, 2024 |
| [2026 Biennial Report on ORDC and ASDC][bien] | 2026-11-04, 59 PDF pages |
| [Settlement deck, energy and PTP obligations][ptp] | Created 2024-09-09, 87 pages |
| [Settlement deck, CRR][crr] | Created 2026-09-15, 76 pages |
| [Market notice M-C110525-01][notice] | 2025-11-05 |
| [NYISO LBMP deck][lbmp] | File date 2026-10-06, 77 pages |
| [NYISO demand curve model][nydc] | Created 2026-06-22, 1 page |
| [CAISO comments, R.23-10-011][caisora] | 2025-06-11, 17 pages |
| CAISO tariff, [Section 39][s39], [Section 30][s30], [Appendix A][appa] | 2026-05-01, 2026-05-01, 2026-05-29 |
| CAISO tariff, [Section 11][s11], [Section 34][s34], [Section 35][s35] | 2026-07-22, 2026-05-01, 2026-05-01 |
| CAISO tariff, [Section 29][s29], [Section 33][s33] | 2026-09-11 |
| [FERC order in ER26-1294][o1294], [waiver ER26-3104][o3104], [waiver ER27-230][o230] | 2026-04-08, 2026-08-25, 2026-11-20 |
| [CAISO EDAM report for October 2026][edamoct] | 250 PDF pages |
| [CAISO BPM for Market Instruments][bpmmi] | v96, 2026-12-07 |
| [ERCOT Verifiable Cost Manual][vcm] | December 1, 2026 |
| [NPRR1172 status page][i1172] | Read 2026-12-28 |
| [PUCT Project 58000, proposal for publication][pfp] | For the meeting of 2026-07-09, 37 pages |
| [ERCOT SB 6 status deck][sb6] | September 2026, 34 pages |
| [ERCOT data center report][dcr] | 2026-12-10 |
| CPUC Resource Adequacy and Slice of Day Guide, [2026][g26] and [2027][g27] | Issued 2025-09-23, 78 pages; issued 2026-09-18, 72 pages |
| CPUC Showing Template User's Guide, [revision 36][ug36] and [revision 39][ug39] | 2025-09-23 and 2026-09-18, 61 pages each |
| CPUC Showing Template, [revision 36][t36] and [revision 39][t39] | Same releases. Formulas read from the file; no macro was run |
| CPUC decisions [D.22-06-050][d22], [D.23-04-010][d23], [D.25-06-048][d25], [D.26-07-008][d26] | 2022-06-23, 2023-04-06, 2025-06-26, 2026-07-02 |
| [Appendix A to D.26-07-008][lfa], load forecast process | File date 2026-07-09, 13 pages |
| [2027 demand forecast instructions][ins27] | File date 2026-03-04, 3 pages |

## `ercot-kitlik`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| `RT15MinPriceAdders` carries RTRDPA, RTRDPRU, RTRDPRD, RTRDPRRS, RTRDPECRS, RTRDPNS | [EWS page][rt15] | right | |
| `RTSCEDPriceAdders` carries System Lambda, one adder for energy and one per reserve product | [EWS page][rtsced] | right | The page shows them only in an XML example. The protocols define the terms in 6.7.2.2 to 6.7.2.6 |
| RTC+B went live 2025-12-05 with new reports NP4-212-CD, NP4-412-CD and a renamed NP6-323-CD | [Release notes][rel], 2025-R11, Dec 05, 2025 | right | |
| Report types 13221, 24893 (lesson source: client code) | Product pages of [NP6-323-CD][p323], [NP4-212-CD][p212], [NP4-412-CD][p412] | right | 13221, 24893 and 24885. ERCOT's own pages can replace the client code as the source |
| Real-time AS charges are in Protocols §6.7.5 and §6.7.6 | [Section 6][np6], contents and pp. 6-317 to 6-343 | wrong, should be §6.7.1, §6.7.2 (6.7.2.1 to 6.7.2.8) and §6.7.3 | No 6.7.5 or 6.7.6 exists in the files of 2025-12-05 or 2026-12-01. The [notice][notice] of 2025-11-05 still uses older numbers. Formulas are below |
| Net real-time payment for an award is (real-time award − day-ahead award) × real-time MCPC / 4 | [Section 6][np6], 6.7.2.2(1), p. 6-323; 6.6.1.6(1), p. 6-151 | right | Complete only for a resource award. Self-arranged quantities and AS trades are extra terms, and the MCPC includes the reliability deployment adder |
| RDPA is the pricing-run price minus the dispatch price ("the sign is an interpretation") | [Section 6][np6], 6.5.7.3.1(2)(o) and (p), section from p. 6-78 | right | The text says "positive difference". In firm load shed under EEA Level 3 the adder is VOLL minus the SCED price |
| ECRS and Non-Spin curves have a $15 floor (NPRR1269) | [Section 4][np4], 4.4.12(9), p. 4-84; [NPRR1269][n1269] | right | $15 per MW per hour, for every ASDC, and only for the part of the curve that covers the AS Plan. Reg-Up and RRS already stop at $250 and $100, so it matters for ECRS and Non-Spin |
| The AORDC is "defined out to 10,000 MW" | [Section 4][np4], 4.4.12(6), pp. 4-80 to 4-81; [ERCOT points][aordc] | wrong, should be: it runs until its price reaches $0.01/MWh, which is 10,702 MW at a VOLL of $5,000 and 10,749 MW at $2,000 | 10,000 MW is a filter on the historical intervals used for the regression |
| The gap to 10,000 MW goes to NSRS: max(10,000 − ΣAS Plan, 0) | [Section 4][np4], 4.4.12(7)(b)(iv); [ASDC tool][asdc] | wrong, should be: every remaining 1 MW step priced above $0.01 goes to Non-Spin | In ERCOT's tool a plan of 9,453 MW leaves 1,250 MW, not 547, priced from about $0.37 down to $0.01 and not at the floor. The lesson's 8,600 MW plan would leave about 2,100 MW, not 1,400. This also changes the quiz explanation |
| The four up-reserve curves must sum to the AORDC | [Section 4][np4], 4.4.12(4), (7), pp. 4-80 to 4-82 | wrong, should be: true only above the Minimum Contingency Level of 3,000 MW | Inside the first 3,000 MW the curves start above VOLL: Reg-Up VOLL + 4,052, RRS VOLL + 2,051, ECRS VOLL + 50, Non-Spin VOLL |
| μ' = 0.5μ and σ' = 0.707σ for the first half hour | [2026 biennial report][bien], PDF p. 54 | right | |
| X = 2,000 MW and VOLL $9,000, "as of 2017" | [2026 biennial report][bien], PDF p. 54; [ORDC methodology][ordc] §4.1, §4.2 | right | Right for 2017. Both changed on 2022-01-01, to 3,000 MW and $5,000. The last ORDC also shifted μ by 0.5σ |
| Capped and uncapped prices are both published since 2026-08-27 | Status pages of [NPRR1290][i1290] and [NPRR1323][i1323]; [Section 6][np6], 6.5.7.3(14)(d) | wrong, should be 2026-08-28 | That is the effective date of NPRR1290 Phase 2 and of NPRR1323. The lesson's source is a client changelog |
| LOLP μ and σ by season and time block, latest values | NP6-576-ER, "Product Not Found" | could not open | See "Last ORDC parameters" for what ERCOT still publishes |

### Open points now answered

**How the cap binds.** 6.5.7.3(14)(d): System Lambda and the reserve MCPCs are capped at the effective
VOLL. A bus LMP above VOLL becomes the greater of VOLL or the LMP minus (System Lambda − VOLL). So in
Example 2 the energy price would be capped at $5,000 instead of $5,300. Congestion can still leave one
bus above VOLL.

**Which offer cap applies.** The HCAP row of the lesson is right for the day-ahead market only. See
`teklif-siniri-negatif`.

**NPRR 1309.** Approved by the PUCT on 2026-07-09, as the lesson says. The two-hour Non-Spin duration is
confirmed ([Section 2][np2], p. 2-65, boxed text). No start date is set: it applies "upon system
implementation", and the [PUCT Report][n1309] gives a project of 20 to 30 months. DRRS must reach its
output within two hours and hold it for at least four consecutive hours, with a floor of $10 per MW per
hour.

**The 15-minute price.** 6.6.1.1, p. 6-139: RTSPP = max(−251, Σ RNWF × (RTLMP + RTRDPA)), where RNWF is
each SCED interval's share of the 15 minutes. It is coded and tested in `src/usgrid/rules/ercot.yaml`.

### Real-time ancillary service settlement

Section 6.7.2.2, p. 6-323, for Reg-Up. Reg-Down (6.7.2.3), RRS (6.7.2.4), Non-Spin (6.7.2.5) and ECRS
(6.7.2.6) have the same form with their own prices. Dollars per QSE and 15-minute interval, and a
positive amount is a charge to the QSE.

$$
\mathrm{RTRUIMBAMT}_q = -\left[\sum_r\left(\mathrm{RTRUREV}_{q,r} - \tfrac14\,\mathrm{PCRUR}_{r,q}\,P\right)
- \tfrac14\,\mathrm{DASARUQ}_q\,P + \tfrac14\,(\mathrm{RUTP}_q - \mathrm{RUTS}_q)\,P\right]
$$

$$
\mathrm{RTRUREV}_{q,r} = \tfrac14\,\mathrm{RTRUAWD}_{q,r}\,\mathrm{RTMCPCRUR}_{q,r},\qquad
P = \sum_y \mathrm{RNWF}_y\,(\mathrm{RTMCPCRUS}_y + \mathrm{RTRDPARUS}_y)
$$

| Term | Meaning | Unit |
|---|---|---|
| $P$ | RTMCPCRU, the 15-minute Reg-Up price (6.6.1.6(1), p. 6-151) | $/MW per hour |
| RTMCPCRUS, RTRDPARUS | MCPC and reliability deployment adder of SCED interval $y$ | $/MW per hour |
| RNWF | Interval's share of the 15 minutes, by seconds | none |
| RTRUAWD | Time-weighted real-time award of resource $r$ | MW |
| RTMCPCRUR | The same price, weighted by award × seconds for resource $r$ | $/MW per hour |
| PCRUR | Day-ahead award of resource $r$ | MW |
| DASARUQ | Self-arranged quantity | MW |
| RUTP, RUTS | Reg-Up trades bought and sold | MW |

The protocols print the unit as "$/MW"; the ¼ in the formula makes it an hourly rate.

Related charges in the same section:

- A day-ahead AS-only award has no resource behind it and is charged back in full:
  RTRUOAMT = ¼ × DARUOAWD × $P$. A trade overage is charged the same way: RTRUTOAMT = ¼ × RTRUTO × $P$.
- 6.7.1, p. 6-317, recomputes each QSE's share of the day-ahead AS cost with its real-time hourly load
  ratio share: DARTPCRUAMT = (DARUNOBL − DASARUQ) × DARUPR − DARUAMT.
- **Who pays the net.** 6.7.3, p. 6-343: LARTRUAMT = −(sum of the three amounts above over all QSEs) ×
  LRS. Load carries the balance by load ratio share, one line per product.
- 6.7.2.7 and 6.7.2.8, pp. 6-339 to 6-342, cover a payment for derated AS capability, charged to load by
  the same share.

### AORDC and ASDC values

4.4.12(6), pp. 4-80 to 4-81. With reserves $R$ in MW, Φ the standard normal distribution and
$R \ge 3{,}000$:

$$
\mathrm{AORDC}(R) = \left[1 - \Phi\!\left(\frac{R - 3000 - \mu^*}{\sigma^*}\right)\right]\times \mathrm{VOLL}
$$

Below 3,000 MW the value is VOLL. ERCOT's parameters ([regression file][aordc], cells B3:B5 and E3:E5,
fitted on 2014-06-01 to 2025-08-31):

| VOLL | μ* | σ* | Last MW above the cut-off |
|---:|---:|---:|---:|
| $5,000 (HCAP) | 675 | 1,524 | 10,702 |
| $2,000 (LCAP, ECAP) | 532 | 1,634 | 10,749 |

| Reserves, MW | 3,000 | 4,000 | 5,000 | 6,000 | 7,000 | 8,000 | 9,000 | 10,000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VOLL $5,000 | 3,355.43 | 2,077.82 | 961.54 | 317.78 | 72.82 | 11.35 | 1.19 | 0.08 |
| VOLL $2,000 | 1,255.26 | 774.56 | 368.97 | 130.94 | 33.80 | 6.25 | 0.82 | 0.08 |

How the curve is split, from the table in 4.4.12(7)(a), p. 4-82, at a VOLL of $5,000:

| Product | Highest price | Share of the plan inside the first 3,000 MW |
|---|---:|---|
| Reg-Up | $9,052 | 90% |
| RRS | $7,051 | up to 90% |
| ECRS | $5,050 | up to 30%, at least 40 MW |
| Non-Spin | $5,000 | at least 10 MW |

Reg-Down is not part of the AORDC; its curve is flat at VOLL. These parameters were published for the
go-live, and no later file was found on the task force page. The PUCT decided on 2026-08-20 that the ASDCs
need not stay tied to the AORDC, and ERCOT expects to propose changes in 2027 ([biennial report][bien],
PDF p. 11).

### Last ORDC parameters

The ORDC ended on 2025-12-04. ERCOT's table by season and time block could not be opened, but the
[2026 biennial report][bien] says why it stopped being needed: the six time blocks were used only before
2019, and from 2019 there is one distribution per season (PDF p. 55). μ was raised by 0.25σ in March 2019
and by another 0.25σ in March 2020 (PDF p. 54).

Figure 32 (PDF p. 55) plots the seasonal values. ERCOT prints no numbers, so these were measured from the
picture, with an error of about 10 MW. Do not quote them as published values.

| Season starting | μ, MW | σ, MW |
|---|---:|---:|
| March 2025 | 910 | 1,335 |
| June 2025 | 910 | 1,345 |
| September 2025 | 920 | 1,345 |
| December 2025 | 935 | 1,360 |

The last floors on the online adder were $20/MWh at or below 6,500 MW of online reserves and $10/MWh from
there to 7,000 MW (PDF p. 13, note 8).

## `uzlasma-araligi`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| A Load Zone has a second, energy-weighted price, RTSPPEW | [Settlement deck][ptp], pp. 32-34 and 43-45; [Section 6][np6], 6.6.3.2, p. 6-182 | right | RTSPP settles financial positions, RTSPPEW settles metered load net of settlement-only generation. Still in force on 2026-12-01. The deck's reserve adder term is from before RTC+B |
| NP6-788-CD is produced every SCED run and shown for 5 days | [Product page][p788] | right | "Event - Per SCED Run", display duration 5. The original page can replace the archive copy |
| SCED runs every five minutes, the settlement point price is per 15 minutes | [Market Prices][prices]; [Section 6][np6], 6.6.1.1, p. 6-139 | right | |

**Open points now answered.** "The full equation could not be read": it can be read in 6.6.1.1 to 6.6.3.3,
pp. 6-139 to 6-186, and is coded in `src/usgrid/rules/ercot.yaml` with ERCOT's published examples as
tests. The load row "ERCOT, not confirmed" is 15 minutes too (6.6.3.2). The settlement point
price of a resource node is the time-weighted average the lesson assumes, plus the deployment adder and
with a floor of −$251.

**The lesson's example does not fit metered generation.** The $1,250 result holds for schedules and trades,
which settle at that time-weighted price. A generator's metered energy settles at a meter price weighted by
base point × seconds. With base points of 0, 36 and 84 MW the lesson's 10 MWh would earn **$2,289.98**, not
$1,250.00. The lesson labels the example as illustrative, but it should say that metered generation is not
paid this way.

### Resource node meter price

[Section 6][np6], 6.6.3.1(4), December 1, 2026 (section from p. 6-167). For the meter at bus $b$, over the SCED
intervals $y$ of the 15 minutes:

$$
\mathrm{RTRMPR}_b = \max\left[-251,\ \sum_y \mathrm{RNWF}_{b,y}\,\mathrm{RTLMP}_{b,y} + \mathrm{RTRDP}\right]
$$

$$
\mathrm{RNWF}_{b,y} = \frac{\max\left(0.001,\ \sum_r \max(0, \mathrm{BP}_{r,y})\right)\mathrm{TLMP}_y}
{\sum_y \max\left(0.001,\ \sum_r \max(0, \mathrm{BP}_{r,y})\right)\mathrm{TLMP}_y}
$$

- $\mathrm{BP}_{r,y}$ is the base point of resource $r$ in MW, summed over all resources tied to the meter.
  Negative base points count as zero. $\mathrm{TLMP}_y$ is the length of the interval in seconds.
- **There is a minimum.** The summed base point is at least 0.001 MW, so the weights never divide by zero. If
  every base point is zero, the price becomes the plain time-weighted average.
- RTRDP is the energy deployment adder, weighted by seconds only.
- The payment is this price × the metered MWh. The dispatch sets the weights, not the meter's own path within
  the 15 minutes.
- The sum over $r$ is an embedded symbol in the Word file and disappears in some conversions.

**The example to the cent.** Prices $25, $40 and $310, base points 0, 36 and 84 MW, 300 seconds each, no
adder:

| Interval | Weight before scaling, MW | Share | Price | Share × price |
|---|---:|---:|---:|---:|
| 1 | 0.001 | 0.00000833 | $25 | 0.000208 |
| 2 | 36 | 0.29999750 | $40 | 11.999900 |
| 3 | 84 | 0.69999417 | $310 | 216.998192 |
| Meter price | | | | **$228.9983** |

10 MWh × 228.9983 = **$2,289.98**. Five-minute settlement would give $2,290.00; the two cents come from the
0.001 MW minimum.

**What changed between the editions.** The formula in force, the 0.001 minimum included, is the same in the
December 5, 2025 file (`06-120525_Nodal.docx` in the [January 1, 2026 zip][npjan]) and in the December 1, 2026
file. Only text that is not in force yet changed in paragraph (4): NPRR1188 used to replace two metering
definitions, and now NPRR1188 and NPRR1214 replace the whole paragraph. That version keeps the weights and
drops RTRDP from the price.

## `muzayedesiz-yeterlilik`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| NP4-791-CD publishes the offer caps | [Product page][p791]; [release notes][rel] | right | Daily, display duration 31 |
| 18% PRM found insufficient for 0.1 LOLE | [CAISO comments][caisora], PDF p. 6 | right | For 2026: 18% plus an "effective" 1,260 to 2,300 MW. The Energy Division study it cites needs at least 21% in summer and 20% off-peak. This is CAISO's position in a proceeding |
| PNM threshold $315,000/MW, POC = 10 × gas index | [Section 4][np4], 4.4.11 table and 4.4.11.1(1)(b), p. 4-78 | right | The price is the ERCOT Hub Average 345 kV hub and the gas index is the Katy fuel index price |
| NPRR 1309 approved 2026-07-09, not in force | [Status page][i1309] | right | Details under `ercot-kitlik` |
| HCAP is $5,000 and today's cap is $5,000 | [Section 4][np4], 4.4.11 table and (2), p. 4-78 | wrong, should be: $5,000 for day-ahead offers and $2,000 for real-time offers | The $5,000 remains the VOLL that caps prices, so the PNM arithmetic stands |
| After the threshold, the cap drops for the rest of the year | [Section 4][np4], 4.4.11.1(3), p. 4-79 | wrong, should be: from the second day after the crossing to year-end | The high cap stays for the day of the crossing and the day after. It resets for January 1 |
| NPRR 1315 is a proposal | [Status page][i1315]; [PUCT Report][n1315] | wrong, should be: approved by the PUCT 2026-07-09, in force since 2026-07-10 | See below |

**NPRR 1310, "later status not confirmed".** Still pending on 2026-12-28 ([status page][i1310]). It got
Urgent status and was tabled on 2025-12-10. The last document is from 2026-03-06, no vote followed, and
there is no final text.

**NPRR 1315, final text.** It changes 4.4.9.4.1 and 6.5.1.1. Under [6.5.1.1(4) and (5)][np6], ERCOT may buy
extra capacity to prevent an expected emergency: up to two years ahead for a local constraint, and for the
current or next season for a system-wide shortage. It must analyse the need and show its assumptions to
the Board before any award. The mitigated offer cap of such capacity places it after market offers.

**Missing from the lesson: the Emergency Pricing Program.** [Section 4][np4], 4.4.11(1)(a)(i), pp. 4-76 to
4-77, in force since 2025-12-05 ([notice][notice], NPRR1216 Phase 1):

- **Trigger:** real-time System Lambda plus the energy deployment adder is at or above $5,000 for a total
  of 12 hours in a rolling 24 hours, using SCED prices averaged to 15 minutes.
- **Effect:** the day-ahead offer cap and the VOLL behind the ASDCs fall to the emergency cap of $2,000
  from the next operating hour ERCOT can manage.
- **End:** the later of 24 hours after the change or 24 hours after ERCOT leaves EEA.
- NPRR1214 will drop the adder from the test; it is not in force. ERCOT posts the running hours in
  [NP4-412-CD][p412].

## `teklif-siniri-negatif`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| NP4-791-CD, "Day-Ahead and Real-Time System Wide-Offer Caps" | [Product page][p791]; [release notes][rel] | right | |
| ERCOT: system-wide cap $5,000 (HCAP), then $2,000 (LCAP) | [Section 4][np4], 4.4.11 table and (2), p. 4-78 | wrong, should be: $5,000 for day-ahead offers, $2,000 for real-time offers | The real-time cap applies to offers sent after 14:30 the day before (4.4.9.3.1(2), p. 4-48). LCAP and the emergency cap are $2,000. "Tops out at $5,000" is right for System Lambda and MCPCs, but one bus can exceed it through congestion (6.5.7.3(14)(d)) |
| "The floor limits offers, not prices", applied to ERCOT | [Section 4][np4], 4.4.9.3.1(2), p. 4-48; [Section 6][np6], 6.6.1(1), 6.6.1.1 and 6.6.1.2, pp. 6-139 to 6-142 | wrong, should be: in ERCOT both are limited | Offers may not go below −$250/MWh, and the real-time settlement point price is floored at −$251/MWh. The lesson says it had not read the ERCOT text |

**CAISO row, "not read in the sources".** Soft Energy Bid Cap $1,000/MWh ([Appendix A][appa], PDF p. 206),
Hard Energy Bid Cap $2,000/MWh (PDF p. 102), minimum bid −$150/MWh ([Section 39][s39], PDF p. 5). Bids
above the soft cap need cost verification.

## `piyasa-haritasi`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| The Market Prices page lists LMPs and 15-minute settlement point prices | [Market Prices][prices] | right | |
| Notice M-C110525-01 lists NPRR1010 and NPRR1012 for 2025-12-05 | [Notice][notice] | right | |
| PNM trigger $315,000/MW lowers the cap from $5,000 to $2,000 | [Section 4][np4], 4.4.11.1(3), p. 4-79 | right | It lowers the day-ahead offer cap and the VOLL, from the second day after the crossing |
| Offer cap $5,000/MWh | [Section 4][np4], 4.4.11 table, p. 4-78 | wrong, should be: $5,000 day-ahead, $2,000 real-time | |

The source note "Load Zone calculation not verified" can be closed with 6.6.1.2, p. 6-142, and 6.6.3.2,
p. 6-182.

## `ppa`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| Target Payment = (Sink DASPP − Source DASPP) × Quantity | [CRR deck][crr], p. 40 | right | Limit to add: the payment can be derated when the sink is a resource node (pp. 38-46). "Today's HCAP is $5,000" holds for day-ahead offers |

## `nyiso-isone-veri`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| LBMP = Energy + Loss − Congestion | [LBMP deck][lbmp], pp. 8 and 32 | right | Read directly, so "search summary, secondary" can be dropped. The reference bus is Marcy (p. 9) |
| MIS holds about sixty report families | [MIS menu][mismenu] | right | 54 local report pages among 59 links |
| In October 2026 MIS stopped updating `isolf`, `btminstalledcapacitytracking` and `btmactualforecast` | Index pages [P-7][p7], [P-70A][p70a], [P-70C][p70c] | wrong, should be: all three are updated on MIS on 2026-12-28 | Last updates 2026-12-28 07:15, 2026-12-27 07:50 and 2026-12-28 06:47 EST. Monthly archives for October and November are listed. A pause in October cannot be ruled out from the index |
| Only the last 7 days are plain CSV | [P-2A][p2a], [P-7][p7] | wrong, should be about 10 days | P-2A lists ten daily files, 2026-12-19 to 2026-12-28 |

The lesson gives the load forecast time as 7:55. The P-7 page shows daily updates between 07:10 and 08:25
EST from 2026-12-18 to 2026-12-28.

## `lmp-dogrulama`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| NYISO: LBMP = Energy + Loss − Congestion | [LBMP deck][lbmp], pp. 8 and 32 | right | Primary source, read directly. No live row was tested |

## `gridstatus`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| NYISO: LBMP = Energy + Loss − Congestion | [LBMP deck][lbmp], pp. 8 and 32 | right | Same as above |

## `veri-haritasi`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| ERCOT API: 30 requests a minute, 1,000 files a download, "regions outside the United States of America are restricted" | [Known limits][limits], read 2026-12-28 | right | The lesson's 403 on `www.ercot.com` did not happen from here. `api.ercot.com` was not tried |

## `surum-saat-tuzaklari`

| Claim | Source and section | Verdict | Note |
|---|---|---|---|
| ERCOT 2026-R7, 2026-07-30: SOGLMPsPC, `DSTFlag` replaced by `RepeatedHourFlag` | [EWS document revisions][ewsrev] | right | Product pages also confirm display durations: [NP6-788-CD][p788] 5, [NP6-905-CD][p905] 7, [NP4-190-CD][p190] 31 days |
| MIS stopped updating the load forecast and behind-the-meter files in October 2026 | [P-7][p7], [P-70A][p70a], [P-70C][p70c] | wrong, should be: still updated on 2026-12-28 | See `nyiso-isone-veri` |
| Only the last 7 days are plain CSV | [P-2A][p2a] | wrong, should be about 10 days | See `nyiso-isone-veri` |

## Other lessons: gas index, offer cap, 12CP and market times

**ERCOT fuel index price (`gazdan-lmp-ye`, "fuel index rule not read").** [Section 2][np2], p. 2-38,
December 1, 2026: the daily midpoint or average gas price for the Katy area, in $/MMBtu. A Market Notice
names the source. Where it is used:

- Mitigated offer cap, [Section 4][np4] 4.4.9.4.1, p. 4-50: MOC = max[GIHR × max(FIP, WAFP),
  IHR × FPRC + OM]. GIHR is 10.5 for units in commercial operation by 2004-01-01, otherwise 14.5. WAFP is
  the unit's own weighted average fuel price. All terms are defined in the next section.
- Peaker Net Margin, 4.4.11.1(1)(b), p. 4-78: POC = 10 × FIP. The lesson's row is right.

### ERCOT mitigated offer cap, term by term

[Section 4][np4], 4.4.9.4.1(1), pp. 4-50 to 4-52, December 1, 2026. For a generation resource, per hour:

$$
\mathrm{MOC} = \max\left[\mathrm{GIHR}\cdot\max(\mathrm{FIP},\mathrm{WAFP}),\;
\mathrm{IHR}\cdot\mathrm{FPRC} + \mathrm{OM}\right]
$$

With approved verifiable costs and an energy offer curve submitted by the QSE:

$$
\mathrm{FPRC} = \max(\mathrm{WAFP},\ \mathrm{FIP} + \mathrm{FA})\cdot\frac{\mathrm{RTPERFIP}}{100}
+ \mathrm{FOP}\cdot\frac{\mathrm{RTPERFOP}}{100}
$$

Without a submitted curve the approved shares GASPEROL and OILPEROL replace the two percentages, and a solid
fuel term is added: (SFP + FA) × SFPEROL / 100.

| Term | Unit | Meaning |
|---|---|---|
| MOC | $/MWh | Mitigated offer cap, one point for each output level on the curve |
| IHR | MMBtu/MWh | Verifiable incremental heat rate curve, approved in the verifiable cost process |
| FPRC | $/MMBtu | Fuel price for the unit, weighted by its fuel mix |
| OM | $/MWh | Variable O&M above the low sustained limit, approved as verifiable cost, including an emissions cost adjustment |
| GIHR | MMBtu/MWh | Generic incremental heat rate: 10.5 or 14.5 |
| FIP, FOP | $/MMBtu | Gas and fuel oil index prices |
| WAFP | $/MMBtu | The unit's volume-weighted fuel price, submitted for the hour as an Exceptional Fuel Cost |
| FA | $/MMBtu | Fuel adder: average cost above the index the unit has paid for fuel |
| SFP | $/MMBtu | Solid fuel price, fixed at 1.50 |
| RTPERFIP, RTPERFOP | percent | Gas and oil shares submitted with the offer curve |

**What the short form leaves out**

- **The fuel adder FA**, inside FPRC. The default is $0.50/MMBtu unless ERCOT approves an actual one
  ([Verifiable Cost Manual][vcm], December 1, 2026, 3.4(1), p. 26).
- **The fuel mix percentages**, also inside FPRC.
- **No multiplier.** [NPRR1172][i1172], effective 2024-03-01, removed the MOC multipliers. Older texts that
  show one are out of date.
- **A condition on WAFP.** It counts only above FIP + $1/MMBtu + the fuel adder (paragraph (1)(f)(i),
  p. 4-53).
- **Special cases,** paragraph (1)(a) to (e), pp. 4-52 to 4-53. Storage is capped at the real-time offer cap,
  $2,000/MWh. Capacity bought under 6.5.1.1(4) is set above VOLL, or by shadow price caps for a local
  constraint. Quick-start and hydro units follow manual appendices 7 and 10.

The cap binds only in the second SCED step and only for a unit that fails the competitiveness test. The offer
is then held to the greater of the MOC or the reference LMP plus at most 0.01 × MOC at the low sustained
limit ([Section 6][np6], 6.5.7.3(14)(b)(i), section from p. 6-61). That 0.01 is part of the test, not of the
MOC.

### Transmission cost by 12CP

**Question:** does ERCOT state a PUCT decision of 2026-12-17 to replace 4CP with 12CP, with its start date
and terms? **Answer: no, nothing was found on ercot.com on 2026-12-28.** This audit neither confirms nor
denies the decision. The places read:

| Place on ercot.com | What it says |
|---|---|
| [4CP page][p4cp] and product [NP9-83-M][p983] | Still 4CP, June to September. No mention of 12CP |
| [Market notices][mna] listed for 2026-12-11 to 2026-12-23 | No title about 4CP, 12CP or transmission cost |
| [Pending NPRRs][nprrs] and the [full NPRR list][nprrall] | No NPRR on 12CP |
| [PUCT meeting of 2026-12-17][m1217], [news releases][rel1217] | The meeting is listed without an agenda or result. No release on the topic |
| [Data center report][dcr] of 2026-12-10, PDF p. 17 | The PUCT "is still reviewing" the allocation, Project No. 58000 |
| [SB 6 status deck][sb6], September 2026, p. 13 | Rulemaking in progress, target 2026-12-31. ERCOT's own process change "Not Started", date "TBD" |

What ERCOT does host is the [proposal for publication][pfp] in Project No. 58000, for the PUCT meeting of
2026-07-09, 37 pages. The word "adopted" in its file name refers to the proposal, not to a final rule. Its terms
**as proposed**, not as decided:

- **Load:** average of a distribution provider's demand in the 12 monthly ERCOT peak intervals of 30 minutes,
  October to September, including block load transfers, excluding exports and wholesale storage load
  (§25.192(b)(2) to (4), p. 10).
- **Filing:** ERCOT files the values by December 1 each year (§25.192(f)(1), p. 18). It adds the gap between
  each large load's minimum billing demand and its measured 12CP (§25.192(f)(1)(B), p. 19).
- **Start:** no calendar date. The first 12CP billing demands take effect with the order in the next docket
  that sets the annual transmission charges, and transmission providers update their tariffs within 30 days
  of adoption (§25.192, "Transition requirements", paragraphs (1) and (2), p. 26).
- **Lettering:** cite that subsection as (l). The PDF prints its heading at the foot of p. 25 as (j), all in new
  text with no old letter beside it. That is a slip, because (j) is already the interim rate update,
  relettered from (h) on p. 21, and (k) comes in between. The session that edits the lessons reports (l)(1) in
  the Texas Register copy, which was not opened here.

The final order can differ from this text and has to be read at the PUCT.

### Day-ahead times and the CAISO gas index

**Day-ahead times (`gaz-gunu`).**

| Market | Offers due, day before | Results | Source |
|---|---|---|---|
| ERCOT | 10:00 Central | No later than 13:30 Central | [Section 4][np4], 4.5.1(1), p. 4-85; 4.5.2(1), (2), p. 4-90; December 1, 2026 |
| CAISO | 10:00 Pacific | 13:00 Pacific | [Appendix A][appa], "Market Close", PDF p. 128; [BPM][bpmmi] v96, PDF pp. 37-38. The BPM also says "approximately 1300" (PDF p. 133) |

**CAISO gas index for default energy bids and commitment costs (`gazdan-lmp-ye`).**
[Section 39][s39], 39.7.1.1.1.3, PDF pp. 11-13, May 1, 2026:

- **Day-ahead:** Intercontinental Exchange volume-weighted average for next-day gas, reported between 8:00
  and 9:00 a.m. Pacific one day before the trading day.
- **Real-time:** at least one of Natural Gas Intelligence, SNL Energy/BTU's Daily Gas Wire or Platts Gas
  Daily, updated between 7:00 and 10:00 p.m. Pacific.
- **Mondays:** a Monday-only index if it averages at least 25,000 MMBtu and has at least five transactions.
- **Missing price:** the most recent one available.
- **Commitment costs:** the proxy cost option uses the same price ([Section 30][s30], 30.4.5.1(a), PDF p. 6).
  The registered cost option uses Henry Hub futures plus basis, averaged over the first 21 days of the month
  ([Section 39][s39], 39.6.1.6.1, PDF pp. 6-7).

## Other lessons: NYISO ICAP demand curves, summer 2026

`nyiso-isone-kapasite`. Source: [Demand Curve Model, CY 2026-2027][nydc], one page, created 2026-06-22,
linked from the Installed Capacity page as "Demand Curve Parameters". $/kW-month.

| Locality | Summer reference point | Summer maximum | Curve length | Winter reference point | Winter maximum |
|---|---:|---:|---:|---:|---:|
| NYCA | 6.53 | 22.41 | 12% | 4.13 | 14.16 |
| G-J | 6.70 | 24.02 | 15% | 3.69 | 13.23 |
| NYC | 17.81 | 42.67 | 18% | 10.18 | 21.10 |
| Long Island | 7.89 | 29.09 | 18% | 8.36 | 30.82 |

The winter values match the lesson: right. Two cautions on the summer values:

- The title says the model carries winter-summer adjustments for the CHPE line, and it is the June 2026
  version for a filing.
- NYISO's [auction deck][nysum] of 2026-04-08, pp. 2-3, says that parameters without CHPE applied from May
  2026 and that a separate parameters PDF lists them. That PDF was not found, so the values used in the
  first summer auctions are not confirmed.

## Other lessons: settlement calendars, price finality and HASP

Read on 2026-12-28. These answers fill gaps in `uzlasma-takvimi`, `surum-saat-tuzaklari`, `piyasa-takvimi` and
`scuc-sced`. CAISO pages are PDF pages.

### ERCOT statements and invoices

[Section 9][np9], December 1, 2026. "Day" is a calendar day unless the text says Business Day.

| Document | Issued | Paragraph and page |
|---|---|---|
| DAM Statement | Second Business Day after the operating day | 9.2.4(1), p. 9-5 |
| RTM Initial Statement | Fifth day after the operating day, or the next Business Day. Never before real-time prices are final | 9.5.4(1), p. 9-15 |
| RTM Final Statement | 55th day, or the next Business Day | 9.5.5(1), p. 9-15 |
| RTM True-Up Statement | 180 days, or the next Business Day, if enough interval meter data has arrived. Otherwise when it arrives, and at 365 days at the latest | 9.5.8(2), pp. 9-17 to 9-18 |
| Settlement Invoice | Same Business Day as the statements it nets. Day-ahead and real-time share one invoice | 9.6(1), p. 9-19 |
| Payment to ERCOT | 17:00 on the second Bank Business Day after the invoice date | 9.7.1(1), p. 9-20 |
| Payment by ERCOT | 17:00 on the next Bank Business Day after that | 9.7.2(1), p. 9-20 |

- The day-ahead market has no initial, final or true-up series. It has one statement, plus a DAM Resettlement
  Statement when 9.2.5 calls for one (pp. 9-5 to 9-6).
- The meter data test for the true-up is 99% of the ESI IDs with a BUSIDRRQ profile, and 90% for each meter
  reading entity with at least 20 of them.
- Final and true-up statements show differences from the previous statement, not a new full amount
  (9.5.5(2), 9.5.8(3)).

**Example,** checked in Python. Operating day Monday 2026-08-03:

| Step | Rule date | Issue date |
|---|---|---|
| DAM Statement and its invoice | | Wed 2026-08-05 |
| Payment to ERCOT, then by ERCOT | | Fri 2026-08-07, Mon 2026-08-10 |
| RTM Initial | Sat 2026-08-08 | Mon 2026-08-10 |
| RTM Final | Sun 2026-09-27 | Mon 2026-09-28 |
| RTM True-Up | Sat 2027-01-30 | Mon 2027-02-01 |

### ERCOT price corrections

| | Day-ahead | Real-time |
|---|---|---|
| Prices are final at | 10:00 on the second Business Day after the operating day | 16:00 on the second Business Day after the operating day |
| Source | [Section 4][np4], 4.5.2(6), p. 4-93 | [Section 6][np6], 6.3(7), section from p. 6-3 |
| Correction before that, if a node price or MCPC moves by more than | $0.05/MWh | $0.05/MWh |
| or a load zone or hub price by more than | $0.02/MWh | $0.02/MWh |
| or the number of changed prices is more than | 10 | 50 |
| or the effect on prices for metered energy is more than | | $500 |
| Source | 4.5.2(5), p. 4-92 | 6.3(5) |

**After the deadline** ERCOT cannot change a price on its own. 4.5.2(6)(a) to (d) and 6.3(7)(a) to (d) set the
same path for both markets:

1. ERCOT must notify the market within 30 days after the operating day. Without that notice the ERCOT Board
   may not review the price.
2. ERCOT must seek Board review when the correction would change one counterparty's statements for the day by
   more than 2% and $20,000, or by more than 20% and $2,000.
3. The Board may then change the price.

The PUCT's own power to order corrections, and relief through dispute resolution, stay open beyond the 30
days. A Board price change in the day-ahead market leads to a DAM Resettlement Statement (Section 9,
9.2.5(1), p. 9-5). For real time, 9.5.6(1) and (8), pp. 9-16 to 9-17, let the Board direct a resettlement.

### CAISO price corrections

[Section 35][s35], May 1, 2026, 35.2, p. 2:

- **Day-ahead prices:** until the end of the third Business Day after the trading day.
- **Real-time prices:** until the end of the fifth Business Day after the trading day.
- **Exceptions for new entrants.** Day-ahead: 10 Business Days, for at most 180 days after an EDAM entity's
  first trading day ([Section 33][s33], 33.35, p. 96). Real-time: 10 Business Days, for at most 90 days after
  an EIM entity's first day ([Section 29][s29], 29.35, p. 96).

After that, posted prices are final and used for settlement. 35.3, pp. 2-4, leaves two exceptions:

1. FERC directs a change (35.3.1).
2. CAISO repairs a processing or publication problem (35.3.2). It must have logged the need for the correction
   inside the normal window. The limit is 20 Business Days after the trading day, or 30 when a balancing area
   of an EDAM or EIM entity was separated from the market. FERC accepted the 30 days on 2026-04-08
   ([ER26-1294][o1294], P 23, p. 9).

**The temporary window is still open.** PacifiCorp started on 2026-05-01, so its 180 days ended on 2026-10-28 at
the latest. Portland General Electric started on 2026-10-01 ([October report][edamoct], p. 4), so its limit is
2027-03-30. The tariff gives a maximum, and does not say whether the longer window covers every day-ahead
price or only those of the new area. No notice that settles either point was found.

### CAISO statements and invoices

[Section 11][s11], July 22, 2026. In 11.29.7 "business day" means a day CAISO is open, which includes some
federal holidays (pp. 168-169).

| Statement | Business days after the trading day | Issued |
|---|---:|---|
| Initial, T+9B | 9 | Always |
| Recalculation, T+70B | 70 | Always |
| Recalculation, T+11M | 234 | If necessary |
| Recalculation, T+21M | 446 | If necessary |
| Recalculation, T+24M | 512 | If necessary |

- Source: 11.29.7.1, p. 169. After T+24M only the Governing Board or FERC can order another one (11.29.7.3.2,
  pp. 171-172).
- **Invoices** go out every Wednesday, or the next business day after a federal holiday (11.29.10, p. 189).
  Payment is due four business days later (p. 190).
- **Missing meter data:** the T+9B statement uses total expected energy for generation, and scheduled demand for
  load. The load figure is raised by 15% when actual system demand is more than 15% above schedule
  (11.29.7.1.1, pp. 169-170).
- **The old calendar** of T+3B, T+12B, T+55B, T+9M, T+18M, T+33M and T+36M applies only to trading days from
  2018-01-01 to 2020-12-31 (11.29.7.4, pp. 172-173).
- **Temporary waiver:** T+70B statements for trading days in May, June and July 2026 could be disputed until
  2026-12-24 instead of for 22 business days ([ER26-3104][o3104], [ER27-230][o230]).

### Does HASP settle energy?

**No. HASP sets no settlement price.** What it accepts is settled as an FMM schedule at the FMM LMP.

- [Section 34][s34], 34.2.1, p. 8: the HASP optimization "does not produce Settlement prices".
- Section 34, 34.4, p. 12: hourly intertie schedules and hourly blocks from demand response accepted in HASP
  are settled as FMM schedules.
- [Section 11][s11], 11.5, p. 32: FMM instructed imbalance energy includes the energy of HASP intertie blocks.

**"Overwritten by the FMM" is only partly right,** because price and quantity behave differently:

| HASP output | Quantity | Price |
|---|---|---|
| Hourly block at an intertie | Set in HASP and financially binding, unless CAISO curtails it for reliability ([Appendix A][appa], p. 103) | FMM LMP |
| Advisory schedule of a 15-minute bid | Replaced by the FMM result (34.2.2, p. 9) | FMM LMP |

HASP still affects money in two places. The under/over delivery charge at the interties compares the E-Tag with
the HASP schedule (11.31.1, pp. 213-214). When CAISO has declared a reserve shortage, an hourly block can
get a make-whole payment if its bid price is above the hour's average FMM LMP (11.21.3, pp. 147-148).

One passage does not fit: 34.17.1(g), p. 35, sends HASP blocks to Section 11.5.4 for settlement. Today that
section only allocates offsets (p. 36). It looks like an old cross-reference. The passages above agree with
each other and are the ones to use.

### What this changes in the lessons

| Lesson | Text now | Documents say |
|---|---|---|
| `uzlasma-takvimi`, statement table | CAISO starts at T+7B and runs to 36 months, from secondary sources | T+9B, T+70B, T+11M, T+21M, T+24M. The 36-month calendar ended with trading days in 2020 |
| `uzlasma-takvimi`, statement table | ERCOT row blank | Table above |
| `uzlasma-takvimi`, `surum-saat-tuzaklari`, press report | Both CAISO windows were widened to 10 business days for 180 days | Only the day-ahead window has the 180 days. The real-time exception is 90 days and belongs to EIM entry |
| `surum-saat-tuzaklari`, step 7, day 2026-11-01 | The real-time window may extend to 11-13 | Real time ends on 2026-11-06 unless an EIM entity joined in the previous 90 days, which was not checked. The 10-day window is for day-ahead prices and ends on 2026-11-16, because Veterans Day is not a Business Day |
| `surum-saat-tuzaklari`, run table | Whether HASP settles anything was not verified | It does not set a price. See above |

## Other lessons: storage in the CPUC Slice of Day test

`muzayedesiz-yeterlilik`, section 4 and Example 4. All documents were read on 2026-12-28. Page numbers are the
printed ones. The two guides are the current ones for compliance years 2026 and 2027. The Showing Template is
the workbook in which each load-serving entity (LSE) files, and its User's Guide explains the tests.

### 1. Must an LSE show excess capacity to charge a battery?

Yes. The LSE must show capacity above its hourly requirement that covers the storage it shows plus efficiency
losses ([2026 guide][g26], 5.4, p. 17; [2027 guide][g27], 5.4, p. 15; first adopted in [D.23-04-010][d23],
Appendix A, p. A-2). The template tests it as energy over the whole day ([User's Guide rev. 39][ug39], "Storage
Excess Capacity", pp. 31-32). Without on-site resources it is:

$$\sum_{t=1}^{24} \max\left(0,\ \sum_{i \notin S} C_{i,t} - R_t\right) \ \ge\ \sum_{j \in S} \sum_{t=1}^{24} \frac{C_{j,t}}{\eta_j},
\qquad R_t = K\,(1+\mathrm{PRM})\,D_t$$

| Term | Meaning | Unit |
|---|---|---|
| $C_{i,t}$ | Deliverable capacity shown by non-storage resource $i$ in hour $t$ | MW |
| $C_{j,t}$ | Capacity shown by battery $j$ in hour $t$ | MW |
| $\eta_j$ | Round-trip efficiency of battery $j$ | ratio |
| $D_t$ | The LSE's load forecast for the worst day | MW |
| $K$ | 0.9 in the year-ahead showing, 1.0 in the month-ahead showing (pp. 28-29) | ratio |

- **Losses.** All of them sit on the charging side: shown discharge divided by the round-trip efficiency. A
  100 MW battery shown for 4 hours at 80% needs 400 / 0.80 = 500 MWh of excess. The efficiency is a field per
  resource. In the database inside the revision 39 template, 134 of 146 battery rows have 80%.
- **Hours.** None are prescribed. The excess of all 24 hours is added up, and hours with a deficit count as
  zero. The test does not check that the excess falls in the hours in which the battery charges.
- **What cannot charge it.** Other storage and supply-side demand response (both guides, 5.4). On demand
  response the documents disagree: the template counts it as excess, up to 8.3% of the hourly requirement
  ([User's Guide rev. 39][ug39], p. 33). The guide states the rule.

New for 2027, from [D.26-07-008][d26]:

- **Long-duration storage** (8 hours or more at maximum capacity): the charging energy is divided by a
  multiplier of 2 to 8 that rises with duration (OP 9-10, p. 198; [2027 guide][g27], p. 15). The guide's
  example, 10 MW for 12 hours at 80%, needs 120 / 0.80 / 3 = 50 MWh. The decision's two examples on p. 52
  give 50 and 60 MWh. All three were recalculated and match.
- **Co-located energy-only resources:** their energy left after on-site charging counts, up to the
  interconnection limit (OP 8, p. 197).
- **A charging shortfall now carries a penalty.** The missing MWh are spread evenly over 24 hours and added to
  each hour's position; the hour with the largest deficit sets the penalty (OP 24, p. 204).

### 2. How may the discharge be spread, and what limits it?

The LSE chooses the hours. The default profile is one discharge at full capacity in hours ending 18 to 21; a
custom or optimized profile can replace it ([User's Guide rev. 39][ug39], p. 17). These limits apply together:

| Limit | Rule | Source |
|---|---|---|
| MW per hour | Not above the NQC under contract, which cannot exceed the month's NQC | [User's Guide rev. 39][ug39], "Custom Profile", p. 33, and note on p. 16 |
| NQC, 2026 | Maximum continuous energy / 4, limited by Pmax | [2026 guide][g26], 6.2, p. 20 |
| NQC, 2027 | (Maximum - minimum continuous energy limit) / 4, limited by the interconnection | [D.26-07-008][d26], OP 6, p. 197; [2027 guide][g27], 6.2, p. 19 |
| MWh per day | Not above energy per cycle times the daily cycles | [User's Guide rev. 39][ug39], "Storage Daily Energy", p. 34, and p. 43 |
| State of charge | Never below zero over two identical days, starting full. It recharges only in hours with no discharge, at up to the NQC under contract times the efficiency | Same, p. 33 and p. 43 |
| More than one cycle | Only if the battery can do it by design and by contract, with enough energy and time to recharge between cycles | [2027 guide][g27], 6.2, pp. 19-20 |

**Pmax or NQC?** The documents do not agree on the hourly limit:

- [D.26-07-008][d26], p. 28, says a battery may discharge at Pmax for its duration in the compliance tool. Both
  guides say the value is "based on Pmax", restricted by daily capability (6.2). The User's Guide also says
  Pmax on p. 18.
- The template itself uses the NQC. Its custom-profile check passes an ordinary battery only when the NQC under
  contract is at least the largest hourly value, in [revision 36][t36] and [revision 39][t39]. The revision 39
  optimizer has the same cap. Only storage allocated through the Cost Allocation Mechanism is scaled up to
  Pmax.

So a filing made with the template is limited by the NQC. This matters for batteries shorter than four hours: in
the revision 39 database, 35 of the 129 batteries with a September NQC have an NQC below Pmax. One has 20 MW
and 40 MWh, and its NQC is 10 MW.

### 3. Is the "worst day" the day with the month's highest coincident peak hour?

Yes. It is the day of the month with the hour that has the "highest coincident peak load forecast"
([2026 guide][g26], 5.1, p. 15; [2027 guide][g27], 5.1, p. 13; [D.23-04-010][d23], Appendix A, p. A-1).
[Appendix A to D.26-07-008][lfa], Step 1, p. 4, says it as the day with the highest CAISO system peak, taken
from the latest adopted IEPR Planning Scenario of the California Energy Commission.

**"Managed" is right, but it is not in the definition.** It describes the forecast: Appendix A, p. 5, calls the
base the "IEPR-managed demand forecast", and Form 1 of the [2027 instructions][ins27], p. 1, asks for "Managed
Load", net of excess behind-the-meter production. The guides call the LSE's profile a "gross load profile"
(5, p. 15 and p. 13). Read together, load is net of behind-the-meter resources, and wind and solar on the grid
are not subtracted from it. They count as supply. The LSE's own peak day can differ: it files that day, and
the Commission (CEC) adjusts it to the time of the system peak (Appendix A, pp. 4 and 9).

### 4. Which PRM applies to 2026 and 2027?

18% in both years, the same in every hour ([D.25-06-048][d25], OP 6, p. 123; [2026 guide][g26], 2, p. 5 and 5.3,
p. 16; [2027 guide][g27], 2, p. 7 and 5.3, pp. 14-15). Both templates carry 18 for each month. The year before
it was 17% ([User's Guide rev. 36][ug36], "Planning Reserve Margin", p. 25).

The "effective PRM" is separate: 1,260 to 2,300 MW for June to October, bought by the three large utilities (120-220 MW
SDG&E, 570-1,040 MW each PG&E and SCE). It is worth 3 to 5.5% on top (D.25-06-048, pp. 37-39) and is not part of
an LSE's hourly test. For 2028 the Commission will set the PRM again (p. 39), and capacity will be counted as UCAP
from that year (D.26-07-008, OP 13, p. 199).

### What this changes in `muzayedesiz-yeterlilik`

| Text now | Documents say |
|---|---|
| Storage terms "not confirmed", formula "a draft" | Confirmed in substance, with three differences below |
| Hourly balance with $-C_h$, so charging needs surplus in the same hour | Two separate tests: excess energy over the day, and a state of charge that ignores where the excess is. The lesson's form is stricter |
| Losses split as $\sqrt{\eta}$ on each side | All losses on charging. A full battery can show its whole energy per cycle |
| Power limit $\bar{P}$ is the battery's power | The template's limit is the NQC under contract, energy / 4 for a battery under four hours |
| PRM 18%, "from a search summary" | Right, D.25-06-048, OP 6 |
| Worst day has the highest coincident peak hour | Right |
| First compliance year 2025 | Right ([2027 guide][g27], 4, p. 13) |
| Hourly obligation trading was rejected in D.26-07-008 | Right. The decision found "no demonstrated need" (Conclusion of Law 20, p. 195) |

**Example 4, 120 MW and 240 MWh.** This battery's NQC is 240 / 4 = 60 MW. Recalculated in Python with the lesson's loads:

| Rule | Discharge in hours 18, 19, 20 (MW) | Flat purchase (MW) | Battery is worth (MW) | Charging energy (MWh) |
|---|---|---:|---:|---:|
| Lesson now | 94.1, 94.1, 36.9 | 434.3 | 94.1 | 255.8 |
| Template: hourly limit 60 MW | 60.0, 60.0, 2.8 | 468.4 | 60.0 | 139.6 |
| Decision text: hourly limit Pmax | 99.1, 99.1, 41.9 | 429.4 | 99.1 | 272.7 |

The excess in hours 15 to 21 alone covers the charging energy in all three rows. The quiz question with a 100 MW
and 180 MWh battery has the same issue: its NQC is 45 MW, so under the template the answer is 455 MW and not 420.
The lesson can keep both as general examples if it says they are not the CPUC count.

**Applied on 2026-12-28.** The lesson now states the two tests, counts the battery at its NQC in Example 4
and in the quiz, and names the point on which the decision and the template disagree. A second calculation
with the unrounded load profile gives 139.5 MWh of charging energy for the template row, not 139.6.

[np2]: https://www.ercot.com/files/docs/2024/06/28/02-120126_Nodal.docx
[np4]: https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx
[np6]: https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx
[np9]: https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx
[npjan]: https://www.ercot.com/files/docs/2025/12/22/January-1-2026-Nodal-Protocols.zip
[n1269]: https://www.ercot.com/files/docs/2025/05/19/1269NPRR-18-PUCT-Report-051525.docx
[n1309]: https://www.ercot.com/files/docs/2026/07/11/1309NPRR-35-PUCT-Report-070926.docx
[n1315]: https://www.ercot.com/files/docs/2026/07/13/1315NPRR-24-PUCT-Report-070926.docx
[i1290]: https://www.ercot.com/mktrules/issues/NPRR1290
[i1309]: https://www.ercot.com/mktrules/issues/NPRR1309
[i1310]: https://www.ercot.com/mktrules/issues/NPRR1310
[i1315]: https://www.ercot.com/mktrules/issues/NPRR1315
[i1323]: https://www.ercot.com/mktrules/issues/NPRR1323
[aordc]: https://www.ercot.com/files/docs/2025/09/22/Aggregate-Operating-Reserve-Demand-Curve-AORDC-Regression-Fit-Parameters-for-RTC-B-Go-Live.xlsx
[asdc]: https://www.ercot.com/files/docs/2025/10/08/Ancillary-Service-Demand-Curve-ASDC-Generator-and-Visualization-Tool.xlsm
[rtcbtf]: https://www.ercot.com/committees/inactive/rtcbtf
[ordc]: https://www.ercot.com/files/docs/2022/05/26/Methodology%20for%20Implementing%20ORDC%20to%20Calculate%20Real-Time%20Reserve%20Price%20Adder.zip
[bien]: https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf
[ptp]: https://www.ercot.com/files/docs/2024/05/14/2024_09_Settlement_Energy_and_PTP_Obligations.pdf
[crr]: https://www.ercot.com/files/docs/2026/02/23/2026_09_Settlement_CRR.pdf
[notice]: https://www.ercot.com/services/comm/mkt_notices/M-C110525-01
[prices]: https://www.ercot.com/mktinfo/prices/index.html
[p323]: https://www.ercot.com/mp/data-products/data-product-details?id=NP6-323-CD
[p212]: https://www.ercot.com/mp/data-products/data-product-details?id=NP4-212-CD
[p412]: https://www.ercot.com/mp/data-products/data-product-details?id=NP4-412-CD
[p788]: https://www.ercot.com/mp/data-products/data-product-details?id=NP6-788-CD
[p791]: https://www.ercot.com/mp/data-products/data-product-details?id=NP4-791-CD
[p905]: https://www.ercot.com/mp/data-products/data-product-details?id=NP6-905-CD
[p190]: https://www.ercot.com/mp/data-products/data-product-details?id=NP4-190-CD
[vcm]: https://www.ercot.com/files/docs/2026/11/18/ERCOT-Verifiable-Cost-Manual-120126.docx
[i1172]: https://www.ercot.com/mktrules/issues/NPRR1172
[p4cp]: https://www.ercot.com/mktinfo/data_agg/4cp
[p983]: https://www.ercot.com/mp/data-products/data-product-details?id=NP9-83-M
[mna]: https://www.ercot.com/services/comm/mkt_notices/archives
[nprrs]: https://www.ercot.com/mktrules/issues/nprr
[nprrall]: https://www.ercot.com/mktrules/issues/reports/nprr
[m1217]: https://www.ercot.com/calendar/12172026-PUCT-Meeting
[rel1217]: https://www.ercot.com/news/releases
[dcr]: https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf
[sb6]: https://www.ercot.com/files/docs/2025/09/15/89th-Legislative-Session-PPTX-ERCOT-Status-September-2026.pdf
[pfp]: https://www.ercot.com/files/docs/2026/07/23/PUCT-Project-58000-pfp_adopted-9-July-2026.pdf
[rt15]: https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/
[rtsced]: https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%20SCED%20Price%20Adders/
[rel]: https://developer.ercot.com/applications/pubapi/relnotes/
[limits]: https://developer.ercot.com/applications/pubapi/known-limits/
[ewsrev]: https://developer.ercot.com/applications/ews/Document%20Revisions/
[lbmp]: https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6
[nydc]: https://www.nyiso.com/documents/d/guest/demand-curve-model-cy-2026-2027-final-for-filing-affidavit
[nysum]: https://www.nyiso.com/documents/20142/57614757/summer%202026%20icap%20market%20auctions%20040826%20icap.pdf/a6f59999-3f78-5dd1-2560-ad707616655e
[mismenu]: https://mis.nyiso.com/public/menu.htm
[p7]: https://mis.nyiso.com/public/P-7list.htm
[p2a]: https://mis.nyiso.com/public/P-2Alist.htm
[p70a]: https://mis.nyiso.com/public/P-70Alist.htm
[p70c]: https://mis.nyiso.com/public/P-70Clist.htm
[caisora]: https://www.caiso.com/documents/jun-11-2025-opening-comments-on-the-proposed-decision-adopting-local-capacity-obligations-for-2026-2028-flexible-capacity-obligations-for-2026-and-program-refinement-resource-adequacy-program-r-23-10-011.pdf
[s39]: https://www.caiso.com/documents/section-39-market-power-mitigation-procedures-as-of-may-1-2026.pdf
[s30]: https://www.caiso.com/documents/section-30-bid-and-self-schedule-submission-in-california-iso-markets-as-of-may-1-2026.pdf
[appa]: https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf
[s11]: https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf
[s29]: https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf
[s33]: https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf
[s34]: https://www.caiso.com/documents/section-34-real-time-market-as-of-may-1-2026.pdf
[s35]: https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf
[o1294]: https://www.caiso.com/documents/apr-8-2026-order-accepting-tariff-amendment-supporting-the-implementation-of-dame-edam-initiative-er26-1294.pdf
[o3104]: https://www.caiso.com/documents/aug-25-2026-order-granting-waiver-request-edam-settlement-dispute-deadlines-er26-3104.pdf
[o230]: https://www.caiso.com/documents/nov-20-2026-order-granting-waiver-request-edam-settlement-dispute-deadlines-er27-230.pdf
[edamoct]: https://www.caiso.com/documents/extended-day-ahead-market-performance-october-report.pdf
[bpmmi]: https://bpmcm.caiso.com/BPM%20Document%20Library/Market%20Instruments/BPM_for_Market%20Instruments_V96_Clean.doc
[g26]: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/guides-and-resources/2026-ra-slice-of-day-filing-guide.pdf
[g27]: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/guides-and-resources/2027-resource-adequacy-filing-guide-final.pdf
[ug36]: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/guides-and-resources/rashowing_template_usersguide_rev36.pdf
[ug39]: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/guides-and-resources/sod-template-users-guide-version-39.pdf
[t36]: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/guides-and-resources/rashowingtemplate_rev36.xlsm
[t39]: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/guides-and-resources/rashowingtemplaterev39updated-sept-2026.xlsm
[d22]: https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M488/K540/488540633.PDF
[d23]: https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M505/K753/505753716.PDF
[d25]: https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M571/K237/571237404.PDF
[d26]: https://docs.cpuc.ca.gov/PublishedDocs/Published/G000/M610/K575/610575803.PDF
[lfa]: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/load-forecast-document---track-1-ra-decision-june-2026.pdf
[ins27]: https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/energy-division/documents/resource-adequacy-homepage/resource-adequacy-compliance-materials/load-forecast/ra-2027-demand-forecast-instructions.pdf
