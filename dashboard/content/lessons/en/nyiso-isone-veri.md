---
id: nyiso-isone-veri
track: veriye-dokunma
title: "Getting data from NYISO, ISO-NE and the Southeast"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
source_metadata_lang: tr
sources:
  - title: "NYISO Market Administration and Control Area Services Tariff (MST), yayım 2026-12-07"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.12 (Locality), §2.18 (Reference Bus, RTC), §17.1.1 ve §17.1.5 (LBMP, zone, PDF s. 564-565 ve 588), §4.1.3 (uplift raporları), §4.2.1.1 ve §4.2.5 (day-ahead takvimi), §6.3 (teklif açıklaması), §7.2 ve §7.4 (fatura ve düzeltme), §20.1-20.3 (fiyat düzeltme)"
  - title: "EIA: NYISO 5 dakikalık bölge fiyatları, 2025 1. ve 2. çeyrek"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q1.csv"
    section: "11 bölge için LMP, Congestion, Loss. İkinci çeyrek dosyası 2025Q2 adıyla, 2025-06-23'e kadar"
    date: "2025-06-24"
  - title: "gridstatus istemci kodu, nyiso.py (main, commit fc02dee, 2026-12-26)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/fc02dee6f6d1ea5b3caa5ad3530610c225077513/gridstatus/nyiso.py"
    section: "Dosya yolları, klasörler, zaman damgaları, tıkanıklık işareti yorumu. İkincil"
  - title: "gridstatus PR #960: NYISO kaynak geçişi"
    url: "https://github.com/gridstatus/gridstatus/pull/960"
    section: "Yeni sunucu ve klasör adları. İkincil, #961 ile birlikte. MIS'in durduğu bilgisi NYISO'nun kendi liste sayfalarıyla uyuşmaz"
  - title: "NYISO MIS dosya listeleri: P-2A, P-7, P-70A, P-70C"
    url: "https://mis.nyiso.com/public/P-7list.htm"
    section: "2026-12-28'de başka bir ağdan okundu: isolf, btmactualforecast ve btminstalledcapacitytracking güncel; P-2A on günlük düz CSV listeler"
  - title: "NYISO, LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion; s. 9: Reference Bus Marcy. 2026-12-28'de başka bir ağdan okundu"
  - title: "NYISO MIS kamu veri kataloğu, apis.io"
    url: "https://apis.io/apis/nyiso/nyiso-mis-public-data/"
    section: "Rapor aileleri, 2026-07-27 anonim erişim denemesi. İkincil"
  - title: "Potomac Economics, 2025 State of the Market Report for the NYISO, 2026-05-19"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "RTC ufku ve çalışma sıklığı"
  - title: "Potomac Economics, NYISO Quarterly Report Q1 2026, 2026-07-20"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/NYISO-Quarterly-Report_2026Q1_revised_7-20-2026.pdf"
    section: "ICAP spot ortalamaları"
  - title: "ISO-NE Market Rule 1, Sections 1-12, sayfalar yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.8.2 (strike), III.1.10.1A, III.1.10.8(b), III.2.5(b), III.2.7(a) ve (j), III.2.8(b), III.2.9A(a), III.2.9B, III.3.2.1(q), III.3.6.1-III.3.6.3"
  - title: "ISO-NE Tariff Attachment D, Information Policy, yürürlük 2024-07-26, ER24-138-000"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/attach_d/attachment_d.pdf"
    section: "3.0(a)"
  - title: "ISO-NE Market Rule 1, Sections 13-14"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf"
    section: "III.13.7.2.5, yürürlük 2026-10-01, ER26-3379-000"
  - title: "ISO-NE Billing Policy"
    url: "https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf"
    section: "2.2"
  - title: "ISO-NE Web Services Data"
    url: "https://www.iso-ne.com/participate/support/web-services-data"
    section: "API v1.1, erişim başvurusu"
  - title: "ISO-NE Web Services API v1.1 belgesi"
    url: "https://webservices.iso-ne.com/docs/v1.1/"
    section: "Kaynak grupları, biçimler"
  - title: "ISO Express raporları"
    url: "https://www.iso-ne.com/isoexpress/web/reports/pricing"
    section: "Fiyat ve açıklama raporu bağlantıları, 2026-12-28 testi"
  - title: "ISO-NE Legal and Privacy"
    url: "https://www.iso-ne.com/legal-privacy"
    section: "Kullanım şartları"
  - title: "ISO-NE Day-Ahead hourly LMP dosyası, 2026-10-01"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261001.csv"
    section: "Canlı. 28,968 satır, HE08 Hub satırı, kimlik testi"
  - title: "ISO-NE beş dakikalık final LMP dosyası, 2026-10-29 HE17-HE20"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-final/lmp_5min_20261029_16-20.csv"
    section: "Saatlik fiyatın bileşen yuvarlaması. Aynı sınama 2026-10-15 dosyasında da yapıldı"
    date: "2026-12-28"
  - title: "FERC, 196 FERC ¶ 61,198, ER26-3176-000, 2026-09-14"
    url: "https://www.iso-ne.com/static-assets/documents/100039/er26-3176-000.pdf"
    section: "P 1, 3, 20, 62: strike tabanı, yürürlük 2026-10-22"
  - title: "ISO-NE key stats: markets"
    url: "https://www.iso-ne.com/about/key-stats/markets"
    section: "FCA sonuçları"
  - title: "FERC, 194 FERC ¶ 61,249, ER26-925-000, 2026-03-30"
    url: "https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf"
    section: "Prompt kapasite piyasası, yürürlük 2026-03-31"
  - title: "gridstatus istemci kodu, isone.py"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/isone.py"
    section: "Oturum çerezi, Location uyarısı. İkincil"
  - title: "Potomac Economics, EMM Comments on DAAS Reforms, 2026-08-06"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf"
    section: "Mart 2025 başlangıcı, Gaussian Mixture Model takvimi"
  - title: "SEEM Market Rules, Mayıs 2024"
    url: "https://southeastenergymarket.com/wp-content/uploads/SEEM-Market-Rules-1.pdf"
    section: "IV.C (fiyat), IV (ATC), V (raporlar), VI.A (saklama)"
  - title: "SEEM Business Practices Manual"
    url: "https://southeastenergymarket.com/wp-content/uploads/SEEM-Business-Practices-Manual.pdf"
    section: "3.6.1"
  - title: "SEEM FAQ"
    url: "https://southeastenergymarket.com/faq/"
    section: "Ürün, 4 MW alt sınır, Kasım 2022 başlangıcı, FERC raporlaması"
  - title: "SEEM 2025 Annual Report, Independent Market Auditor"
    url: "https://southeastenergymarket.com/wp-content/uploads/2025-Annual-Report.pdf"
    section: "Hacim, fiyat aralığı, OASIS karşılaştırması"
  - title: "FERC Accepts SEEM Settlement, 2026-01-05"
    url: "https://southeastenergymarket.com/wp-content/uploads/FERC-Accepts-Southeast-Energy-Exchange-Market-Settlement.pdf"
    section: "Saatlik ortalama fiyat açıklaması"
  - title: "SEEM TSP NFEETS Contacts and Links"
    url: "https://southeastenergymarket.com/wp-content/uploads/SEEM-TSP-NFEETS-Contacts-and-Links-2.pdf"
    section: "İletim sağlayıcı listesi, OASIS bağlantıları"
  - title: "WRI, Southeast energy market: missed cost savings"
    url: "https://www.wri.org/technical-perspectives/southeast-energy-market-missed-cost-savings"
    section: "Saatlik fiyat yayını başladı. İkincil"
  - title: "18 CFR 35.10b"
    url: "https://www.law.cornell.edu/cfr/text/18/35.10b"
    section: "EQR kapsamı ve tarihleri"
  - title: "FERC Order 917, 2026-03-24"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-03-24/html/2026-05709.htm"
    section: "P 64, yeni tarihler XBRL-CSV sistemi açılınca işler"
  - title: "PUDL, FERC EQR veri sayfası"
    url: "https://catalystcoop-pudl.readthedocs.io/en/latest/data_sources/ferceqr.html"
    section: "Tablolar, boyut, geriye dönük revizyon. İkincil"
  - title: "EIA-930 Balance dosyası, Temmuz-Aralık 2026"
    url: "https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv"
    section: "Dosya tarihi 2026-12-27. Demand, Net Generation, Total Interchange"
  - title: "Form EIA-930 yönergesi"
    url: "https://www.eia.gov/survey/form/eia_930/instructions.pdf"
    section: "Interchange işareti"
  - title: "EIA-930 Reference Tables, 2026-12-28 okuması"
    url: "https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx"
    section: "60 ABD balancing authority, 53'ü talep verir"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ICE hub tablosu"
quiz:
  - q: "A row in a NYISO price file reads `LBMP` 35.40, `Marginal Cost Losses` 0.40, `Marginal Cost Congestion` 5.00. The published congestion column has the opposite sign to the tariff. What is this row's energy component, in dollars/MWh?"
    choices: ["30.00", "35.00", "40.00", "40.80"]
    answer: 2
    why: "E = LBMP - L + C = 35.40 - 0.40 + 5.00 = 40.00. The +5.00 in the file is -5.00 in the tariff, so congestion lowers the price here. 30.00 is the mistake of adding the column the ISO-NE way. The check is simple: every row in the same interval must give the same E."
  - q: "An offer dated 2026-03-15 will be released with a lag in ISO-NE and in NYISO. On what day does it open in ISO-NE?"
    choices: ["2026-06-15", "2026-07-01", "2026-08-01", "2026-06-13"]
    answer: 1
    why: "The ISO-NE rule does not count days. It releases on the first day of the fourth calendar month after the month the offer applied to: March + 4 = July, which is 108 days. 2026-06-15 is NYISO's three-month rule. 2026-06-13 assumes a fixed 90 days. In ISO-NE the lag ranges from 90 to 123 days, so set the job scheduler to the 1st of the month."
  - q: "A SEEM match: Bid 50, Offer 34, seller's loss cost 1.20 and buyer's 0.60 dollars/MWh. The Offer has no price cap. What is the Energy Exchange Price, in dollars/MWh?"
    choices: ["41.70", "42.00", "42.30", "42.90"]
    answer: 2
    why: "P = (50 + 34)/2 + (1.20 - 0.60)/2 = 42 + 0.30 = 42.30. Check: the buyer gains 50 - 42.30 - 0.60 = 7.10 and the seller 42.30 - 34 - 1.20 = 7.10. The rule splits the net benefit equally. 42.90 adds the losses together, and 41.70 flips the sign of the difference."
  - q: "Your parser expects 24 hours per location in the ISO-NE day-ahead file and reads the hour with `int(hour)`. What happens with the 2026-11-01 file, which has 1,207 locations?"
    choices: ["The file has 28,968 rows, no problem", "The file has 30,175 rows, and the `02X` label cannot be converted", "The file has 27,761 rows, one hour is missing", "The file is in UTC, so the hours do not change"]
    answer: 1
    why: "The US went back to standard time that morning. The day has 25 hours: 1,207 × 25 = 30,175. The repeated hour is written `02X`, and on that day the Hub got two different prices, 37.10 and 39.49. 1,207 × 23 = 27,761 is the count for the 23-hour day in spring. The label is local Eastern time, not UTC."
  - q: "You need an hourly price indicator for the Southeast for last week. What is the best open route?"
    choices: ["EIA's ICE hub file", "The hourly weighted average match price in the SEEM daily report", "Last week's rows in FERC EQR", "The EIA-930 balance file"]
    answer: 1
    why: "The SEEM Daily report is published by 06:00 Central the next day and needs a free account. It covers only non-firm 15-minute trades, so it is an indicator, not a regional price. The EIA hub list has no Southeast hub. EIA-930 carries no prices. EQR arrives a month after the quarter ends, 122 days late in the worst case."
---

This lesson covers the public data of three regions: NYISO (New York), ISO-NE (New England) and the Southeast, which has no central market. Each is a different case. ISO-NE gives nodal prices as plain CSV, with no account. NYISO publishes prices openly, but it is moving its file server, and it writes the congestion column with the opposite sign. The Southeast has no clearing price at all. Vertically integrated utilities run their own plants, and the public sees four thin layers. Getting the data is half the job. The other half is checking that each row is right. So this lesson does not stop at listing file names. For each source it sets up a check you can recompute: row count, component sum, hub average, release date, SEEM price and the EIA balance.

## How it works

### NYISO: open data, a moving address

**First, the limits.** No NYISO file could be read directly from the test network, on 2026-11-01 or on 2026-12-28. MIS's list pages and NYISO's LBMP course were read from another network on 2026-12-28. The `*.nyiso.com` names did not resolve in DNS, and `oasis-postings.prod.nysdi.com` returned a CloudFront 403 "Request blocked". So this part rests on the tariff, the market monitor, the `gridstatus` client code and EIA's copy of the zone prices. Try from your own network. From a US connection, this repository's `usgrid` client read the 2026-11-01 day-ahead file: 19,150 rows, 766 locations.

**Two archives.** The old archive is MIS (Market Information System): `http://mis.nyiso.com/public/`. It carries about sixty report families: LBMP, ancillary service prices, load, forecasts, constraints, interface flows and uplift. LBMP (locational bus marginal price) is NYISO's name for the LMP. MIS is not a REST service. You know the file path pattern: `csv/{dataset}/{YYYYMMDD}{dataset}{_zone veya _gen}.csv`. A third-party test got a 200 without a key on 2026-07-27.

The new address is `oasis-postings.prod.nysdi.com`: `{FOLDER}/CSV/{YYYY/MM/DD}/{filename}-{YYYYMMDD}.csv`. `gridstatus` (an open-source Python client) now reads almost every daily series from here, back to 1999 for day-ahead prices. The client's notes say MIS stopped updating `isolf`, `btminstalledcapacitytracking` and `btmactualforecast` in October 2026. NYISO's own list pages show all three updated on 2026-12-27 or 2026-12-28, so check the date on the list page before you drop MIS. Since 2026-11-23 the fuel mix lists solar separately, and only the new server shows it. Apart from the list pages, all this comes from the client's code and change log. Its pull request adds that NYISO's own load page links to the new server. That server chains to the GlobalSign Root R46 certificate. Older certificate stores lack it, so you may see a TLS error before the 403. On 2026-12-28 `certifi` 2026.10.23 connected without one.

**Schedule, per the 2026-12-07 tariff text.**

- Offers and LSE load forecasts are due by 5 a.m. the day before. An LSE (load-serving entity) is the organization that carries retail load.
- SCUC (security constrained unit commitment) sets the day-ahead LBMP. NYISO publishes the schedule by 11:00. Unit schedules are confidential: "All schedules shall be considered proprietary" (§4.2.5). What gets published is the statewide total.
- RTD (Real-Time Dispatch) runs every five minutes over five time points. Only the first point is binding.
- RTC (Real-Time Commitment) runs every 15 minutes and looks at ten points in time, 15 minutes apart. The tariff puts the period at two hours and fifteen minutes in §2.18 and at two and a half hours in §4.4.1.1.

**Corrections.** A price stands unless NYISO reserves it for correction. For a real-time price, notice is due by 17:00 on the calendar day after the operating day. For day-ahead it must come before the operating day starts. A reserved price is corrected within 2 business days (day-ahead) or 4 business days (real-time). After that only FERC or a court can change it (§20.3). Settlement lives longer: an invoice stays open for review for 5 months after it is first issued, and the corrected invoice comes at about day 120 (§7.4.1).

**Capacity.** ICAP monthly reports sit in yearly folders under `nyiso.com/documents/20142/{year_code}`. The client keeps the folder code by hand (56195933 for 2026). `icap.nyiso.com` could not be reached in the test. There are three auctions: a six-month strip, a monthly auction and a spot auction. Besides the statewide area there are three Localities: New York City (zone J), Long Island (zone K), and zones G to J together (§2.12). According to the monitor's report, spot averaged \$6.25/kW-month in New York City and \$3.37/kW-month everywhere else in the first quarter of 2026.

### ISO-NE: the most open system

ISO Express offers two routes. Neither needs an account.

| Route | Example | Access, 2026-12-28 |
|---|---|---|
| Static history | `/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_YYYYMMDD.csv` | No cookie needed, redirects to the `/histRpts/...` path |
| Dynamic report | `/transform/csv/fiveminlmp/current?type=prelim` | A cold request gets 403. Open any public page first to get a session cookie. Some reports need both `start` and `end` |

Every row in the file is tagged: `C` comment, `H` the two header rows, `D` data, and `T` a closing row with the row count. One `C` row gives the generation time: "Report generated: 09/30/2026 12:42:14 EDT". On 2026-10-01 there were 1,207 locations: 1,139 network nodes, 32 hub nodes, 20 demand response zones, 8 load zones, 7 external nodes and 1 hub.

**API.** `https://webservices.iso-ne.com/api/v1.1` offers about 90 resource groups and returns XML and JSON. It needs HTTP Basic, and an anonymous call gets 401. You apply for an account through the "Requests to Access Software and Systems" page. The documentation is public and states no rate limit. The API only adds convenience. Prices need no account.

**The license is the real barrier.** The terms of use say: "Any duplication of the Content or non-personal use may violate copyright, trademark, and other laws." Open access is not permission to redistribute.

**Schedule.** Day-ahead offers close at 10:30 the day before (III.1.10.1A). Results come out by 13:30 (III.1.10.8(b)). In the 2026-11-01 samples the generation stamps fell between 12:42 and 13:24 EST, and on 2026-09-14 one ran late to 14:42.

The real-time price is published twice. The preliminary file arrives at about 00:07 the next day, and the final file usually between 10:45 and 16:30 on the next business day. The rule sets an upper limit of five business days (III.2.9A(a)). Anything beyond that needs an emergency filing at FERC. In a 10-day test in October 2026, only 2 of 286,059 location-hours changed, the largest difference was \$0.11, and the Hub did not change at all. Both changes were at the Roseton interface with New York. That is the result of a calm month, and it proves nothing about stressed days.

The day-ahead result is final once published. The one exception is a notice given before 00:01 on the operating day, in which case the correction comes within 3 business days (III.2.9B). For meter data, the Correction Limit is 101 days after the month's last operating day (III.3.6.1). Resettlements show up on the monthly statement issued on the first Monday after the 9th of the month.

**Capacity.** FCA 18 (Forward Capacity Auction) cleared 31,556 MW for 2027/28 at \$3.580/kW-month in 2024. It is the last forward auction. FERC accepted the prompt market on 2026-03-30 in ER26-925, and the rule took effect on 2026-03-31. The new auction is held about a month before the period. Masked reconfiguration offers are in the `hbfcmara` and `hbfcmmra` files.

**Day-ahead ancillary services (DASI).** Since March 2025 ISO-NE has sold four products as call options written on the RT Hub: TMSR (ten-minute spinning reserve), TMNSR (ten-minute non-spinning), TMOR (thirty-minute operating reserve) and Energy Imbalance Reserve. Results are in the `daasreservedata` file and strikes in `daasstrikeprices`. A rule change in October 2026 changed what the strike file means; the Calculation section shows how.

### The Southeast: no price, four layers

There is no central clearing here. So do not look for a single number called "the Southern price". There are four sources, and none is enough on its own.

- **SEEM (Southeast Energy Exchange Market).** Running since November 2022. It covers about two dozen entities, 12 states and more than 180,000 MW of capacity. The product is 15-minute non-firm energy on unused transmission capacity, with a 4 MW minimum. The transmission charge is \$0/MWh, and losses are paid separately. Offers are submitted between 7 days and 15 minutes before the interval. 2025 volume was 1,303,000 MWh, and segment average prices ranged from \$20 to \$90/MWh.
- **EIA-930.** Gives hourly demand, generation, fuel and interchange for 60 US balancing authorities, such as `SOCO`, `TVA`, `DUK`, `CPLE` and `FPL`. 53 of them report demand. No prices.
- **FERC EQR (Electric Quarterly Report).** The sellers' record of priced transactions. The seller's name is visible, and it covers everything from 5-minute spot trades to multi-year PPAs (power purchase agreements). Every public utility files, and so do non-public-utility entities whose annual wholesale sales exceed 4,000,000 MWh. The volume is large: the raw data is about 100 GB, and old filings can be revised years later.
- **Utility OASIS.** Transmission providers publish ATC (available transfer capability, the spare capacity for sale) under their own tariff methods. The examples are on OATI webOASIS. That server timed out from the test network, so its content and access rules could not be verified.

| Need | Best open route | Lag |
|---|---|---|
| Latest indicator | SEEM prior-hour average. It comes from the 2026-01-05 settlement. WRI says it is live; the format was not verified | An hour or more |
| Hourly, daily | SEEM Daily report, weighted average match price | 06:00 Central the next day |
| Monthly range | SEEM Monthly report | 5th business day |
| Real bilateral price, named seller | FERC EQR | One month after the quarter ends |
| Traded index | No open source. EIA has no Southeast hub | None |
| Load and fuel | EIA-930 | Hours to a day |

SEEM reports need a free account. The page says "anyone can view Public Data", but `/reports/` redirects to a login page. SEEM shows only its own trades. On the 20 largest single-segment paths between April 2025 and April 2026, the auditor counted 625,062 MWh of SEEM trades and 661,223 MWh of OASIS hourly reservations. So hourly bilateral trading is about the same size.

The non-RTO West is a different case. Mid-C and Palo Verde are traded hubs in EIA's ICE files. The details are in the "Getting data from CAISO, WEIM and the West" lesson.

### Offer data: delayed and masked

Both ISOs publish all offers without names, three to four months late. The ISO-NE offer file has no column for cleared quantities, and NYISO treats unit schedules as confidential.

| | NYISO | ISO-NE |
|---|---|---|
| Rule | MST §6.3, effective 2010-06-30 | Information Policy 3.0(a), effective 2024-07-26 |
| Lag | Three months after the offer is submitted | The first day of the fourth calendar month after the month it applied to |
| Mask | No names, but individually trackable | No asset, owner or organization names, but individually trackable |
| Verification | Rule read, files not seen | On 2026-12-28 August had opened and September had not |

The masked ID persists. In ISO-NE, 365 of the 369 assets on 2026-07-31 were also there on 2026-06-01, and 356 on 2025-07-31. The 2026-07-31 day-ahead file carries 8,856 rows, 110 participants and 369 assets. A row holds `Economic Maximum`, `Economic Minimum`, `Unit Status`, start-up and no-load prices, and up to 10 segment price and MW pairs.

There are exceptions that carry names. ISO-NE's `monthlyassetncpc` gives NCPC credits by asset name, for example `MANCHESTER 10/10A CC`. NCPC (Net Commitment Period Compensation) is ISO-NE's uplift payment. In NYISO, the Resource-Specific Uplift Report gives a monthly total for each generator and comes out no later than 90 days after month end (§4.1.3.3). SEEM's masked data also arrives with a four-month lag.

## Calculation

Once you have pulled the data, run the checks below on each file. Each one comes from a rule or from the file's own identity.

### Row count

::: formul
$$N_{satir}=N_{lok}\times N_{saat},\qquad N_{saat}\in\{23,24,25\}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $N_{satir}$ | Rows in the file | rows | Definition |
| $N_{lok}$ | Number of locations in the file, 1,207 on 2026-10-01 | count | ISO-NE DA file |
| $N_{saat}$ | Hours in the day. 23 or 25 on a clock-change day | hours | Live file, `02X` label |

The offer file follows the same pattern: 369 assets × 24 hours = 8,856 rows.

### NYISO LBMP and the published sign

::: formul
$$\mathrm{LBMP}_i=\lambda^R+\gamma^L_i+\gamma^C_i$$

$$\gamma^L_i=(DF_i-1)\,\lambda^R,\qquad DF_i=1-\frac{\partial Loss}{\partial P_i},\qquad \gamma^C_i=-\sum_k GF_{ik}\,\mu_k$$

$$C^{dosya}_i=-\gamma^C_i\quad\Rightarrow\quad E=\mathrm{LBMP}_i-L^{dosya}_i+C^{dosya}_i$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $\lambda^R$ | Reference Bus system marginal price. Marcy in NYISO | \$/MWh | MST §2.18, §17.1.1 |
| $\gamma^L_i$ | Marginal loss component | \$/MWh | MST §17.1.1 |
| $DF_i$ | Delivery factor | unitless | MST §17.1.1 |
| $Loss$, $P_i$ | NYCA losses, injection at bus $i$ | MW | MST §17.1.1 |
| $\gamma^C_i$ | Congestion component as the tariff defines it | \$/MWh | MST §17.1.1 |
| $GF_{ik}$ | Shift factor of bus $i$ on constraint $k$ | unitless | MST §17.1.1 |
| $\mu_k$ | Shadow price of constraint $k$, limited by the Transmission Shortage Cost | \$/MWh | MST §17.1.1, §17.1.4 |
| $L^{dosya}_i$ | The `Marginal Cost Losses ($/MWHr)` column in the file | \$/MWh | gridstatus, EIA copy |
| $C^{dosya}_i$ | The `Marginal Cost Congestion ($/MWHr)` column in the file | \$/MWh | gridstatus, EIA copy |
| $E$ | Energy component. The same at every location in an interval, because $\lambda^R$ is shared | \$/MWh | Follows from the definition |

For a zone price, the tariff takes a load-weighted average of each component, with weights that sum to one (§17.1.5).

::: dikkat
**The posted sign is the reverse of the tariff's.** The tariff adds congestion, and the file column carries the opposite sign. EIA's copy of the five-minute zone prices shows it. From 2025-01-01 to 2025-06-23, congestion differed between zones by at least 5 cents in 37,327 intervals. With the reversed sign, $E$ agreed across all 11 zones within 2 cents in every one of them. With the plain sign it agreed in none. EIA's day-ahead files give the same result in all 9,312 such hours from January 2024 to June 2025. NYISO's own LBMP course writes the same rule: LBMP is energy plus loss minus congestion (pp. 8 and 32). `gridstatus` flips the column, so that a positive number raises the price. Run the same check on your first file: compute $E$ for all locations with both signs. The right sign gives a single value within an interval.
:::

### ISO-NE row identity, hub and hourly price

::: formul
$$LMP_{i,h}=E_h+C_{i,h}+L_{i,h}$$

$$P_{Hub,h}=\frac{1}{N}\sum_{n=1}^{N}LMP_{n,h}$$

$$\overline{LMP}_{i,h}=\sum_{k\in\{E,C,L\}}\mathrm{round}\left(\frac{1}{12}\sum_{t=1}^{12}k_{i,t},\ 2\right)$$

$$P_{Zone,h}=\frac{\sum_n w_{n,h}\,LMP_{n,h}}{\sum_n w_{n,h}}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $LMP_{i,h}$ | `Locational Marginal Price` | \$/MWh | III.2.5, III.2.6.1 |
| $E_h$ | `Energy Component`, the same at all locations | \$/MWh | Live test |
| $C_{i,h}$ | `Congestion Component`, added with its sign as is | \$/MWh | Live test |
| $L_{i,h}$ | `Marginal Loss Component` | \$/MWh | Live test |
| $N$ | Number of hub nodes, 32 | count | Live file, III.2.8(b) |
| $k_{i,t}$ | Five-minute value of component $k$: energy, congestion or loss. 12 intervals an hour | \$/MWh | III.2.5(b), live test |
| $w_{n,h}$ | Node load. In real time, the State Estimator load distribution | MW | III.2.7(a), (j) |

The rule says only "integrated"; the files show the method. Each component is averaged over the 12 intervals and rounded to a cent, and then the three are added. This reproduced all 9,656 location-hours checked: HE17 to HE20 on 2026-10-15 and 2026-10-29. Averaging the LMP column and rounding once does not work. Hub HE17 on 2026-10-29 averages 36.5483, which rounds to 36.55, but the published value is 36.54.

The zone calculation does not match exactly either. The weight file is hourly and in whole MW, while the real calculation is 5-minute. For Vermont (4003) on 2026-09-01, all 24 rebuilt values came out below the published ones, by up to \$0.105. You can reproduce the hub and the row identity, but you can only approximate the zone price. Weights come out around the 20th of the following month.

### Release date

::: formul
$$T^{ISO\text{-}NE}(d)=\mathrm{ilk}\big(\mathrm{ay}(d)+4\big),\qquad T^{NYISO}(d)=d+3\ \text{months}$$

$$\Delta(d)=T(d)-d$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $d$ | The day the offer applied to. In NYISO, the day it was submitted | date | Attachment D 3.0(a), MST §6.3 |
| $T$ | The day the file opens. $\mathrm{ay}(d)$ is the month of $d$, and $\mathrm{ilk}(m)$ is the first day of month $m$ | date | Same |
| $\Delta$ | Lag | days | Calculation |

For ISO-NE, scanning every day from 2020 to 2030 puts $\Delta$ between 90 and 123 days. 90 comes on January 31 in non-leap years. 123 comes on May 1, July 1 and October 1. NYISO's release frequency and file names are not known, so $T^{NYISO}$ is only the rule's lower bound.

### SEEM price

::: formul
$$P=\frac{B+O}{2}+\frac{1}{2}\left(L_S-L_B\right),\qquad P^{*}=\min\left(P,\bar P_O\right)$$

$$\text{Benefit}=(B-O-L_S-L_B)\times MWh$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $P$ | Energy Exchange Price | \$/MWh | Market Rules IV.C |
| $B$, $O$ | Bid and Offer price | \$/MWh | Market Rules IV.C |
| $L_S$, $L_B$ | Losses paid by the seller and by the buyer | \$/MWh | Market Rules IV.C |
| $\bar P_O$ | The price cap written in the Offer, if any | \$/MWh | Market Rules IV.C |
| $P^{*}$ | The price after the cap | \$/MWh | Market Rules IV.C |

The algorithm maximizes total benefit after losses along the contract path. The logic of the formula follows from the algebra: the buyer's gain is $B-P-L_B$ and the seller's is $P-O-L_S$. Substitute $P$ and both come to $(B-O-L_S-L_B)/2$. So the rule splits the net benefit equally. If the cap binds, benefit shifts to the buyer, and the total does not change.

That is why the SEEM price is neither a marginal-cost price nor a regional price. It is each match's own midpoint. The auditor writes that bid-offer spreads under \$3 most likely did not match because they could not cover losses.

### EIA-930 balance and EQR lag

::: formul
$$D=NG-TI$$

$$\Delta^{EQR}=T_{son}-d,\qquad T_{son}=T_{Q}+1\ \mathrm{ay}$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $D$ | `Demand (MW)` | MW | EIA-930 live file |
| $NG$ | `Net Generation (MW)` | MW | Same |
| $TI$ | `Total Interchange (MW)`, net outflow positive | MW | Same. Sign from the EIA-930 instructions |
| $T_{son}$ | Filing deadline: April 30, July 31, October 31, January 31 | date | 18 CFR 35.10b, Order 917 P 64 |
| $T_{Q}$ | Last day of the quarter. $1\ \mathrm{ay}$ is one month | date | Same |
| $d$ | Transaction day | date | |

The balance does not hold equally well everywhere. From 1 July to 27 December 2026 it was exact in all 4,297 hours of SOCO and in 4,271 of 4,272 hours of DUK, but in only 279 of 4,297 hours of TVA. So a gap at TVA says little about your parser.

On the 2026 calendar, $\Delta^{EQR}$ runs from 30 to 122 days. These dates apply today and will change. The current CFR text already reads July 31 (Q1), October 31 (Q2), January 31 (Q3) and April 30 (Q4). FERC, however, said it will not apply this change until the new XBRL-CSV system opens. That date has not been announced.

### DASI strike file

::: formul
$$K=\max\big(\max(\hat P_{Hub}+10,\ 0),\ K_{floor}\big)$$

$$\text{Close-out}=\max(P^{RT}_{Hub}-K,\ 0)\times Q$$
:::

| Term | Meaning | Unit | Source |
|---|---|---|---|
| $K$ | `Strike Price` | \$/MWh | III.1.8.2 |
| $\hat P_{Hub}$ | Expected hourly RT Hub price | \$/MWh | III.1.8.2 |
| $K_{floor}$ | Daily floor, the marginal cost of an efficient distillate-fired gas turbine | \$/MWh | III.1.8.2 |
| $P^{RT}_{Hub}$ | Hourly RT Hub price | \$/MWh | III.3.2.1(q) |
| $Q$ | Obligation | MWh | III.3.2.1(q) |

::: dikkat
**The floor changed what the file means.** FERC accepted the floor on 2026-09-14 in ER26-3176-000, effective 2026-10-22. The `GMM Calculated Strike Price` and `Floor` columns start with delivery on 2026-10-22, when the floor was still 0. It first bound for delivery on 2026-10-23, at \$270.17, and that day the strike was flat across all hours. The floor is set daily: for delivery on 2026-12-28 it was \$161.13. In the seven delivery days checked from 10-23 to 12-29, the expected Hub price never passed \$73.26. So the option is far out of the money, and what is being sold now is tail risk.

The gap between the GMM strike and the expected Hub is not a flat \$10. In files calculated at about 10:30 it ran from 6.79 to 13.79. The file for 2026-12-29, still on its 05:08 run, showed exactly 10.00 in every hour. Most likely the strike comes from the early run and the expected price from the later one. That is an inference.
:::

## Example

::: ornek
The ISO-NE and EIA rows are real, and every number was recomputed from the files on 2026-12-28. HE08 is the hour 07:00-08:00 (hour ending). The two-bus NYISO table and the SEEM numbers are **illustrative**. The rules are real.

**1. Row count (real).** `WW_DALMP_ISO_20261001.csv` was downloaded. The `D`-tagged rows were counted: 28,968. 1,207 locations, 24 hours.

$$1{,}207\times 24=28{,}968$$

On the clock-change day, 2026-11-01, the expected count is 1,207 × 25 = 30,175. The file gives exactly that.

**2. Row identity (real).** The Hub row in the same file:

```text
"D","10/01/2026","08","4000",".H.INTERNAL_HUB","HUB",45.56,45.27,0.08,0.21
```

$$45.27+0.08+0.21=45.56$$

The identity held on all 28,968 rows. In HE08, `Energy Component` took a single value: 45.27.

**3. Hub average (real).** The 32 rows with `Location Type = HUB NODE`, HE08. The average is 45.5562; the published value is 45.56.

**4. Hourly real time (real).** Hub, 2026-10-29, final files.

| Hour | Average of 12 intervals | Rounded energy + congestion + loss | Published |
|---|---:|---:|---:|
| HE17 | 36.5483 | 36.37 + 0.00 + 0.17 = 36.54 | 36.54 |
| HE18 | 57.4042 | 57.07 + 0.02 + 0.32 = 57.41 | 57.41 |
| HE19 | 60.5567 | 60.18 + 0.07 + 0.31 = 60.56 | 60.56 |
| HE20 | 43.7208 | 43.33 + 0.08 + 0.31 = 43.72 | 43.72 |

Rounding each component first gives the published price in all four hours. In HE18 the intervals ranged from 50.84 to 74.19. The hourly number hides that spread.

**5. Preliminary and final (real).** Ten days: eight with 28,968 matches, one with 26,554 and one with 27,761.

$$8\times 28{,}968+26{,}554+27{,}761=286{,}059$$

$$\frac{2}{286{,}059}=0.0007\%$$

The two low days are exact multiples of 1,207, that is 22 and 23 hours. The preliminary file lacks whole hours: HE14 on 2026-10-15, and HE17 and HE18 on 2026-10-20. The final files have all 24.

**6. NYISO sign check (illustrative, then real).** $\lambda^R=40$, $\mu=50$, two buses.

| | $DF$ | $GF$ | $\gamma^L$ | $\gamma^C$ | LBMP | File $L$ | File $C$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 0.97 | -0.20 | -1.20 | +10.00 | 48.80 | -1.20 | -10.00 |
| B | 1.01 | +0.10 | +0.40 | -5.00 | 35.40 | +0.40 | +5.00 |

The right sign, $E=\mathrm{LBMP}-L+C$: for A, 48.80 + 1.20 - 10.00 = 40.00, and for B, 35.40 - 0.40 + 5.00 = 40.00. Both buses give the same result.

Add the column the ISO-NE way, $E=\mathrm{LBMP}-L-C$, and you get 60.00 for A and 30.00 for B. The energy component cannot vary from bus to bus, so the sign is wrong.

Real rows behave the same way. In EIA's copy, 2025-01-13, 21:25 to 21:30 Eastern, Long Island has LBMP 87.38, loss 6.12 and congestion -25.66. West has 34.73, -6.06 and 14.81. The right sign gives 55.60 in both zones. The plain sign gives 106.92 and 25.98.

Zone: buses at 48.80 and 42.00, weights 0.6 and 0.4: 0.6 × 48.80 + 0.4 × 42.00 = 46.08.

**7. Release schedule (real rule).**

| Offer day | ISO-NE release | Lag | NYISO, three months |
|---|---|---:|---|
| 2026-01-01 | 2026-05-01 | 120 days | 2026-04-01 |
| 2026-01-31 | 2026-05-01 | 90 days | 2026-04-30 |
| 2026-07-01 | 2026-11-01 | 123 days | 2026-10-01 |
| 2026-07-31 | 2026-11-01 | 93 days | 2026-10-31 |
| 2026-08-01 | 2026-12-01 | 122 days | 2026-11-01 |

The test confirmed this. On 2026-12-28 `hbdayaheadenergyoffer_20260831.csv` was open, while `_20260901.csv` returned 200 with "No data exists for this period."

**8. SEEM (illustrative).** Bid 40, Offer 30, seller's losses 1.00, buyer's losses 0.50.

$$P=\frac{40+30}{2}+\frac{1}{2}(1.00-0.50)=35.25$$

The buyer gains 40 - 35.25 - 0.50 = 4.25 and the seller 35.25 - 30 - 1.00 = 4.25. Total 8.50. If the Offer cap is 35.10, the price becomes 35.10: the buyer gets 4.40, the seller 4.10, and the total is still 8.50. 10 MW for 15 minutes is 2.5 MWh, so the benefit is 2.5 × 8.50 = 21.25 dollars. The smallest trade, 4 MW, is 1 MWh.

**9. EIA-930 (real).** SOCO, 2026-12-15, the hour ending 18:00: 33,336 - 713 = 32,623 MW, exactly equal to the demand in the file. In the same hour TVA gives 23,724 + 590 = 24,314 MW against a reported 24,316.

**10. EQR (real rule).** A transaction on 2026-07-01 arrives by 2026-10-31 at the latest: 122 days. A transaction on 2026-09-30 arrives 31 days later.

**11. Strike (real).** Delivery 2026-11-02, HE18: GMM 83.15, floor 272.93, expected Hub 73.26.

$$K=\max(\max(73.26+10,\ 0),\ 272.93)=272.93$$

In HE19 the TMSR price was \$10.09, with 343.2 MW designated. Hourly credit: 343.2 × 10.09 = 3,462.89 dollars. Even if the RT Hub were \$120, the close-out would be zero, because 120 < 272.93. Without the floor, HE19's GMM strike of 76.06 would leave a gap of 43.94 dollars/MWh, and the amount would be 343.2 × 43.94 = 15,080.21 dollars.
:::

## Where to find it in the data

::: veri
| System | Report and path | Field or note |
|---|---|---|
| NYISO, day-ahead LBMP | MIS `damlbmp`, new `DAM_LBMP_ZONE`, `DAM_LBMP_GEN` | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)`. Stamp at the start of the 60 minutes |
| NYISO, real time | MIS `realtime`, new `RT_LBMP_ZONE`, `RT_LBMP_GEN` | Stamp at the end of the 5 minutes |
| NYISO, hourly | MIS `rtlbmp`, new `RT_TW_LBMP_ZONE`, `RT_TW_LBMP_GEN` | Time-weighted, start of the 60 minutes |
| NYISO, ancillary services | `damasp`, `rtasp`, new `DAM_ASP`, `RT_ASP` | Start stamp |
| NYISO, load | `pal`, `palIntegrated`, `isolf`, new `RT_ACTUAL_LOAD`, `INT_RT_ACT_LOAD`, `ISO_LF` | Forecast daily, posted between 07:10 and 08:25 EST on the P-7 list |
| NYISO, constraints | `LimitingConstraints`, `DAMLimitingConstraints`, `ExternalLimitsFlows` | End of the 5 minutes, start of the 60 minutes. `gridstatus` reads `ExternalLimitsFlows` as the start of the 5 minutes |
| NYISO, identifiers | `generatorname.csv`, `load.csv` | PTID is NYISO's location number. For example PJM 61847, `PJM_GEN_KEYSTONE` 24065. Reference `NYISO_LBMP_REFERENCE` |
| NYISO, uplift | Zonal report 20 days after month end, resource-specific report 90 days after | MST §4.1.3.2-4.1.3.4. File name not verified |
| ISO-NE, day-ahead | `/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_YYYYMMDD.csv` | `Location ID`, `Location Name`, `Location Type`, `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |
| ISO-NE, hourly RT | `.../rt-lmp/lmp_rt_prelim_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv` | Preliminary: `LMP`, `Energy`, `Congestion`, `Loss` |
| ISO-NE, 5 minutes | `.../5min-rt-final/lmp_5min_YYYYMMDD_00-04.csv` | 4-hour files |
| ISO-NE, identifiers | `Location ID` | 4000 Hub, 4001-4008 load zones, 4010-4018 external, 6352-6385 hub nodes |
| ISO-NE, offers | `.../da-energy-offer/hbdayaheadenergyoffer_YYYYMMDD.csv`, `.../rt-energy-offer/hbrealtimeenergyoffer_YYYYMMDD.csv`, `.../da-dmd-bid/hbdayaheaddemandbid_YYYYMMDD.csv` | `Masked Asset ID`, `Masked Lead Participant ID`, `Segment Price`, `MW` |
| ISO-NE, uplift | `/transform/csv/loadzonencpc?start=`, `/transform/csv/monthlyassetncpc?month=` | Zone 6 to 8 days later, asset about 4 months later |
| ISO-NE, DASI | `/transform/csv/daasreservedata?start=&end=`, `/transform/csv/daasstrikeprices?start=&end=` | Clearing price, designated MW, `Strike Price`, `Floor`, `Expected RT Hub LMP` |
| ISO-NE, load and fuel | `hourlysystemdemand?start=&end=`, `fiveminuteestimatedzonalload?start=&end=`, `genfuelmix?start=` | `Marginal Flag` in the fuel file |
| SEEM | southeastenergymarket.com reports, free account | Daily: hourly weighted average match price. Monthly: min, max, average, ATC. Kept open for 3 months, archived for 5 years |
| EIA-930 | `EIA930_BALANCE_2026_Jul_Dec.csv`, free key for the API | `Demand (MW)`, `Net Generation (MW)`, `Total Interchange (MW)`. 65 columns, no prices |
| FERC EQR | PUDL `core_ferceqr__transactions`, since 2013Q3 | `Transaction Quantity`, `Price`, `Rate Units`, `Standardized Price`, named seller. FERC servers were unreachable from the test network |
| EIA ICE hub | eia.gov/electricity/wholesale | No Southeast or New York. The page lists ERCOT North, but the 2022-2026 files have no row for it; the files carry seven products |
:::

::: dikkat
**Traps, all as of 2026-12-28.**

- **Hour label.** ISO-NE writes 25 hours on 2026-11-01. `.H.INTERNAL_HUB` got \$37.10 at `02` and \$39.49 at `02X`. Do not use `int(hour)`. In spring one hour is missing. In NYISO the `Time Zone` column reads EDT or EST; without it, you infer the repeated hour per location.
- **Preliminary and final schemas differ.** Column names and counts change. Map them when you merge.
- **Several kinds of "nothing".** The answer depends on the path. `/static-transform/csv/histRpts/...` returns 200 with the 31-byte "No data exists for this period." for an offer or final price file that is not out yet. The direct `/histRpts/...` path returns 404 and HTML. `loadzonencpc` returns a header and "0 lines". `daasstrikeprices` and `hourlysystemdemand` return 500 if you leave out `end`. Do not rely on the status code alone.
- **File signatures change.** ISO-NE names have trailing spaces, for example `HC.VERNONHL13.8    `. `gridstatus` notes that `Location` appears more unique than `Location ID`; in the 2026-10-01 file the two match one to one. In the transfer limit file, a new interface means a new column.
- **Slow reads.** Offer files may be generated on first access. Some timed out at 25-40 seconds on 2026-11-01, and on 2026-12-28 they took a few seconds. Retry and keep the timeout long.
- **NYISO file rules.** On MIS only about the last ten days are plain CSV (the P-2A list on 2026-12-28); older data is in monthly zips. The new server has one CSV per day. The daily RT file carries 5-minute RTD rows up to the latest interval and 15-minute RTC rows after it, so do not treat them as one series. Some columns labelled MWH are actually MW. The new server has no counterpart to the old report listing page (P-7), so you take the publication time from the `Last-Modified` header.
- **EIA-930.** The UTC time of the same local midnight varies by area: in summer 05:00 for SOCO and TVA, 04:00 for DUK and FPL. Raw values can be wrong: for the hour ending 20:00 on 2026-11-23, TVA's net generation reads 538,146 MW.
- **A web table does not beat the tariff.** The ISO-NE FCM page still shows \$9,337 for 2026-27. Market Rule 1 III.13.7.2.5 says \$3,500/MWh from 2026-09-01.
- **The mask is not absolute.** A permanent ID, a distinctive `Economic Maximum` and a named NCPC credit could expose an asset. This is an inference and was not tested. Read the terms of use before trying it.
:::
