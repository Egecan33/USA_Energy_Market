# Baseline: the EPİAŞ Transparency Platform (EPTR) and the eptr2 client

State of knowledge as of 2026-11-01 (Europe/Istanbul). This is the reference inventory that the US researchers map onto.

Evidence tags: **[P]** confirmed by a primary source I read (operator document, Official Gazette text, or the eptr2 source code). **[L]** confirmed by my own live test on 2026-11-01. **[S]** secondary, or a primary page I saw only through a search-result summary. Lines under "Inferences" are my reasoning, not sourced fact.

Delay codes. The EMRA lists use G = delivery day, A = month, Y = year, H = week, S = hour. In these notes: D = G, M = A, Y = Y, W = H, H = S. So D-1 is G-1, M+1 is A+1, and H+5 is S+5. The decisions do not define the codes, so this reading is mine. Row 16 of Decision 14968 supports it: "G: İçinde bulunulan güne ait saatler için / G-1: Saat 18'den sonra takip eden güne ait saatler için".

Sources for eptr2 code are permalinks to upstream commit `17acad6`, which is v1.4.0 plus 2 commits, matching GitHub HEAD on 2026-11-01. The local checkout at `/Users/egecanaktan/github_repositories/eptr2` should not be cited: its working tree is v1.0.5 (`6127d19`, April 2025) on branch `dev-250403`. Only its `upstream/*` refs are current, so I exported `upstream/main` read-only.

Reproducing the numbers: run eptr2 pinned, `uv run --no-project --isolated --python 3.12 --with 'eptr2==1.4.0' --with pandas python`. The unpinned form silently resolved to eptr2 0.6.0 from the Anaconda `site-packages` on this machine, which has none of the 2026 logic **[L]**. The PyPI 1.4.0 package and the `17acad6` source gave the same parameter tables.

Formulas in Turkish regulation are images. Mevzuat's generated PDF drops them, and its HTML view and `7.5.<no>.pdf` reuse image file names, so some older articles (101, 111, 113) show a newer formula in the wrong place. I read those articles from the Official Gazette issue that introduced them. Every equation below was read from a page image, not from OCR.

## What are the service categories in eptr2, and how many services does each hold?

### Takeaway
The code holds exactly 234 call keys: 220 distinct API paths plus 14 derived variants, in 30 help categories, of which 17 keys are "Uncategorized". By API root, 162 are electricity, 65 are natural gas and 7 are reporting.

### Cited Findings
- `get_path_map()` holds 234 unique keys under `"call"`, counted with `ast` from the code, not from the README **[P]** — [path.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/mapping/path.py)
- The committed schema reports `endpoint_count: 234`, `eptr2_version: 1.4.0`, and its key set is identical to the code's **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json)
- 14 keys are derived calls (same path, different required parameters), all in `ng-vgp-*` and `ra-meter-volumes-*`, so distinct API paths = 220. HTTP split: 206 POST, 28 GET **[P]** — [path.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/mapping/path.py)
- The help dictionary covers 217 keys; 17 keys have no help entry and fall to "Uncategorized" **[P]** — [help.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/mapping/help.py), [discovery.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/agentic/discovery.py)

Category counts, exactly as the code labels them **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json):

| Category (code label) | Keys | Plain meaning |
|---|---:|---|
| NG | 59 | Natural gas (SGP, VGP, transmission, participants) |
| GÖP | 17 | Day-ahead market |
| Uncategorized | 17 | Keys with no help entry, for example `rt-gen-bulk`, `dpp-bulk`, `uevcb-list-bulk`, `province-list` |
| Listeleme | 14 | ID and reference lists |
| İletim | 14 | Transmission, interconnectors, EIC codes |
| VEP | 12 | Power futures market |
| YEKDEM | 12 | Renewable support scheme |
| Barajlar | 10 | Dams |
| YEK-G | 10 | Renewable guarantees of origin |
| GİP | 9 | Intraday market (also holds `smp-dir`, which belongs under DGP) |
| GDDK | 8 | Retroactive adjustment |
| Elektrik Piyasası Raporları | 7 | Reporting service |
| Servis | 6 | Consumption helper lists |
| Gerçekleşen Tüketim | 5 | Realized consumption |
| Üretim Planlama | 5 | KGÜP, KUDÜP, EAK, UEVM |
| Dengesizlik | 4 | Imbalance |
| Yan Hizmetler | 4 | Ancillary services |
| DGP | 3 | Balancing power market |
| Serbest Tüketici | 3 | Eligible consumers |
| İA | 3 | Bilateral contracts |
| Genel | 2 | Platform dates |
| Kesinti Bilgisi | 2 | Distribution outages |
| Elektrik Üretim, Gerçekleşen Üretim, PMS, Profil Katsaıları, Talep Tahmini, Tedarik Fiyat Endeksi, Tüketim Tahmin, Üretim | 1 each (8) | Single-key categories (`lic-pp-list`, `rt-gen`, `mms`, `multiple-factor`, `long-term-demand-forecast`, `monthly-index`, `load-plan`, `wind-forecast`) |

A cleaner view by API path, which sums to 234 **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json):

| API root and path | Keys |
|---|---:|
| `natural-gas-service`: `markets/sgp` 27, `markets/vgp` 21, `transmission` 15, `markets/general-data` 2 | 65 |
| `electricity-service/consumption` | 24 |
| `electricity-service/markets/dam` | 17 |
| `electricity-service/generation` | 16 |
| `electricity-service/transmission` | 14 |
| `electricity-service/renewables` | 14 |
| `electricity-service/markets/pfm` (VEP) | 12 |
| `electricity-service/dams` | 10 |
| `electricity-service/markets/yek-g` | 10 |
| `electricity-service/markets/idm` | 8 |
| `electricity-service/markets/retroactive-adjustment` | 8 |
| `reporting-service/data` | 7 |
| `electricity-service/markets/data` (MMS and lists) | 5 |
| `electricity-service/markets/ancillary-services` | 4 |
| `electricity-service/markets/bpm` | 4 |
| `electricity-service/markets/imbalance` | 4 |
| `electricity-service/markets/bilateral-contracts` | 3 |
| `electricity-service/markets/general-data` | 3 |
| `electricity-service/main` | 3 |
| `electricity-service/menu` | 3 |

- EPİAŞ's official docs list more than eptr2 wraps. Electricity: 300 operations (164 `/data`, 123 `/export`, 13 other). Gas: 101 (54 data, 47 export). Reporting: 52 (35 data, 17 export). I parsed these from the published docs on 2026-11-01; the electricity doc states version v1.16.4 **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html), [gas docs](https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html), [reporting docs](https://seffaflik.epias.com.tr/reporting-service/technical/en/index.html)
- Of 266 documented non-export paths, 47 are not in eptr2: 18 electricity, 1 gas (`/v1/announcements/data`, BOTAŞ announcements), 28 reporting. The other 219, plus one path eptr2 calls that the docs omit (`menu/get-menu-tree`), give the 220 **[P]** — same sources
- Notable unwrapped electricity paths: `markets/data/maximum-settlement-price` (AUF), `consumption/data/meter-count`, `consumption/data/multiple-factor-bulk`, 8 `dashboard/*` paths, 2 `supply-demand-chart*` paths, and 5 YEKDEM portfolio paths (`renewables/data/generation-forecast`, `imbalance-cost`, `imbalance-quantity`, `portfolio-income`, `spot-order`) **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)
- Notable unwrapped reporting paths: daily report, daily price summaries, periodic price and volume, and MCP, SMP and AOF averages **[P]** — [reporting docs](https://seffaflik.epias.com.tr/reporting-service/technical/en/index.html)
- eptr2 wraps none of the 187 `/export` paths, which return XLSX, CSV or PDF **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)

Doc drift inside eptr2, which is why this count has to come from code:
- `docs/user-guide/api-calls.md` names keys that do not exist, including `dso-list`, `idm-wap`, `pfc-price`, `primary-freq-cap`, `metering-point-list`, `bilateral-contracts-org`, `dam-clearing-qty` **[P]** — [api-calls.md](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/docs/user-guide/api-calls.md)
- `docs/reference/abbreviations.md` lists `rt-generation`, `imbalance-price` and `dpp`, and AGENTS.md lists `dpp`. The real keys are `rt-gen`, `mcp-smp-imb` and `kgup` **[P]** — [abbreviations.md](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/docs/reference/abbreviations.md), [AGENTS.md](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/AGENTS.md)
- The unversioned docs page still said "213+ API endpoints" when fetched on 2026-11-01, while the repo says 234 **[L]** — [docs page](https://tideseed.github.io/eptr2/user-guide/api-calls/)
- `ng-daily-trade-volume` carries the English title "Daily Reference Price (DRP)", and `ng-drp` has no English title **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json)

### Inferences
- The 30-category label set is a website menu inheritance, not a clean taxonomy. For mapping onto US systems, use the path grouping above.
- eptr2 covers about 82% of documented non-export paths (219 of 266). The gaps are mostly convenience averages and dashboards, so it is close to complete for raw data. The AUF and meter-count paths are the exceptions, since both are on the EMRA list.

### Gaps
- I could not run `eptr2 call` or any authenticated request, so the counts prove that a key exists in code and in the docs, not that each returns data today.

## For the 50 or so data types a trader or analyst uses most, what are the key, term, granularity, delay and use?

### Takeaway
Two legal lists set the delay. Decision 10711 (2022) governs until 2026-12-31 and Decision 14968 governs from 2027-01-01. Of the 151 rows in the new list, 89 publish by the delivery day and 27 at M+1, which gives three tiers: pre-delivery plans and prices, same-day operations, and month-after settlement.

### Cited Findings

Sources for the table below:
- Keys, filters and titles **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json)
- `r#` means a row in the 2027 list, with its granularity and delay **[P]** — [Decision 14968, Official Gazette 33406, 2026-10-20](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- `old r#` means a row in the list in force today **[P]** — [Decision 10711 list](https://www.epias.com.tr/wp-content/uploads/2023/05/seffaflik-platformunda-yayimlanacak-veri-listesi.pdf)
- The "Use" column is my judgment as an analyst, not a sourced fact.

**Day-ahead market (Gün Öncesi Piyasası, GÖP)**

| eptr2 key | Turkish term (abbr.) | English term | Granularity | Publication delay | Use |
|---|---|---|---|---|---|
| `mcp` (`ptf`) | Piyasa Takas Fiyatı (PTF) | Market Clearing Price (MCP) | Hourly, one national price; TL plus EUR and USD | D-1 (r1, old r52) | Reference price for PPAs, hedges and forecasts |
| `interim-mcp` | Kesinleşmemiş PTF (K.PTF) | Interim MCP | Hourly | D-1 (r2) | First look, before objections close |
| `dam-clearing` | GÖP Eşleşme Miktarı | DAM matched quantity | Hourly; optional `org_id` | D-1 total (r11); org view D+1 today (old r61) | Liquidity; a company's DAM position |
| `dam-volume` | GÖP İşlem Hacmi | DAM trade value | Hourly | D-1 (r3) | Market size in TL |
| `supply-demand` | GÖP Arz-Talep | DAM supply-demand curve | Price steps for one hour (`date_time`) | D-1 (r6) | Price sensitivity, merit-order shape |
| `dam-bid`, `dam-offer` | GÖP Teklif Edilen Alış, Satış Miktarları | Submitted bid and offer volume | Hourly | D-1 (r7, r8) | Depth around the clearing price |
| `pi-bid`, `pi-offer` | GÖP Fiyattan Bağımsız Alış, Satış Teklifi | Price-independent orders | Hourly | D-1 (r4, r5) | Must-run and must-buy volume |
| `dam-block-bid`, `dam-block-offer` | GÖP Blok Alış, Satış Teklif Miktarı | Block orders | Hourly | D-1 (r9, r10) | Thermal and portfolio behaviour |
| `dam-flexible-bid`, `dam-flexible-offer`, `dam-flexible-matching` | GÖP Esnek Teklif Miktarı | Flexible orders | Daily; matching hourly | D-1 (r12 to r14) | Flexible volume use |
| `dam-diff` | GÖP Fark Tutarı | DAM side payment | Daily | D-1 (r15) | Uplift cost |

**Intraday market (Gün İçi Piyasası, GİP)**

| eptr2 key | Turkish term (abbr.) | English term | Granularity | Publication delay | Use |
|---|---|---|---|---|---|
| `wap` | GİP Ağırlıklı Ortalama Fiyat (AOF) | IDM weighted average price | Hourly by contract | D, or D-1 after 18:00 for next-day hours (r16); H today (old r54) | Intraday reference, hedge exit |
| `idm-qty` | GİP Eşleşme Miktarı | IDM matched quantity | By contract; optional `org_id` | D total (r17); org view D+1 today (old r77) | Liquidity; company position |
| `idm-volume` | GİP İşlem Hacmi | IDM trade value | By contract | D (r22) | Turnover |
| `idm-log` | GİP İşlem Akışı | IDM trade log | Each trade | D (r23) | Microstructure, volatility, TAD |
| `idm-mm-matching`, `idm-mm-bid`, `idm-mm-offer` | GİP Min-Maks Fiyatları | IDM min and max prices | By contract | D (r18 to r20) | Spread and range |
| `idm-ob-qty` | GİP Alış Satış Teklif Miktarı | IDM order quantity | By contract | D (r21) | Order pressure |
| `idm-summary`, `idm-contract-list`, `idm-order-history` | GİP Kontrat Özeti, Kontrat Listesi, Teklif Listesi | IDM reports (reporting service) | By contract | No separate row in 14968 | Contract-level study |

**Balancing, imbalance and congestion (Dengeleme Güç Piyasası, DGP)**

| eptr2 key | Turkish term (abbr.) | English term | Granularity | Publication delay | Use |
|---|---|---|---|---|---|
| `smp` (`smf`) | Sistem Marjinal Fiyatı (SMF) | System Marginal Price (SMP) | Hourly today | H+5 today (old r53); D from 2027 (r31); within 4 hours by rule; see notes below | Imbalance exposure, real-time signal |
| `smp-dir` | Sistem Yönü | System direction | Hourly | H+5 today (old r91); D (r32) | Needed when MCP equals SMP |
| `mcp-smp-imb` | PTF, SMF ve SDF Listeleme | MCP, SMP and imbalance prices | Hourly | No separate row | Imbalance pricing in one call |
| `bpm-up`, `bpm-down` | Yük Alma (YAL), Yük Atma (YAT) Talimat Miktarı | Up and down regulation | "DGP settlement period" from 2027 (r33, r34); codes 0 and 1 | D+1 today (old r3); D from 2027 | System stress, congestion volume |
| `bpm-orders`, `bpm-orders-w-avg` | DGP Talimatları | BPM instructions (reporting service) | One date | D+1 today (old r3) | Instruction detail |
| `imb-qty`, `imb-vol` | Dengesizlik Miktarı, Tutarı | Imbalance quantity and cost | Hourly, market total | M+1 (r52, r53) | Settled imbalance |
| `imb-qty-g` | Dengeden Sorumlu Grup (DSG) Dengesizlik Miktarı | Balancing group imbalance | Monthly, by group | M+1 (r54) | Group performance |
| no key; `calculate_kupst_cost` and related | Kesinleşmiş Üretim Planından Sapma Tutarı (KÜPST) | Plan deviation charge | Unit, settlement period | Not published; computed from KUDÜP, UEVM and regulation parameters | Cost of forecast error |
| `congestion-cost` | Kısıt Maliyeti | Congestion cost | Daily; city level in r93 | D+1 (r93); today D+1 (old r34) | Where and how much congestion |
| `iskk` | İletim Sistemi Kayıp Katsayısı (İSKK) | Transmission loss factor | Hourly | M+1 (r92) | Settlement quantities |
| `zero-balance` | Sıfır Bakiye Düzeltme Tutarı | Zero balance adjustment | Monthly | M+1 (r91) | System cost socialization |

**Generation: plans and actuals**

| eptr2 key | Turkish term (abbr.) | English term | Granularity | Publication delay | Use |
|---|---|---|---|---|---|
| `kgup` | Kesinleşmiş Günlük Üretim Programı/Planı (KGÜP) | Final daily production plan | Hourly; `org_id`, `uevcb_id`, `region` | D-1 (r62, old r13) | Plant-level supply stack before delivery |
| `kgup-v1` | KGÜP İlk Versiyon | First version of the plan | Same | D-1 (r61) | How plans moved |
| `dpp-bulk` | KGÜP, toplu | Bulk plans | One date, many unit IDs | As `kgup` | Fleet pulls |
| `kudup` | Kesinleştirilmiş Uzlaştırma Dönemi Üretim Planı (KUDÜP) | Post-IDM settlement-period plan | Hourly, by UEVÇB | D-1 today (old r14); D from 2027 (r65) | Base of BUDÜP, the plan KÜPST is measured against |
| `eak` | Emre Amade Kapasite (EAK) | Available capacity | Hourly; `org_id`, `uevcb_id` | D-1 (r64, old r11, r12) | Availability, derates |
| `rt-gen` | Gerçek Zamanlı Üretim | Real-time generation, by source and by plant | Hourly; `pp_id` for plant | By source about 2 hours [L]; by plant D+1 (old r15; EPİAŞ doc); r66 says D | Fuel mix, plant output |
| `rt-gen-bulk` | Gerçek Zamanlı Üretim, toplu | Bulk real-time generation | One date, many plant IDs | As plant `rt-gen` | Fleet pulls |
| `uevm` | Uzlaştırmaya Esas Veriş Miktarı (UEVM) | Settlement generation | Hourly; `pp_id` | M+1 (r67, old r104) | Settled truth for backtests |
| `lic-pp-list` | Lisanslı Santral Yatırımları | Licensed plant investments | Monthly list | Y+1 (r68); M+1 today (old r22) | Capacity additions |

**Consumption and bilateral contracts**

| eptr2 key | Turkish term (abbr.) | English term | Granularity | Publication delay | Use |
|---|---|---|---|---|---|
| `rt-cons` | Gerçek Zamanlı Tüketim | Real-time consumption | Hourly, national | H+2 today (old r49); D (r72) | Load tracking |
| `load-plan` | Yük Tahmin Planı | Load forecast | Hourly | D-1 (r71, old r50) | System operator's forecast |
| `uecm` | Uzlaştırmaya Esas Çekiş Miktarı (UEÇM) | Settlement consumption | Hourly | M+1 (r73, old r105) | Settled demand |
| `st-uecm` | Serbest Tüketici UEÇM | Eligible customer consumption | Hourly | M+1 (r74, old r106) | Retail market size |
| `su-uecm` | Tedarik Yükümlülüğü Kapsamındaki UEÇM | Supply-liability consumption | Monthly | M+1 (r75) | Regulated share |
| `long-term-demand-forecast` | Talep Tahmini | Long-term demand forecast | Annual, by distribution region | Y-1 today (old r48); no 14968 row | Planning |
| `bi-long`, `bi-short` | İkili Anlaşma (İA) Alış, Satış Miktarı | Bilateral purchases and sales, volume only | Hourly; optional `org_id` | D-1 total (r49, r50); by participant D+1 today (old r56) | Hedge level, company position |
| `bi-euas` | EÜAŞ - GTŞ İkili Anlaşmalar | EÜAŞ-to-retailer bilateral | Monthly totals per EPİAŞ doc | Y-1 today (old r55); r51 is hourly at D | Regulated volume |

**Renewables: YEKDEM, unlicensed generation, wind**

| eptr2 key | Turkish term (abbr.) | English term | Granularity | Publication delay | Use |
|---|---|---|---|---|---|
| `ren-rt-gen` | YEKDEM Gerçek Zamanlı Üretim | Support-scheme real-time generation | Hourly; `pp_id` | D+1 today (old r16); D (r81) | Support-scheme fleet output |
| `ren-uevm` | YEKDEM UEVM | Support-scheme settlement generation | Hourly, by source | M+1 (r82) | Settled volumes |
| `ren-ul-gen`, `ren-ul-cost` | YEKDEM Lisanssız Üretim Miktarı, Bedeli | Unlicensed generation, volume and cost | Hourly by source; cost monthly | M+1 (r83, r84) | Behind-the-grid volume, cost pass-through |
| `ren-unit-cost` | YEKDEM Birim Maliyeti | Unit cost | Monthly, versioned | M+1 (r85) | Retail cost stack |
| `ren-lic-cost`, `ren-income`, `ren-total-cost` | YEK Bedeli (YEKBED), YEK Geliri (YG), YEK Toplam Bedeli (YEKTOB) | Scheme cost and income | Hourly; YEKTOB monthly | M+1 (r87 to r89) | Scheme economics |
| `ren-capacity`, `ren-participant-list` | YEKDEM Kurulu Güç, Katılımcı Listesi | Scheme capacity, participant list | Monthly; yearly | M (r86); Y, source EMRA (r90) | Fleet composition |
| `wind-forecast` | RES Üretim ve Tahmin (RİTM) | Wind generation and forecast with Q5 to Q95 | 15 minutes, national | Forecast D-1, actual D (r80); EPİAŞ says updated every 10 minutes | Wind forecast benchmark |

**Ancillary, capacity, outages, transmission, participants**

| eptr2 key | Turkish term (abbr.) | English term | Granularity | Publication delay | Use |
|---|---|---|---|---|---|
| `anc-pfk`, `anc-pf-qty` | Primer Frekans Kontrolü (PFK) Fiyat, Rezerv Miktarı | Primary frequency capacity price and amount | Hourly | D-1 today (old r4, r5); D-2 from 2027 (r45, r46) | Reserve revenue |
| `anc-sfk`, `anc-sf-qty` | Sekonder Frekans Kontrolü (SFK) Fiyat, Rezerv Miktarı | Secondary frequency capacity price and amount | Hourly | D-1 today (old r6, r7); D-2 from 2027 (r47, r48) | Reserve revenue |
| no key | Kapasite Mekanizması | Capacity mechanism | Monthly, by plant | Not on EPTR; TEİAŞ website | Generator revenue |
| `mms` | Piyasa Mesaj Sistemi (PMS) | Market Message System, plant outages | Event, by plant and UEVÇB | "Anlık" today (old r24); moves to Dâhilî Bilgi Platformu, 1 hour rule | Outage trading signal |
| `planned-outages`, `unplanned-outages` | Planlı, Plansız Kesinti Bilgisi | Distribution outages | Period; province, distributor | D-1 and D+1 today (old r1, r2); no 14968 row | Local load events |
| `line-capacities` | Hat Kapasiteleri | Interconnector capacity | Hourly, by direction | D-1 (r98) | Import and export limits |
| `capacity-demand` | Kapasite Talepleri | Interconnector auction demand and allocation | Hourly | D-1 (r99) | Border value |
| `nominal-capacity` | Nomine Kapasite | Nominated capacity | Hourly | M+1 (r100) | Actual cross-border schedule |
| `tcat-pre-month-forecast`, `tcat-pre-year-forecast` | Enterkonneksiyon Kapasitesine İlişkin Tahminler | NTC forecasts | Daily | M-1, Y (r97, r96) | Forward border view |
| `market-participants`, `gen-org`, `gen-uevcb`, `pp-list` | Piyasa Katılımcıları, Organizasyon, UEVÇB, Santral Listesi | Participants, organizations, units, plants | Reference lists | M (r60) | ID joins |
| `eic-x-org-list`, `eic-w-org-list` | ENTSO-E (X), (W) Kodları | EIC codes | Reference | D (r94, r95) | Joins to European data |

**Derivatives, gas, certificates, hydro**

| eptr2 key | Turkish term (abbr.) | English term | Granularity | Publication delay | Use |
|---|---|---|---|---|---|
| `vep-ggf` | VEP Günlük Gösterge Fiyatı (GGF) | Power futures daily index price | By contract | D (r24); 16:45 on business days per EPİAŞ | Forward curve |
| `vep-contract-price-summary`, `vep-matching-quantity`, `vep-trade-volume`, `vep-transaction-history`, `vep-open-positions`, `vep-price-summaries` | VEP Kontrat Fiyatları, Eşleşme, Hacim, İşlem Akışı, Açık Pozisyon, Teklif Fiyatları | Power futures market data | By contract | D (r25 to r30) | Forward liquidity |
| no key | VİOP elektrik vadeli işlem sözleşmeleri | Exchange electricity futures (Borsa İstanbul) | Monthly, quarterly, yearly | Not on EPTR | Exchange hedge |
| `ng-drp` | Günlük Referans Fiyatı (GRF) | Gas daily reference price | Daily | D+1 (r104) | Gas price benchmark |
| `ng-spot-prices` | SGP Fiyatlar | Spot gas prices | Daily | D (r105) | Gas spot |
| `ng-balancing-price` | Dengeleme Gazı Fiyatları (DGF) | Balancing gas price | Daily | D+2 (r106) | Gas imbalance |
| `ng-wrp` | Haftalık Referans Fiyatı (HRF) | Weekly reference price | Weekly | W (r107) | Weekly gas contract |
| `ng-system-direction`, `ng-imbalance-system` | Sistem Yönü, Dengesizlik Sistem | Gas system balance | Daily | First D+1, final M+1 (r123); D+1 (r124) | Gas system tightness |
| `ng-vgp-ggf`, `ng-vgp-matched-quantity`, `ng-vgp-open-positions` | VGP Günlük Gösterge Fiyatı, Eşleşme, Açık Pozisyon | Gas futures market data | By contract | D (r130 to r135) | Gas forward curve |
| `ng-tr-actual-entry-amount`, `ng-tr-actual-exit-amount`, `ng-tr-stock-amount` | Fiili Gerçekleşme Giriş, Çıkış, Stok Miktarı | Gas flows and linepack | Daily | D+1 (r147 to r149) | Gas balance, gas-to-power |
| `yek-g-wap`, `yek-g-match-quantity`, `yek-g-trade-volume`, `yek-g-issued` | YEK-G Ağırlıklı Ortalama Fiyat, Eşleşme, Hacim, İhraç | Renewable certificates | Daily, by source | D (r35 to r44) | Certificate price and supply |
| `dams-active-fullness`, `dams-water-energy-provision` | Aktif Doluluk, Suyun Enerji Karşılığı | Dam fullness, water energy | Daily, by dam and basin | D (r102, r103); finalized at 17:00, no retrospective data, per EPİAŞ | Hydro stack |

Notes on the table:
- SMF timing has three sources. The in-force list says H+5 (old r53), the 2027 list says D (r31), and the amended DUY Art. 68(1)(e) says the system operator determines and announces it within four hours after the period **[P]** — [DUY amendment, RG 33405, 2026-10-19](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf)
- That PDF's text layer is garbled, so I read all 8 pages as page images. Quotes from it are checked against the Gazette layout.
- Live on 2026-11-01 at server time 20:19:56, the latest SMF hour was the 15:00 delivery hour **[L]**, and it was still the 15:00 hour at 20:55 **[L]**. That hour ends at 16:00, so 16:00 plus 4 hours fits the new rule — [balancing dashboard](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/balancing-power-market)
- Plant-level `rt-gen` is D+1 in practice: "latest data shown is a day before current date. Requests for the current date's power plant specific generation data will return a bad request(HTTP 400)" **[P]** — [electricity docs, section 5.80](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html). The 2027 list row 66 says "Kaynak ve santral bazında" at D. Whether plant-level moves to same-day is open.
- "Real-Time Consumption data is published 2 hours behind" **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html). Live at about 20:13, generation and consumption both ended at the 18:00 row **[L]** — [generation](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/realtime-generation), [consumption](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/realtime-consumption)
- Day-ahead timing: orders by 12:30, checks 12:30 to 13:00, objections 13:30 to 13:50, final prices at 14:00 **[P]** — [EPİAŞ DAM processes](https://www.epias.com.tr/en/day-ahead-market/processes/). A live flag agrees: `showSupplyAndDemandCurve` returned 14:00 of the day **[L]** — [date-init](https://seffaflik.epias.com.tr/electricity-service/v1/main/date-init). The regulation text still reads differently: DUY Art. 50 says bids by 11:30, results at 13:00, objections to 13:30, final by 14:00 **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5). I treat EPİAŞ's page as current practice, since 14:00 is the only time both agree on.
- Intraday timing: opens 18:00 on D-1, closes 1 hour before delivery **[P]** — [EPİAŞ IDM principles](https://www.epias.com.tr/en/intra-day-market/general-principles/). DUY Art. 66/A(1)(f) still says two hours, but lets the operator change it on one month's notice **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)
- Plan timing: KGÜP, EAK and DGP offers are due by 15:30 daily, and KGÜP may be updated until 30 minutes after IDM gate closure **[P]** — [DUY amendment, RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf)
- Settlement timing: on 2026-11-01 `conciliationPeriod` was 2026-09-01, so the latest settled month was September **[L]** — [date-init](https://seffaflik.epias.com.tr/electricity-service/v1/main/date-init)

The 2027 list by category and source, my tally of all 151 rows **[P]** — [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf):
- Category: Elektrik Piyasaları 60, Elektrik Üretim 10, Elektrik Tüketim 9, YEKDEM 11, Elektrik İletim 10, Elektrik Depolama 1, Barajlar 2, Doğal Gaz Piyasaları 34, Doğal Gaz İletim 14.
- Data source: EPİAŞ 107, TEİAŞ 25, BOTAŞ 14, DSİ 2, EPİAŞ/Dağıtım 1, EİGM 1, EPDK 1.
- Timing: D-2 4, D-1 30, D 55, D+1 14, D+2 1, W 3, M-1 2, M 5, M+1 27, Y-1 1, Y 2, Y+1 1, mixed 6.

Rows in the 2027 list with no eptr2 key today:
- r58 Azami Uzlaştırma Fiyatı (AUF): documented path, not wrapped. EPİAŞ notes the mechanism was abolished in October 2023 **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)
- r77 Sayaç Adedi: documented path, not wrapped **[P]** — same source
- r63 Kesinleşmiş Günlük Tüketim Programı, r69 Kurulu Güç, r101 Depolama capacity report, r151 Yurt İçi Tüketim: I found no matching documented path **[P]** — [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf), [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html), [gas docs](https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html)

Terms in the brief that need correcting:
- "GOP" is not a gas market. Gas spot is SGP (Spot Gaz Piyasası), called STP in the older list and CTP on EPİAŞ's English site. GFM is VGP. In eptr2 they are the `ng-*` keys **[P]** — [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf), [Decision 10711 list](https://www.epias.com.tr/wp-content/uploads/2023/05/seffaflik-platformunda-yayimlanacak-veri-listesi.pdf)
- KÜPST has no endpoint. It is computed **[P]** — [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py)
- The capacity mechanism and VİOP are not on EPTR. Zero hits in all three official docs, no key in eptr2, and no row in Decision 14968 **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html), [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- Capacity payments appear as monthly TEİAŞ payment lists plus parameter files, for example the June 2026 list dated 2026-07-30 **[S]** — [TEİAŞ notice](https://www.teias.gov.tr/duyurular/kapasite-mekanizmasi-2026-yili-haziran-ayi-odeme-listesi-hakkinda). Payments are calculated within 30 days after the billing period and paid within 45 **[S]** — [Capacity Mechanism Regulation](https://www.mevzuat.gov.tr/File/GeneratePdf?mevzuatNo=39153&mevzuatTur=KurumVeKurulusYonetmeligi&mevzuatTertip=5)
- VİOP is excluded by law from the transparency regulation (Art. 2(2)) **[P]** — [Regulation, RG 33168](https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm). VİOP lists monthly, quarterly and yearly base-load electricity futures; the monthly size is hours in the month × 0.1 MWh. That document is dated May 2018 **[P]** — [Borsa İstanbul contract specifications](https://www.borsaistanbul.com/files/VIOP_Enerji_Emtia_Sozlesmeleri.pdf)

### Inferences
- **The list is a legal catalogue, not a best-effort feed.** For US mapping, "EMRA says D-1" and "the system delivers at 14:00" are different claims. The table gives the first; the live checks give the second.
- **Publication timing moves in both directions in 2027.** Tighter: DGP instructions and plant-level generation go from D+1 to D, and ancillary rows go from D-1 to D-2, likely tracking auction timing. Later: KUDÜP goes from D-1 to D, and licensed plant investments go from M+1 to Y+1. Each is a row-to-row comparison of mine, and the rows are not always the same dataset.
- **The balancing data is about to change shape.** Rows 33 and 34 use "DGP Uzlaştırma Dönemi Bazında" while SMF and system direction stay "Saatlik". Any pipeline assuming 24 rows a day for `bpm-up` and `bpm-down` should be retested after the change.

### Gaps
- Which real delay each authenticated endpoint delivers. I measured only the anonymous dashboards.
- Whether r51 (Kamu-Özel İkili Anlaşma Miktarı) is the same dataset as `bi-euas`. The EPİAŞ doc says monthly totals for regulated tariffs, while r51 says hourly, all EÜAŞ bilaterals.
- Hourly import and export (old r42, H+2) has no obvious row in the 2027 list, though the `dashboard/realtime-generation` feed carries `importExport`. Row 66 may cover it, but I could not confirm that.
- The 2027 rows are read from images; I read all 21 pages, but any digit should be rechecked against the PDF before it is quoted.

## How does the platform work: who runs it, what is the legal basis, how do registration and TGT work, what are the rate limits, how deep is the history, and how are values revised?

### Takeaway
EPİAŞ runs the platform under an EMRA regulation in force since 2026-06-01, with TEİAŞ, BOTAŞ, DSİ and others as data sources. Access is one registered account and a 2-hour ticket, and limits exist in response headers but in no document: I observed 60 per 60 s and 3,600 per 3,600 s, keyed to the caller's IP on anonymous traffic. Revisions follow fixed gates: prices freeze the same day, SMF freezes after a 4-hour reconciliation, and settlement stays open for up to 12 months, with corrections booked in a later invoice rather than by rewriting history.

### Cited Findings

**Who runs what**
- EPİAŞ was established in 2015 and released the Transparency Platform in 2016 **[P]** — [EPİAŞ history](https://www.epias.com.tr/en/corporate/history/), [EPİAŞ brochure 2024](https://www.epias.com.tr/wp-content/uploads/2024/05/EPIAS_SEFFAFLIK_BROSUR_2024.pdf)
- Market operation passed to EPİAŞ on 2015-09-01 **[S]** — [EPİAŞ notice](https://www.epias.com.tr/wp-content/uploads/2015/11/pmum-epias-gecis-hakkinda-duyuru.pdf)
- Founding shares were TEİAŞ 30%, Borsa İstanbul 30%, market participants 40% **[S]** — [Milliyet](https://uzmanpara.milliyet.com.tr/haber-detay/gundem/enerji-borsasina-114-sirket-ortak/4945). I could not confirm current shares: EPİAŞ's shareholders page carries no text figures.
- The Regulation defines market operator as EPİAŞ or TEİAŞ depending on the market, and system operator as TEİAŞ and BOTAŞ **[P]** — [Regulation, RG 33168, Art. 4](https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm)
- EPİAŞ collects data from owners and republishes it, and states it is not responsible for the accuracy of data obtained from those institutions **[P]** — [About Transparency Platform](https://www.epias.com.tr/en/about-transparency-platform/)
- The data is described as open to the public through website, web service and mobile services **[P]** — [Platform Hakkında](https://www.epias.com.tr/about-transparency-platform)

**Legal basis, in order**
- 2016: EMRA Board Decision 6282-4 (2016-05-13), "Organize Toptan Elektrik Piyasalarında Şeffaflığın Teminine İlişkin Usul ve Esaslar", Official Gazette 29725 (2016-05-28). Last updated by Decision 10711 (2022-01-06) **[P]** — [About Transparency Platform](https://www.epias.com.tr/en/about-transparency-platform/)
- 2026-02-14: "Enerji Piyasalarında ve Çevresel Piyasalarda Şeffaflığa ve Piyasa Bozucu Davranışlara İlişkin Yönetmelik", Official Gazette 33168, based on Law 6446 Art. 16(9) and Climate Law 7552 Art. 10(1)(ç), in force 2026-06-01 (Art. 16) **[P]** — [Regulation](https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm)
- Art. 6(1): EPİAŞ must run the Transparency Platform for price, volume and similar general market data that is not inside information **[P]** — same source
- Art. 6(2): the data, and its publication time and format, are set by Board decision **[P]** — same source
- Art. 6(4): trade secrets and individual data revealing a participant's identity may not be published, except data that inevitably reveals identity but matters to the market as a whole **[P]** — same source
- Art. 6(5): data that could lead to concerted action under the Competition Law may not be published **[P]** — same source
- Art. 6(7): EPİAŞ may charge for additional services on Transparency Platform data **[P]** — same source
- Art. 5: EPİAŞ must also run a separate Dâhilî Bilgi Platformu (Inside Information Platform), and Art. 7 obliges participants to disclose without delay **[P]** — same source
- Art. 2(2): the regulation does not cover VİOP or bilateral contracts with final consumers **[P]** — same source
- 2026-10-15: Board Decision 14968, Official Gazette 33406 (2026-10-20): sets the list of data for electricity, gas and YEK-G, repeals Decision 10711, in force 2027-01-01 **[P]** — [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- 2026-10-15: Board Decision 14967, same Gazette: a 19-item minimum list for the Inside Information Platform **[P]** — [Decision 14967](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-11.pdf)
- Decision 14967 thresholds: 30 MW per facility, 50 MW per portfolio. Capacity changes, including faults and maintenance, are due within 1 hour of the event; annual outage plans and other items as soon as possible. Disclosers are the licensees themselves **[P]** — same source

**Registration and TGT**
- Registration is at [kayit.epias.com.tr](https://kayit.epias.com.tr/epias-transparency-platform-registration-form); the username is the registration e-mail, which is verified **[P]** — [eptr2 authentication docs](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/docs/getting-started/authentication.md). I did not register. The form is a JavaScript page, so I could not read its terms.
- TGT flow: POST `https://giris.epias.com.tr/cas/v1/tickets` as form-encoded `username` and `password`; success is HTTP 201 with `TGT-...`; test environment is `giris-prp.epias.com.tr` **[P]** — [electricity docs, section 2](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)
- "Time-to-live(TTL) for TGT is 2 hours, you can use the same TGT for different service endpoints for this TTL period" **[P]** — same source
- Calls send the ticket in a `TGT` header **[P]** — [main.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/main.py)
- There are two login systems. CAS (`cas.epias.com.tr`) serves the market applications and GİRİŞ (`giris.epias.com.tr`) serves the Transparency Platform **[P]** — [cas-rest.pdf](https://www.epias.com.tr/wp-content/uploads/2025/11/cas-rest.pdf)
- Credentials became mandatory for the API after an announcement on 2024-07-30, effective 2024-08-19 **[S]** — [eptr2 0.5.3 PyPI page](https://pypi.org/project/eptr2/0.5.3)
- Format: REST, JSON or XML; dates are ISO-8601 with an offset, shown in Turkish time, "for older data consider older daylight savings rules" **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)

**What works with no login (all [L], 2026-11-01, about 20:09 to 20:20 server time, no credentials, IP omitted)**

| Request | Result |
|---|---|
| `GET https://seffaflik.epias.com.tr/electricity-service/v1/main/date-init` | 200, JSON dates including `conciliationPeriod` 2026-09-01, `yekdemLastDate` 2016-04-30, `showKgupEak` 2010-04-01T16:00 |
| `GET .../v1/markets/dam/data/interim-mcp-published-status` | 200, `{"completed":false}` |
| `GET .../v1/dashboard/day-ahead-market` | 200, 24 rows: `mcpTr`, `mcpEur`, `mcpUsd`, `volume`. First row 3,633.99 TL, 65.22 EUR, 73.01 USD |
| `GET .../v1/dashboard/intra-day-market` | 200, 24 rows: `gipAofTl`, `gipeslesmemiktar` |
| `GET .../v1/dashboard/balancing-power-market` | 200, 24 rows: `smf`, `yal`, `yat`; 16 rows had SMF at 20:19 |
| `GET .../v1/dashboard/realtime-generation` | 200, 19 rows to 18:00, by fuel including `importExport`; `latestUpdateTime` 20:05:18 |
| `GET .../v1/dashboard/realtime-consumption` | 200, 19 rows to 18:00 |
| `GET .../v1/dashboard/market-message-system` | 200, 6 rows: `orgName`, `powerPlantName`, `uevcbName`, start and end, `operatorPower`, `capacityAtCaseTime`, `reason`, `faultDetails` |
| `GET .../v1/dashboard/spot-gas-market` | 200, 7 rows, 25 to 31 October: `grfTl`, `grfUsd`, `grfEur`, `matchQuantityAmount` |
| `GET .../v1/dashboard/weighted-average-price` | 200, 2 rows dated 2026-10-21, resource types Hidroelektrik and Rüzgar, `aofTl` 2.77 and 2.5 |
| `POST .../v1/markets/dam/data/mcp` with one date | 401, `AUTH002`, "Kimlik doğrulama(authentication) bilgisi bulunamadı." |
| `GET .../v1/generation/data/region-list`; `GET .../v1/menu/get-menu-tree`; `POST .../v1/menu/get-page-update-date` | 401, `AUTH002` |
| `POST .../v1/consumption/data/uecm`; `POST .../v1/markets/dam/data/amount-of-block-buying`; `POST .../v1/consumption/data/demand-forecast`; `GET .../v1/consumption/data/distribution-region`; `GET .../v1/dams/data/basin-list` | 401, `AUTH002`, although their doc sections show no TGT parameter |
| `POST https://seffaflik.epias.com.tr/reporting-service/v1/data/ptf-smf-sdf` | 401, `AUTH002` |
| `GET https://seffaflik.epias.com.tr/natural-gas-service/v1/markets/general-data/data/participant-list` | 401, `AUTH002` |

- The docs list `TGT` as required on the 8 `dashboard/*` paths, yet they answered with no ticket **[L]**, and the docs omit it on the 5 paths above, yet those refused **[L]**. The docs' TGT labels are unreliable in both directions — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)
- On an AUTH002 or AUT003 error, the web app's bundle reads the `x-epias-security-login-url` response header and sets a UI state with `show: true` and that login URL, which appears to be a login prompt. The branch also depends on a flag I did not trace **[P]** — [main.c764fee8.js](https://seffaflik.epias.com.tr/static/js/main.c764fee8.js)

**Rate limits**
- All three official docs contain no rate-limit prose; `TOO_MANY_REQUESTS` appears only inside a generated status enum **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html), [gas docs](https://seffaflik.epias.com.tr/natural-gas-service/technical/tr/index.html), [reporting docs](https://seffaflik.epias.com.tr/reporting-service/technical/en/index.html)
- Live headers on `date-init` and `markets/dam/data/mcp`, seen twice: `X-RateLimit-Type: FIXED`, `RateLimit-Limit: 60;w=60` **[L]** — [date-init](https://seffaflik.epias.com.tr/electricity-service/v1/main/date-init)
- Live headers on `uecm`, `basin-list`, `distribution-region`, `demand-forecast`, `amount-of-block-buying` and all dashboards: `RateLimit-Limit: 3600;w=3600`, with remaining falling 3,588 to 3,561 across my calls, so those paths share a bucket **[L]** — [dashboard](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/day-ahead-market)
- `X-RateLimit-Identity` echoes the caller's IP address, and 401 responses carry the headers too **[L]** — same source
- No rate-limit headers appeared on the reporting-service or gas 401 responses **[L]** — [reporting](https://seffaflik.epias.com.tr/reporting-service/v1/data/ptf-smf-sdf), [gas](https://seffaflik.epias.com.tr/natural-gas-service/v1/markets/general-data/data/participant-list)
- eptr2 has no 429 handling: the string appears nowhere in `src/`, and default retry statuses are 408 and 504 **[P]** — [main.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/main.py)
- The eptr2 docs say only "If you encounter rate limiting, ensure `recycle_tgt=True`" **[P]** — [authentication.md](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/docs/getting-started/authentication.md)
- eptr2's own test suite caps itself at 10 calls per minute. That is a project choice, not an EPİAŞ limit **[P]** — [tests/conftest.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/tests/conftest.py)

**History**
- Stated floors: YEKDEM portfolio paths show "the latest 30 April 2016 data"; dam data has "no retrospective data"; `long-term-demand-forecast` covers 2018 to 2027 **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html), [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json)
- eptr2's dated price-limit map starts at 2022-09-02 **[P]** — [time.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/time.py)

**How values are revised, gate by gate**

| Value | Revision path | Freeze point | Source |
|---|---|---|---|
| PTF | K.PTF (`interim-mcp`), then NPTF (`mcp`) | 14:00 D-1, after objections. Objections count only if the operator erred (DUY Art. 63(3)) | [P] [DUY](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5) |
| KGÜP | First version (`kgup-v1`), updated to 30 minutes after IDM gate closure (`kgup`), then KUDÜP (`kudup`) | IDM gate plus 30 minutes. Under Art. 71(3), KGÜP counts as KUDÜP once an instruction is issued up to half an hour before real time, or the unit is put on a constraint list | [P] [DUY amendment](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf) |
| SMF and instructions | Reconciled between the parties within 4 hours of period end | "Mutabakat süresinin sona ermesi sonrasında ... herhangi bir değişiklik yapılamaz" (Art. 78(3)) | [P] same |
| Monthly settlement | Preliminary notice by the 11th, final by the 15th of the next month, or next working day (Art. 132/A) | Not frozen; see the next rows | [P] [DUY](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5) |
| Disputes | Objection within 60 days of the invoice (Art. 133(1)). Corrections reach back up to 12 billing periods (Art. 133(5), (7), as amended 2025-12-29) | 12 months | [P] [DUY amendment](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-1.htm) |
| Retroactive adjustment (GDDK) | The month is recomputed, and the result is paid through the next preliminary notice as a "geçmişe dönük düzeltme kalemi". Any residual is spread by the zero balance coefficient (Art. 134) | Shown as a separate item: `ra-sum`, `ra-meters`, `ra-meter-volumes-version` and `ra-meter-volumes-period`, with `ng-gddk` for gas. EPİAŞ describes it as covering "the previous 12 months" | [P] [DUY](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5), [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json) |
| YEKDEM unit cost | "Published in versions for the relevant months". `ren-unit-cost` takes only start and end dates, so a caller gets no version filter | Versioned on EPİAŞ's side | [P] [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html), [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json) |
| Dams | Finalized at 17:00, no retrospective data | Daily | [P] [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html) |

- eptr2 warns that "Settlement data is published after the 15th of the next month", and works around an API quirk: `imb-qty` returns nothing unless the start date is the first of the month **[P]** — [price_and_cost.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/composite/price_and_cost.py)

**Who calculates what**

| Value | Calculated by | Published by | Basis |
|---|---|---|---|
| PTF, trade quantities, side payment | EPİAŞ | EPİAŞ | DUY Art. 58 to 60, 53/A |
| SMF, system direction, instruction tags | TEİAŞ, which passes them to EPİAŞ (Art. 79) | EPİAŞ | DUY Art. 68, 101, 109 |
| KÜPST, imbalance amounts, GDDK | EPİAŞ, from TEİAŞ and distribution metering | EPİAŞ, except KÜPST | DUY Art. 110, 111, 134 |
| YEKDEM | EPİAŞ, on EMRA parameters | EPİAŞ; EMRA for forecasts | YEKDEM regulation Art. 12 to 18 |
| Capacity payments | TEİAŞ | TEİAŞ website | Capacity regulation Art. 10 |
| Ancillary capacity | TEİAŞ | EPİAŞ | Ancillary regulation |

Sources **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5), [YEKDEM regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.18907.pdf), [Capacity regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf), [Ancillary regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf)

### Inferences
- **The anonymous dashboards probably feed the home page, with the rest of the site behind login.** Evidence: 401s on data paths, and the bundle's handling of those errors. I did not render the site in a browser, because Playwright would have written into this repository, so this rests on code reading plus live responses.
- **Do not build on the open dashboards.** The docs say they need a TGT, so anonymous access may be an oversight. They return only today's window.
- **Both observed limits average 1 request per second.** The 60-second window constrains bursts and the hourly window constrains volume. Why some paths show one and some the other is unknown. It may be per-route policy, or the header may report one bucket of several.
- **"One login for everything" means one login for all data, not for all of EPİAŞ.** Trading applications use CAS and a different user flow.
- **Art. 6(7) is new commercial ground.** It allows fees for "additional services". Nothing I found says EPİAŞ plans any, but bulk or real-time feeds are the natural candidates, and a data business built on EPTR should watch it.

### Gaps
- Authenticated limits: I could not test whether they are per user, per IP or per TGT, or what happens above them (429 behaviour). I did not stress-test any endpoint.
- Limits on the TGT login endpoint itself. I did not call it.
- Maximum date range per request. The docs state none.
- Earliest date per endpoint. I found no official table. `showKgupEak` = 2010-04-01 suggests a KGÜP and EAK floor, but the field is undocumented.
- `apiportal.epias.com.tr` did not resolve from my network, so I could not read it.
- Terms of use, including whether redistribution is allowed. This matters directly to Tideseed, and I could not read them.
- Whether the Inside Information Platform is live, and at what URL, and when Decision 14967 starts. Its text has no effective-date clause; the 2027-01-01 date is in Decision 14968. The AA report is ambiguous on this — [AA via Foreks](https://www.foreks.com/haber/detay/6ad6fd27422c786f3f7a5f31/AA/tr/yenileme-epdk-enerji-piyasalarinda-aciklanacak-asgari-verileri-belirledi-20-10-26/)

## What does eptr2 add: the one-call pattern, composite functions, cost calculators, CLI, MCP server, agent skills?

### Takeaway
eptr2 turns a login-gated REST API with inconsistent field names into one call pattern over 234 keys, then adds what EPİAŞ does not publish: merged views, regulation-aware cost math, and agent access. v1.4.0 was released on 2026-10-30.

### Cited Findings
- Package: unofficial, by Robokami / Tideseed, Apache-2.0, Python 3.11 or later, base dependencies `pytz` and `urllib3`, optional pandas and MCP extras, 81 releases since 2023-11-24, latest 1.4.0 on 2026-10-30 **[P]** — [PyPI JSON](https://pypi.org/pypi/eptr2/json), [README](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/README.md)
- `EPTR2.call(key, **params)` resolves aliases, checks parameters, maps snake_case names to EPİAŞ labels, manages the ticket, and returns a DataFrame when pandas is installed **[P]** — [main.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/main.py)
- It absorbs API quirks, for example `powerplantId` on `uevm` and forced paging on `bpm-orders-w-avg` **[P]** — same source
- TGT handling: hard and soft expiry at 1h45, inside EPİAŞ's 2-hour TTL; soft expiry slides to now + 90 minutes after each call; cached in `.eptr2-tgt` at mode 600, scoped by a hash of profile, environment and username **[P]** — same source
- Safety defaults: connect 10 s, read 60 s, and `strict_params` to stop a misspelled filter silently widening a query **[P]** — same source
- `eptr2.calls` has 236 typed `get_*` wrappers (added in 1.3.8, 2026-05-24), including `get_ptf` and `get_smf` **[P]** — [calls/__init__.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/calls/__init__.py), [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md)
- Composites: 36 functions, including `get_hourly_price_and_cost_data`, `get_hourly_consumption_and_forecast_data`, `get_dabi_idm_data`, `get_bpm_range`, `get_kgup_bulk_range`, `get_rt_gen_bulk_range`, `get_dpp_bulk_range`, `get_ancillary_reserve_data`, `idm_log_longer`, `calculate_portfolio_costs`, `get_org_estimated_activity` **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json)
- Bulk range composites exist because EPİAŞ's bulk endpoints take many IDs but one date **[P]** — [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md), [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)
- Cost calculators: the schema advertises 23 cost utilities, while `costs.py` defines 54 public functions, 45 active and 9 deprecated, 25 of the active ones named `calculate_*`. They are led by `calculate_imbalance_prices` and `calculate_imbalance_costs`, which resolve every parameter per hour across regulation periods `pre_2026`, `26_01` and `26_02` **[P, L]** — [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py), [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md)

**How `EPTR2.call` works, in order** **[P]** — [main.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/main.py)
1. `check_renew_tgt` renews the ticket if the soft expiry has passed.
2. `alias_to_path` turns aliases such as `ptf` into the canonical key, and unknown keys raise.
3. `get_total_path`, `get_call_method`, `get_required_parameters` and `get_optional_parameters` read the mapping tables, and `process_special_calls` applies per-key rewrites.
4. Unknown parameters are compared case- and underscore-insensitively, with `difflib` suggestions. By default this only warns, so `strict_params=True` is what turns a typo into an error.
5. `preprocess_parameter` normalizes values such as dates, then `get_param_label` maps snake_case names to EPİAŞ labels.
6. Two API quirks are patched: `powerPlantId` becomes `powerplantId` on `uevm`, and `bpm-orders-w-avg` gets a forced page of 24.
7. `transparency_call` sends the request with connect and read timeouts of 10 s and 60 s. `retry_attempts` defaults to 1, so a plain call does not retry. Composites pass 4 attempts with a 3-second backoff, and only timeouts, 408 and 504 trigger a retry, so a 429 raises at once.
8. The soft expiry slides to now plus 90 minutes, capped at the hard expiry, and the ticket is cached.
9. The JSON is decoded and, when pandas is available, `get_postprocess_function(key)` flattens it into a DataFrame.

**Composite arithmetic worth knowing** **[P]**
- `get_hourly_price_and_cost_data` uses the published `positiveImbalance` and `negativeImbalance`, not calculated ones. It derives unit costs as `ptf − pos` and `neg − ptf`, adds `calculate_unit_kupst_cost_by_contract`, and maps "Enerji Açığı" to −1, "Enerji Fazlası" to +1, anything else to 0 — [price_and_cost.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/composite/price_and_cost.py)
- `get_reference_imbalance_costs` is the mean of the two unit costs — same source.
- `gather_and_calculate_plant_costs` merges plan and actual by plant, defaulting to KUDÜP against UEVM, then prices each hour — [plant_costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/composite/plant_costs.py)
- `calculate_portfolio_costs` prices each plant separately ("pre_aggregator"), then nets imbalance by contract ("aggregator"). KÜPST stays a per-plant sum in both views, and the difference is reported as savings. Its docstring warns it covers generation only and that aggregator KÜPST rules are not modelled — same source.
- `calculate_idm_contract_stats` rebuilds WAP from the trade log and adds TAD. `calculate_org_activity` splits positions into day trades and day-ahead closes, with an estimated PnL that assumes intraday trades happened at WAP — [org_activity.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/composite/org_activity.py)
- `calculate_wmape` is Σ|forecast − actual| / Σactual, and `calculate_error_list` offers ae, bias, pbias, ape and se — [evaluation.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/evaluation.py)
- `util/certificate.py` embeds an EPİAŞ SSL certificate labelled "valid from May 2023", whose validity ended 2024-06-03 by its own encoded dates. I did not check whether any active path still uses it — [certificate.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/certificate.py)
- CLI: 12 subcommands (`list`, `categories`, `search`, `describe`, `call`, `schema`, `install-skills`, `plugin-path`, `install-plugin`, `mcp-config`, `mcp-server`, `version`), added in 1.3.9, 2026-09-06. Data goes to stdout, diagnostics to stderr, and discovery needs no credentials **[P]** — [cli.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/cli.py), [AGENTS.md](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/AGENTS.md)
- MCP server: 18 tools (3 discovery, 13 data, 2 pure calculators) and 2 resources (`eptr2://schema`, `eptr2://help/{call_key}`), FastMCP based, added in 1.3.0, 2025-11-05 **[P]** — [mcp/server.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/mcp/server.py), [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md)
- Agent skills: 7 (`api-discovery`, `consumption-data`, `convenience-wrappers`, `generation-tracking`, `imbalance-costs`, `market-operations`, `price-analysis`), first added in 1.3.2, 2025-12-28; also packaged as an Agent Plugin **[P]** — [.agents/skills](https://github.com/Tideseed/eptr2/tree/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/.agents/skills), [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md)
- A machine-readable schema ships in the package, generated from the same mapping code, with bilingual titles **[P]** — [schema.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/agentic/schema.py)
- Repository metadata on 2026-11-01: 36 stars, 4 forks, 0 open issues, pushed the same day **[L]** — [GitHub API](https://api.github.com/repos/tideseed/eptr2)

Where the primary regulation and eptr2 now differ. These are for the maintainer:
- The source carries `TODO: cite the board decision / Resmi Gazete issue` for the 26_02 row **[P]** — [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py). The citations are Decisions 14907 and 14911 of 2026-09-24, in Official Gazette 33405 of 2026-10-19 **[P]** — [Decisions 14907 to 14913](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf)
- Decision 14907 Art. 2(1)(f) applies the 30-fault threshold to "Yenilenebilir Enerji Kaynakları" and 25 to "Diğer Kaynaklar" **[P]** — same source. eptr2 applies 30 to wind and solar only; hydro, geothermal and biomass fall to `other`, threshold 25 **[P]** — [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py)
- eptr2's 26_02 comment says the imbalance and KÜPST formulas are unchanged **[P]** — [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py). The deviation formula did change: Decision 14029 has UDÜPS = |UEVM − BUDÜP| **[P]** — [Decision 14029](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-18.pdf), and Decision 14907 has UDÜPS = |(UEVM − UEÇM) − BUDÜP| **[P]** — [Decision 14907](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf)
- DUY amendment Art. 22 also rewrites the EDTA and EDTB formulas in Art. 110 **[P]** — [DUY amendment, RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf)
- Consumption categories start 2027-01-01 (multiplier 0.01, tolerances 0.75 and 0.30). eptr2 notes these are not yet included **[P]** — [Decision 14907](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf), [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py)

Further differences found by running 1.4.0 against the primary text on 2026-11-01 **[P, L]**. Sources for the regulation side are [Decision 14029](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-18.pdf), [Decision 14907](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf) and [DUY](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf); the code side is [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py) and [plant_costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/composite/plant_costs.py):

| Item | Primary text | eptr2 1.4.0 behaviour | Effect |
|---|---|---|---|
| `26_01` storage-plant multiplier | Decision 14029 Art. 2(1)(a): n = 0.10 | `plant_w_battery` is not in the `26_01` row, so it falls to `other`: 0.05 | Unit KÜPST understated by half for January to October 2026 |
| `26_01` unlicensed multiplier | Art. 2(1)(c): n = 0.02, by plant | `unlicensed_from_transmission`: 0.05, or 0.08 with the fault flag | Overstated 2.5 times |
| `26_01` fault thresholds | Art. 2(1)(ç): 30 renewable, 25 other | No threshold in the row, so `is_kupst_maintenance_penalty_applicable` returns False at any count | The helper never fires in `26_01`, though the flag still works if a caller sets it |
| `26_02` hydro threshold | "Yenilenebilir Enerji Kaynakları" ≥ 30 | `hydro` normalizes to `other`, threshold 25, so 25 faults returns True | Penalty applied 5 faults early, for hydro, geothermal and biomass |
| KÜPSM plan reference | abs(UEVM − BUDÜP), where BUDÜP = KUDÜP + YAL − YAT + SRDM + SFHM | `calculate_kupsm(actual, forecast, tol)` is correct only if `forecast` is BUDÜP, but `gather_and_calculate_plant_costs` passes KUDÜP or KGÜP | A plant following a 20 MWh up instruction shows 3 MWh of false KÜPSM in the worked example below |
| Tolerance base, group | Art. 111: 10% of market volume PH, the Board may lower the rate | `calculate_imbalance_amount` uses 5% of abs(actual), and PH can be larger than abs(actual) | Different split, see the worked example |
| Mixed portfolios | Multiplier follows the plant's category | `calculate_portfolio_costs` takes one `unit_kupst_cost` at category `other`, while its tolerance follows each plant | From `26_02`, wrong for storage and unlicensed plants |
| 750 TL floor | In the text as changed by RG 32755, in force 2025-01-01; absent from the 2020 text | `pre_2026` applies 750 to every earlier hour | May overstate old hours where max(PTF, SMF) was below 750. The exact start date between 2020 and 2025 is unchecked |
| `kupsm_tol` in `return_detail` | Docstring: forecast × tolerance in MWh | Returns the ratio, 0.15 instead of 15 | Mislabelled field |
| Docstring examples | `{'pos': 94.0, 'neg': 116.5}` for PTF 100, SMF 110 | Actual `{'pos_imb_price': 97.0, 'neg_imb_price': 116.6}`, and `calculate_kupst_cost` gives 75.0, not 90.0 | Stale documentation; the 2026 formula itself is right |
| `get_hourly_price_and_cost_data` | Direction comes from the published label | Empty `systemStatus` maps to sd_sign 0, as if balanced | Hours not yet published look balanced |

None of these touch the headline imbalance price: for all branches I tested, `calculate_unit_imbalance_price_2026` matches eq. (17).

### Inferences
- **The cost layer is the real moat.** The API is reproducible by anyone, but a dated, per-hour regulation table is expensive to keep correct. A US equivalent would be a tariff and settlement rule table per ISO.
- **The UDÜPS change mostly matters for storage and plants with on-site consumption.** For a pure generator UEÇM is near zero. I have not quantified this.
- **eptr2's agent surface has no rate-limit awareness.** Agents that loop could hit the 1 request per second average. Composite functions space some calls, but 429 is not retried.

### Gaps
- I ran the pure calculators, but not eptr2's test suite, and I did not exercise any authenticated path.
- I could not compare calculated imbalance prices with EPİAŞ's published ones, because `mcp-smp-imb` needs a ticket. The code comment records the maintainer's own check: before a fix, 483 of 15,635 published hours from 2025-01 to 2026-10 differed, all traced to the ceiling used for January to March 2026 — [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py). That is a claim in the source, which I did not repeat.

## What is the exact calculation of every derived value, with one worked example each?

### Takeaway
Turkish prices form in three layers. PTF is an optimization result, SMF is a merit-order lookup done by the system operator, and imbalance and KÜPST are fixed formulas applied to those two prices, so an analyst can recompute the third layer but not the first two. eptr2's imbalance price matches the regulation in every branch I tested, while KÜPST is right only if the caller supplies BUDÜP rather than KUDÜP, and YEKDEM, capacity and ancillary payments have no calculator in eptr2 at all.

### Cited Findings

Conventions for this section. "Illustrative" means the inputs are mine and only the rule is sourced. "Live" means real prices from the anonymous dashboards, fetched 2026-11-01 at about 20:55 Istanbul time **[L]**. All eptr2 outputs come from version 1.4.0 **[L]**.

#### 1. PTF, the day-ahead clearing price (Piyasa Takas Fiyatı; `mcp`, `interim-mcp`)

- **Who and when.** EPİAŞ computes it daily under DUY Art. 58 to 60. A single provisional price (KPTF) is computed ignoring inter-zone limits. If flows fit, it becomes the final price (NPTF); if not, zone prices are set **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)
- **Software.** Built in-house from August 2015, live 2016-06-01, method document revised 2022-04-08 and 2025-02-20 **[P]** — [EPİAŞ PTF method](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf)
- **Objective.** Maximize total daily surplus: the sum of consumer and producer surplus across hourly, block and flexible orders **[P]** — same source, and [Usul ve Esaslar Art. 9](https://www.epias.com.tr/wp-content/uploads/2022/09/Gun-Oncesi-Piyasasi-Tekliflerinin-Yapisi-ve-Tekliflerin-Degerlendirilmes....docx)
- **Model class.** Mixed-integer quadratic program (MIQP). Decision variables are hourly segment acceptance x, block acceptance y (binary), flexible start z (binary), price p per period, and curtailment flags **[P]** — [EPİAŞ PTF method](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf)

Order types, from the same 2025 document **[P]**:

| Type | Rule |
|---|---|
| Hourly | Up to 32 buy and 32 sell price levels. Quantity between breakpoints is linearly interpolated, so the match is the quantity on that line at the PTF |
| Block | One price, at least 3 consecutive hours, at most 6,000 lots (600 MWh) per hour, each hour within a factor of 3 of the previous one, at most 50 per participant per day, all-or-nothing |
| Linked block | At most 6 orders over 3 levels, same direction. A child needs its parent accepted |
| Flexible | Window of 8 to 24 hours, duration up to 4 hours, at most 1,000 lots per hour, at most 6 per delivery day. The operator picks the start. All-or-nothing, and the model has both buy and sell sides |

Constraints on the published result, a to h **[P]** — same source:
- (a) Supply equals demand each period.
- (b) Hourly orders match the quantity on their line at p_t.
- (c, d) Blocks are all-or-nothing, and links are respected.
- (e, f) Flexible orders are all-or-nothing and start at most once.
- (g) If a sell block's price is at or below its quantity-weighted PTF, it **must** be accepted: P_b ≤ Σδ_bt·p_t·Q_bt / Σδ_bt·Q_bt implies y_b = 1, with the mirror rule for buys.
- (h) The same for flexible orders, if any feasible start passes.

Two consequences:
- Out-of-the-money blocks may still be accepted. EPİAŞ calls these "paradoks dolayısı ile kabul edilen" orders, and they create the side payment.
- Blocks in the money cannot be rejected when there is no curtailment: "fiyatı uygun olan blok ve esnek tekliflere kabul garantisi verilmektedir" **[P]** — same source.

Solve path **[P]** — same source: preprocessing (aggregation, variable elimination), then tabu search and a genetic algorithm in parallel for a starting point, then a solver on a relaxed model without g and h. If the relaxed result satisfies g and h, it is final. If not, the main model runs, the relaxed result is repaired, and the higher surplus wins. Prices round to kuruş and quantities to lots.

Scarcity and DST: if demand exceeds supply at the cap, PTF sits at the cap and hourly buys are cut pro rata by Kesinti Oranı = (Talep(Pmax) − Arz(Pmax)) / Talep(Pmax), with the mirror rule for sells at the floor **[P]** — same source. DST days clear 23 or 25 hours (DUY Art. 60(5)) **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)

eptr2 has no clearing function. It fetches `mcp` and the inputs needed to study it: `supply-demand`, `dam-bid`, `dam-offer`, `pi-bid`, `pi-offer`, `dam-block-*`, `dam-flexible-*`, `dam-diff` **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json)

Worked example, illustrative, solved by my own enumeration, not by EPİAŞ's solver. Hourly supply S(p) = 10,000 + 4p MWh. Demand D1 = 26,000 − p and D2 = 27,000 − p. A block sells 1,000 MWh in both hours at 3,150 TL/MWh. A flexible order sells 500 MWh in one hour at 3,050 TL/MWh **[L]**:

| Block | Flexible hour | PTF H1 | PTF H2 | Block's weighted PTF | Total surplus (TL) | Rules g, h |
|---|---|---:|---:|---:|---:|---|
| No | None | 3,200 | 3,400 | 3,300 | 163,750,000 | Fails both |
| No | H1 | 3,100 | 3,400 | 3,250 | 163,800,000 | Fails g |
| No | H2 | 3,200 | 3,300 | 3,250 | 163,900,000 | Fails g |
| Yes | None | 3,000 | 3,200 | 3,100 | 163,850,000 | Fails h |
| Yes | H1 | 2,900 | 3,200 | 3,050 | 163,800,000 | Pass |
| **Yes** | **H2** | **3,000** | **3,100** | **3,050** | **163,900,000** | **Pass, chosen** |

The block's own surplus is 1,000 × (3,000 − 3,150) + 1,000 × (3,100 − 3,150) = −200,000 TL, so it is paradoxically accepted. Its uplift is 100 TL/MWh on 2,000 MWh, which is 200,000 TL, recovered through the side payment in section 10. "No block, flexible H2" ties on surplus, but rule g forbids it because 3,150 is below that case's 3,250.

#### 2. SMF, the system marginal price (Sistem Marjinal Fiyatı; `smp`, `smp-dir`)

- **Who and when.** TEİAŞ determines it and announces it within 4 hours after the period (Art. 68(1)(e)). Instructions and SMF are reconciled in the same 4 hours and cannot change afterwards (Art. 78) **[P]** — [DUY amendment, RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf)
- **Offers.** Up to 15 levels each way, minimum 10 MW, in 1 MW steps, deliverable within 15 minutes, due by 15:30. Up-offers must be at or above the final PTF, down-offers at or below it (Art. 70). If clocks go forward, PTF is taken as 0 for those periods. If they go back, the mean of the repeated periods is used **[P]** — same source
- **Price band.** For non-hydro plants, the gap between highest and lowest offer in a direction may not exceed 50% of the lowest up-offer or the highest down-offer **[P]** — [Decision 14910](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf)
- **Direction and net volume (Art. 101).** ΣYALM > ΣYATM means energy deficit, < means surplus, = means balanced, and NTH = abs(ΣYALM − ΣYATM) **[P]** — [RG 2011-11-03, item 10](https://www.resmigazete.gov.tr/eskiler/2011/11/20111103-10.htm). The article lists tags 0, 1 or 2 **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5), while the operating procedure of 2020-05-11 uses only 0 (energy balance) and 1 (system constraints) **[P]** — [SMF procedure](https://www.epias.com.tr/wp-content/uploads/2021/01/Dengeleme-Guc-Piyasasi-kapsaminda-Etiket-Degerlerinin-Belirlenmesi-ve-Sistem-Marjinal-Fiyatinin-Hesaplanmasi-Proseduru-11.05.2020.doc)
- **The price (Art. 109).** In deficit, start from the cheapest up-offer and take the highest price matching NTH. In surplus, start from the highest down-offer and take the lowest price matching NTH. When balanced, SMF = NPTF **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)
- **Not the last accepted offer.** "Bir teklif fiyatının Sistem Marjinal Fiyatının belirlenmesinde dikkate alınması için talimat almış olması şartı aranmaz" (Art. 109(2)). From 2026-10-19, uninstructed cold or warm reserve offers under Art. 72(3) are excluded **[P]** — same source
- **What gets paid (Art. 103, 106).** In deficit, an up-offer at or below SMF is paid SMF, and one above SMF is paid its own offer. In a balanced or surplus period, up-offers get their own price. Down-offers mirror this **[P]** — same source
- **Non-delivery.** A second price, YGSMF, is computed from delivered volume only. The cost gap is charged to those who failed to deliver, pro rata (Art. 102/A, 105/A) **[P]** — same source
- **Emergency instructions.** They settle at the period's highest up or lowest down price. Without one, last month's mean offer in that direction applies, bounded by PTF and the cap (Art. 75(2)) **[P]** — [DUY amendment, RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf)
- **Publication.** Tag-1 volumes appear after the fourth hour following the hour **[P]** — [SMF procedure](https://www.epias.com.tr/wp-content/uploads/2021/01/Dengeleme-Guc-Piyasasi-kapsaminda-Etiket-Degerlerinin-Belirlenmesi-ve-Sistem-Marjinal-Fiyatinin-Hesaplanmasi-Proseduru-11.05.2020.doc). EPİAŞ describes system direction as "Derived from preceding 4 hours' instructions" **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)

Worked example, illustrative, with final PTF 3,000. Up stack: A 3,100 × 100 MW, B 3,200 × 150, C 3,350 × 200, D 3,600 × 300. Accepted up: A 100, B 150, C 100, and D 50 for a constraint. Accepted down: 120 from Z at 2,900 **[L]**:
1. ΣYALM = 400 and ΣYATM = 120, so the system is in deficit and NTH = 280.
2. Stacking from the cheapest offer, A reaches 100, B 250 and C 450. NTH falls inside C, so **SMF = 3,350**.
3. A, B and C are paid 3,350. D is paid its own 3,600, because 3,600 exceeds SMF.
4. Z pays its own 2,900, because the period is in deficit.

Live 2026-11-01 shows the range: SMF was 0 at 09:00 and 10:00 against PTF 1,995 and 500.01, and 3,634 at 15:00 against PTF 3,191 **[L]** — [balancing dashboard](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/balancing-power-market)

#### 3. WAP, the intraday weighted average price (Ağırlıklı Ortalama Fiyat, AOF; `wap`)

- **Definition.** "her bir kontrata ilişkin işlemlerin saatlik bazda hacimsel ağırlıklı ortalama fiyatıdır", so AOF_c = Σ(p_i × q_i) / Σq_i over the contract's trades **[P]** — [Decision 14968, r16](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- **Trade prices.** Continuous matching, one lot is 0.1 MWh, and each trade takes the price of the order that entered the book first (Art. 66/F) **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)
- **Limits.** Floor is the DAM floor. Ceiling = DAM ceiling × (1 + min(k, l)), so 4,500 × 1.03 = 4,635 today (Art. 66/C(6)) **[P]** — [DUY amendment, RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf), [time.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/time.py)
- **eptr2.** `calculate_idm_contract_stats` rebuilds WAP from `idm-log` and adds TAD, the quantity-weighted mean of abs(p − WAP). The code comment says sum(p × q)/10 equals `tradingVolume` and the log-derived WAP equals the `wap` endpoint to the cent **[P]** — [org_activity.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/composite/org_activity.py)

Worked example with eptr2, illustrative. Trades on PH26110110: 100 lots at 3,000, 300 at 3,100, 100 at 2,950. WAP = (300,000 + 930,000 + 295,000) / 500 = **3,050**, volume 50 MWh, TAD 60 **[L]**.

#### 4. Positive and negative imbalance prices (Pozitif, Negatif Dengesizlik Fiyatı; `mcp-smp-imb`)

Current formula, DUY Art. 110(1), eq. (17), in force 2026-01-01 **[P]** — [RG 33122 image](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-1.htm):
- **Negative imbalance (short), ceiling case.** If max(NPTF, SMF_N) = AFL: EDT(−) = EDM(−) × (AFL × 1.05) × (1 + k)
- **Negative imbalance, other cases.** EDT(−) = EDM(−) × max(V, NPTF, SMF_N) × (1 + k)
- **Positive imbalance (long), low-price case.** If min(NPTF, SMF_P) < V: EDT(+) = EDM(+) × (−1) × B × (1 + l)
- **Positive imbalance, other cases.** EDT(+) = EDM(+) × min(NPTF, SMF_P) × (1 − l)
- **Sub-period prices.** SMF_N = max(SMF_ç) and SMF_P = min(SMF_ç), over the 15-minute DGP periods ç inside hour u.

The 15-minute rule (Art. 91(2)) may not start before 2027-01-01 (Provisional Art. 40), so today SMF_N = SMF_P = the hourly SMF **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5). The 15-minute period sits inside a 1-hour settlement period (Art. 91(1)).

Every parameter by period:

| Parameter | `pre_2026` (to 2025-12-31) | `26_01` (2026-01-01 to 10-31) | `26_02` (from 2026-11-01) |
|---:|---|---|---|
| Formula | neg = max(PTF, SMF) × (1 + k); pos = min(PTF, SMF) × (1 − l) | Eq. (17) | Eq. (17) |
| k, l in deficit ("Enerji Açığı") | 0.03, 0.03 | 0.06, 0.03 | 0.06, 0.03 |
| k, l in surplus ("Enerji Fazlası") | 0.03, 0.03 | 0.03, 0.06 | 0.03, 0.06 |
| k, l when balanced ("Dengede") | 0.03, 0.03 | 0.03, 0.03 | 0.03, 0.03 |
| V (TL/MWh) | Not used | 150 | 100 |
| B (TL/MWh) | Not used | 100 | 100 |
| Ceiling multiplier | None | 1.05 | 1.05 |
| AFL (TL/MWh) | Not used in the formula | 3,400, then 4,500 from 2026-04-04 | 4,500 |

Sources: 2020 formula **[P]** — [RG 31027](https://www.resmigazete.gov.tr/eskiler/2020/02/20200202-1.htm); k and l for 2026 **[P]** — [Decision 14030](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-19.pdf); starting values V = 150 and B = 100 are written into Art. 110(2) itself **[P]** — [DUY PDF](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf); V = 100 **[P]** — [Decision 14911](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf); pre-2026 k, l = 0.03 and AFL dates **[P for code only]** — [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py), [time.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/time.py)

How eptr2 implements it **[P]** — [`calculate_unit_imbalance_price_2026`](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py):
- It sets a direction sign from the inputs. If PTF differs from SMF, the prices decide, and a conflicting label is overridden with a warning. On a tie it uses the given label, then SMF = ceiling means deficit, SMF = floor means surplus, otherwise balanced.
- `low_margin` is 0.03 and `high_margin` 0.06. The high one goes to the side aggravating the system: neg in deficit, pos in surplus.
- Unit cost is measured against PTF: `pos_cost = PTF − pos`, `neg_cost = neg − PTF`.
- `*_by_contract` picks the period and ceiling from the contract date, so ranges across a rule change price correctly.

Every branch, eptr2 `calculate_unit_imbalance_price_by_contract`, illustrative inputs **[L]**:

| Case | Contract | PTF | SMF | Pos price | Neg price |
|---|---|---:|---:|---:|---:|
| Deficit, 26_02 | PH26110110 | 3,000 | 3,400 | 2,910.00 | 3,604.00 |
| Surplus, 26_02 | PH26110110 | 3,000 | 2,500 | 2,350.00 | 3,090.00 |
| Tie, balanced | PH26110110 | 3,000 | 3,000 | 2,910.00 | 3,090.00 |
| Tie, "Enerji Açığı" | PH26110110 | 3,000 | 3,000 | 2,910.00 | 3,180.00 |
| Tie, "Enerji Fazlası" | PH26110110 | 3,000 | 3,000 | 2,820.00 | 3,090.00 |
| SMF at ceiling | PH26110110 | 4,000 | 4,500 | 3,880.00 | 5,008.50 |
| Below V, surplus | PH26110112 | 80 | 50 | −106.00 | 103.00 |
| V sensitivity, last 26_01 day | PH26103112 | 120 | 130 | −103.00 | 159.00 |
| Same prices, first 26_02 day | PH26110112 | 120 | 130 | 116.40 | 137.80 |
| Ceiling at the old cap | PH26031512 | 3,400 | 3,400 | 3,298.00 | 3,784.20 |
| Pre-2026, deficit | PH25123112 | 3,000 | 3,400 | 2,910.00 | 3,502.00 |
| Pre-2026, surplus | PH25123112 | 3,000 | 2,500 | 2,425.00 | 3,090.00 |

Live, 2026-11-01, the first delivery day of `26_02`. Direction comes from the sign of the dashboard's YAL + YAT, which is my reading of those columns. No published imbalance price was available to compare **[L]** — [DAM](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/day-ahead-market), [balancing](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/balancing-power-market):

| Hour | PTF | SMF | YAL | YAT | Direction | Pos price | Neg price | Note |
|---|---:|---:|---:|---:|---|---:|---:|---|
| 00:00 | 3,633.99 | 2,600.00 | 0 | −288.7 | Surplus | 2,444.00 | 3,743.01 | Normal surplus: 2,600 × 0.94 |
| 07:00 | 3,449.00 | 3,449.00 | 104.5 | −186.8 | Surplus | 3,242.06 | 3,552.47 | Tie. Without direction, pos would be 3,345.53 |
| 09:00 | 1,995.00 | 0.00 | 0 | −2,380.8 | Surplus | **−106.00** | 2,054.85 | Long party pays: −100 × 1.06 |
| 12:00 | 324.99 | 100.00 | 0 | −250.3 | Surplus | 94.00 | 334.74 | min = 100, not below V, so 100 × 0.94 |
| 13:00 | 2,018.88 | 2,981.00 | 456.5 | −21.9 | Deficit | 1,958.31 | 3,159.86 | Normal deficit: 2,981 × 1.06 |
| 14:00 | 3,455.26 | 3,455.26 | 741.8 | −11.7 | Deficit | 3,351.60 | 3,662.58 | Tie. Without direction, neg would be 3,558.92 |
| 15:00 | 3,191.00 | 3,634.00 | 932.6 | −171.8 | Deficit | 3,095.27 | 3,852.04 | Normal deficit |

In 8 of the 16 published hours, SMF was below half of PTF, and the 14:00 tie moves the short price by 103.66 TL/MWh. Passing `system_direction` matters on real days.

#### 5. Imbalance quantity and amounts (Enerji Dengesizlik Miktarı, Tutarı; `imb-qty`, `imb-vol`)

- **Quantity, Art. 111 eq. (18)**: EDM = Σ(UEVM − UEÇM) + UEİAM + GİPM + VEPM + (ΣSAM − ΣSSM) + (ΣKEYATM − ΣKEYALM). In words: metered generation minus consumption, plus net purchases on bilaterals, intraday, futures and day-ahead, adjusted for delivered instructions. Positive means long **[P]** — [RG 31027](https://www.resmigazete.gov.tr/eskiler/2020/02/20200202-1.htm). The 2026 amendment redefines KEYALM and KEYATM by 15-minute period **[P]** — [DUY amendment, RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf)
- **Monthly split, changed 2026-10-19.** It was EDTA = max(ΣΣEDT(+); 0) and EDTB = ΣΣEDT(−) − min(ΣΣEDT(+); 0). It is now EDTA = ΣΣmax(EDT(+); 0) and EDTB = ΣΣEDT(−) − ΣΣmin(EDT(+); 0) **[P]** — [RG 33122](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-1.htm), [RG 33405](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf)

Worked example of that change, illustrative. +10 MWh at 2,910, +5 MWh at −106, −8 MWh at 3,604 **[L]**:

| Rule | EDTA | EDTB | Net |
|---|---:|---:|---:|
| Monthly sum, before | 28,570 | 28,832 | −262 |
| Period by period, after | 29,100 | 29,362 | −262 |

The net is the same. The gross receivable and payable both grow, because negative-priced long hours no longer offset other long hours.

- **Group tolerance, Art. 111(3) to (5)** (Dengeden Sorumlu Grup, DSG). TAM = VEPAM + KEYATM + İAAM + SAM + GİPAM. TSM = VEPSM + KEYALM + İASM + SSM + GİPSM. NAM = UEVM + max(TAM − TSM, 0). NSM = UEÇM + max(TSM − TAM, 0). PH = max(NAM, NSM). DO = abs(BEDM / PH) **[P]** — [DUY PDF](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf)
- If DO ≤ 10%, the whole individual imbalance stays in the group. Above 10%, the part up to 10% of PH stays and the rest is charged under Art. 110(1). The Board sets how far the rate falls by each 1 December. Groups of distribution and incumbent retail companies stay at 100% until 2027-01-01 (Provisional Art. 39) **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)

Worked example, illustrative, at the 10% base rate. A plant generates 88 MWh against a 100 MWh bilateral sale. TAM 0, TSM 100, NAM 88, NSM 100, PH 100, BEDM −12, DO 12%. So 10 MWh stays in the group and 2 MWh is individual **[L]**. eptr2's `calculate_imbalance_amount(actual=88, forecast=100, is_producer=True)` gives a tolerance of 4.4 and an effective imbalance of −7.6, because it uses 5% of actual **[L]**. Its 5% appears in the code without a citation.

Combined single-hour cost with eptr2, illustrative. Wind, contract PH26110110, PTF 3,000, SMF 3,400, plan 100, actual 70: imbalance 30 × 604 = 18,120 TL, KÜPST 2,550 TL, total **20,670 TL**, from `calculate_diff_costs_by_contract` **[L]**.

Portfolio netting, illustrative, same hour. Plant A is −20 MWh, plant B +15 MWh. Separately: 20 × 604 + 15 × 90 = 13,430 TL. Netted to −5 MWh: 5 × 604 = 3,020 TL, a 77.5% saving. This is the mechanism behind aggregators and groups **[L]**.

#### 6. KÜPST, the plan deviation charge (Kesinleşmiş Üretim Planından Sapma Tutarı; no endpoint)

Formulas, in order **[P]** — [Decision 14907](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf), [DUY PDF, eq. 17a](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf):
1. Expected plan: BUDÜP = KUDÜP + (ΣYALM − ΣYATM) + SRDM + SFHM. SRDM is secondary frequency imbalance and SFHM is limited frequency sensitive mode reserve.
2. Deviation: UDÜPS = abs((UEVM − UEÇM) − BUDÜP). Decision 14029 had abs(UEVM − BUDÜP) until 2026-10-31.
3. Deviation quantity: KÜPSM = UDÜPS − m × BUDÜP if UDÜPS > m × BUDÜP, otherwise 0.
4. Charge: KÜPST_p = ΣΣΣ KÜPSM × max(750, NPTF, SMF) × n.

Unlicensed plants use production only (Art. 1(3)). Multi-source plants use the main source's tolerance. Communities formed as balancing units use a capacity-weighted tolerance (Art. 4). The 750 floor is in the text as changed by RG 32755, in force 2025-01-01, and absent from the 2020 text. I did not check the versions in between **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5), [RG 31027](https://www.resmigazete.gov.tr/eskiler/2020/02/20200202-1.htm)

Tolerance m and multiplier n by plant category and period:

| Category | Pre-2026, per eptr2 | Decision 14029 (2026-01 to 10) | Decision 14907 (from 2026-11-01) |
|---|---|---|---|
| Wind | m 0.17; n 0.03 (0.05 flagged) | m 0.15; n 0.05, 0.08 at ≥ 30 faults | Same |
| Solar | m 0.10; n as above | m 0.08; n 0.05, 0.08 at ≥ 30 faults | Same |
| Other renewable (hydro, geothermal, biomass) | m 0.05; n as above | m 0.05; n 0.05, 0.08 at ≥ 30 faults | Same |
| Other sources | m 0.05; n as above | m 0.05; n 0.05, 0.08 at ≥ 25 faults | Same |
| Generation with storage | Not separate | m 0.05; n 0.10 | Same |
| Unlicensed, transmission | Not separate | m 0.20; n 0.02 by plant | Same |
| Unlicensed, distribution | Not separate | No row | m 0.25; n 0.01 by participant |
| Standalone storage | Not separate | No row | m 0.20; n 0.02 |
| Community as balancing unit | Not separate | Weighted m; n 0.05 | Same |
| Consumption, DUY 17(2)(a) to (ç) | None | None | m 0.75; n 0.01 from 2027-01-01 |
| Other consumption | None | None | m 0.30; n 0.01 from 2027-01-01 |

Sources: [Decision 14029](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-18.pdf), [Decision 14907](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf) **[P]**. The pre-2026 column is code only **[P for code]** — [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py). The fault count is per UEVÇB in the billing period. Non-delivered instruction reporting has separate criteria, including delivery ratios of 85% for reservoir hydro, 80% for gas and 70% for others **[P]** — [Decision 14908](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf)

Worked example with eptr2, `calculate_kupst_cost_by_contract`, contract PH26110110, PTF 3,000, SMF 3,400, plan 100, actual 70, so the price base is 3,400 **[L]**:

| Category | Tolerance (MWh) | KÜPSM (MWh) | Unit (TL/MWh) | KÜPST (TL) |
|---|---:|---:|---:|---:|
| Wind | 15 | 15 | 170 | 2,550 |
| Wind, fault multiplier | 15 | 15 | 272 | 4,080 |
| Solar | 8 | 22 | 170 | 3,740 |
| Other | 5 | 25 | 170 | 4,250 |
| Generation with storage | 5 | 25 | 340 | 8,500 |
| Unlicensed, transmission | 20 | 10 | 68 | 680 |
| Unlicensed, distribution | 25 | 5 | 34 | 170 |
| Standalone storage | 20 | 10 | 68 | 680 |

Floor case: PTF 100, SMF 200, wind. The base is 750, so unit 37.5 and KÜPST 562.50 TL **[L]**.

Why BUDÜP matters, illustrative, wind, m = 0.15 **[L]**:

| Case | KUDÜP | YAL | UEVM | UEÇM | BUDÜP | KÜPSM under 14907 | `calculate_kupsm(actual, KUDÜP)` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Followed a 20 MWh up instruction | 100 | 20 | 118 | 0 | 120 | 0 | 3 |
| On-site draw | 100 | 0 | 80 | 5 | 100 | 10 | 5 |

#### 7. YEKDEM unit cost (Yenilenebilir Enerji Kaynakları Destekleme Mekanizması; `ren-unit-cost`)

Regulation: Yenilenebilir Enerji Kaynaklarının Belgelendirilmesi ve Desteklenmesine İlişkin Yönetmelik, amended as late as 2026-10-19 **[P]** — [YEKDEM regulation PDF](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.18907.pdf). Plants sell into the market themselves (Art. 15(1)), and YEKBED pays or collects the difference.

| Step | Formula | Article |
|---|---|---|
| Total cost | YEKTOB = ΣΣΣΣ(UEVM × y × YEKF) + Σ(LÜYTOB − TELMT), plus Art. 18(3), (4) local content amounts | 12(1), 12(5) |
| Capacity-increase factor | y, from installed power before and after a capacity addition | 12(3) |
| Income | YG = ΣΣΣΣ(UEVM × y × PTF × j) + ΣΣΣ(LÜNET × PTF × p) + ΣKB + ΣFB + ΣLKB | 15(2) |
| Supplier share | ÖYO_i = ΣΣUEÇM_i / ΣΣUEÇM, supply-obligation consumption | 13(1) |
| Charge to supplier | ÖYT_i = YEKTOB × ÖYO_i | 14(1) |
| Income to supplier | YGT_i = YG × ÖYO_i | 15(3) |
| Licensed plant | YEKBED_i = ΣΣΣ(UEVM × y × [YEKF − (PTF × j)]). It can be negative | 18(1) |
| Unlicensed, per aggregator or retailer | YEKBED_m = LÜYTOB − TELMT − ΣΣ(LÜNET × PTF × p) | 18(2) |
| Competition participation fee | KB = ΣΣ[max(ΣUEVM − ΣUEÇM, 0) × TF] | 15(4) |

j and p are Board-set tolerance coefficients. If YG exceeds YEKTOB, ÖYO is recomputed for regulated tariff consumers only (Art. 13(4)) **[P]** — same source. EPİAŞ defines the unit cost as the mechanism's cost "calculated per unit of energy supplied", published in versions **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html). The expression below is my derivation, since no article states it: unit cost = (YEKTOB − YG) / ΣUEÇM.

There are also ex-ante figures: EMRA publishes the forecast per billing period under Art. 14(2). For July to December 2026, Decision 14718 of 2026-07-02 gives 423.99, 450.45, 581.14, 526.39, 488.86 and 393.75 **[S, public reproduction]** — [Decision 14718 at Lexpera](https://www.lexpera.com.tr/mevzuat/kurul-kararlari/enerji-piyasasi-duzenleme-kurulunun-02-07-2026-tarihli-ve-14718-sayili-karari-14718)

Worked example, illustrative, with j = p = 1 assumed, y = 1, PTF 2,500. Wind 400,000 MWh at YEKF 2,600. Solar 200,000 MWh at YEKF 2,300. LÜYTOB − TELMT = 890m TL. LÜNET 300,000 MWh. KB 5m TL. Total consumption 20,000,000 MWh **[L]**:
- YEKTOB = 1,040m + 460m + 890m = **2,390m TL**.
- YG = 1,500m + 750m + 5m = **2,255m TL**.
- A supplier with 10% share pays 239.0m and receives 225.5m, net 13.5m.
- Unit cost = 135m / 20,000,000 = **6.75 TL/MWh**.
- YEKBED: wind +40m. Solar −40m, because PTF is above its YEKF, so it pays back. Unlicensed +140m.

eptr2 has data keys (`ren-unit-cost`, `ren-lic-cost`, `ren-income`, `ren-total-cost`, `ren-ul-cost`) but no calculator **[P]** — [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py)

#### 8. Capacity mechanism payment (Kapasite Mekanizması; not on EPTR)

Regulation of 2021-12-18, in force 2022-01-01, replacing the 2018 one, amended 2023-12-31, 2024-07-25, 2025-01-03 and 2025-12-31 **[P]** — [Capacity regulation PDF](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf). TEİAŞ pays; the cost enters the transmission tariff (Art. 5(3)).

Half of each month's budget goes through each route (Art. 8(1), (4)) **[P]** — [RG 31693 formulas](https://www.resmigazete.gov.tr/eskiler/2021/12/20211218-9.htm), [RG 32771](https://www.resmigazete.gov.tr/eskiler/2025/01/20250103-2.htm):

| Eq. | Formula | Meaning |
|---|---|---|
| (1) | KAO_i = SMB_i × KG_i × KKO_i / Σ(SMB × KG × KKO) | Share of source type i |
| (2) | KÖ_i,p = KAO_i × BUTCE × KG_i,p / KG_i | Plant p's share of the first 50% |
| (3) | KÖ_i = KKO × [Σ_{PTF ≤ DMB} KG × SMB × 1h + Σ_{DMB < PTF < TMB} KG × (TMB − PTF) × 1h] | Second 50%, indexed to PTF |
| (4) | KKÖ_d = (B − ΣKÖ_y) × KÖ_d / ΣKÖ_d | If short, domestic is paid first, others share the rest |
| (5) | KKÖ_y = B × KÖ_y / ΣKÖ_y | If short even for domestic, others get nothing |
| (6) | KG_p = Σ_d KG_p,d / n | Daily-averaged eligible capacity |

SMB is the fixed cost component, DMB (değişken) the variable component, TMB their sum, KKO the capacity use rate. In hours with PTF ≥ TMB, eq. (3) pays nothing.

Rules **[P]** — [Capacity regulation PDF](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf):
- A plant failing to deliver 20% or more of its instructed energy in a month gets nothing that month (Art. 5(5)).
- Payment uses EAK when it is below installed capacity (Art. 8(7)), and capacity counts as 0 during outages (Art. 5(4)).
- Excluded: over 50% public, BOT, nuclear, any YEKDEM plant, wind, hydro, solar, under 50 MWe if domestic, under 100 MWe otherwise, and non-domestic plants under 50% efficiency (Art. 6(2)).
- Payments are calculated and announced within 30 days and paid within 45 (Art. 10).

Actual month: June 2026, published 2026-07-30 **[P]** — [TEİAŞ notice](https://www.teias.gov.tr/duyurular/kapasite-mekanizmasi-2026-yili-haziran-ayi-odeme-listesi-hakkinda):
- 17 gas plants, totalling 1,009,999,999.97 TL by my sum of the [payment list](https://webim.teias.gov.tr/file/218f9d17-2d6b-40ba-b8b5-48b165c3b000?download), and CNN Türk's report of 1.01bn agrees **[S]** — [CNN Türk](https://www.cnnturk.com/ekonomi/teias-17-elektrik-santraline-1-milyar-10-milyon-lira-odeyecek-3449698)
- Ten plants receive exactly 70,700,000 TL, one receives 0, and six are in between.
- Parameters: SMB_GAZ = 420.396 TL/MWh (base 390), DMB_GAZ = 3,283.50 TL/MWh (base 2,750), with indexation inputs for ÖTV, BOTAŞ price 18,000 TL/tSm3, ÜFE 5,552.52, FX 46.2878 and transmission charges — [parameter file](https://webim.teias.gov.tr/file/fef61557-c33a-4928-a6e1-ed9976e15df0?download)

Worked example of eq. (3), illustrative: June 2026 gas parameters, the 24 live PTFs of 2026-11-01, 500 MW, KKO 0.40. KKO is the 2024 figure from Provisional Art. 2, since I found no 2026 value. TMB = 3,703.896 **[L]**:
- 13 hours at or below DMB: 13 × 500 × 420.396 = 2,732,574.
- 8 hours between DMB and TMB: Σ500 × (3,703.896 − PTF) = 997,969.
- 3 hours at or above TMB (4,225, 4,000, 3,750.01): 0.
- KÖ = 0.40 × 3,730,543 = **1,492,217 TL** for that day, before the budget tests in eq. (4) and (5).

#### 9. Ancillary service capacity (Primer, Sekonder Frekans Kontrolü; `anc-pfk`, `anc-sfk`)

- The hourly capacity price is **the highest accepted bid**, paid to all regular providers (uniform), in TL/MW per hour. Extra reserve procured later is paid as bid (Art. 18, 26) **[P]** — [Ancillary regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.24112.pdf)
- Payment is built from reserve amount × capacity price × participation factor KS, where KS is 1 if delivery is verified under Art. 29 and 0 otherwise. I read the terms, not the equation image, for Art. 19 and 27 **[P]** — same source

Worked example, illustrative. Accepted bids of 200, 250 and 300 give a price of 300 TL/MW per hour. A 50 MW unit verified in 23 of 24 hours earns 50 × 300 × 23 = **345,000 TL** **[L]**.

eptr2 fetches `anc-pfk`, `anc-sfk`, `anc-pf-qty`, `anc-sf-qty` and merges them in `get_ancillary_reserve_data`, with no payment calculator **[P]** — [ancillary.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/composite/ancillary.py)

#### 10. Other derived values

**Day-ahead side payment (Fark Tutarı; `dam-diff`).**
- Basis: Art. 53/A, for gaps from rounding, block and flexible orders **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)
- Unit: AOPTF = Σ(PTF × q) / Σq over the accepted hours, and ÜFB is the unit amount keeping producer surplus non-negative, assessed jointly with linked orders **[P]** — [Usul ve Esaslar Art. 12](https://www.epias.com.tr/wp-content/uploads/2022/09/Gun-Oncesi-Piyasasi-Tekliflerinin-Yapisi-ve-Tekliflerin-Degerlendirilmes....docx)
- Allocation: uplift on sell orders (SFT) is charged to DAM buyers by their share of purchases, uplift on buy orders (AFT) to DAM sellers by their share of sales, and the rounding residual (YFT) to both sides by volume **[P]** — [Fark Tutarı Prosedürü](https://www.epias.com.tr/wp-content/uploads/2019/08/Fark-Tutar%C4%B1-Prosed%C3%BCr%C3%BC_v2_09.08.2019.docx). The equations are images I could not extract, so this is rebuilt from their defined terms.
- Example: the 200,000 TL of section 1 falls on buyers. A buyer with 10% of DAM purchases pays 20,000 TL **[L]**.

**Zero balance (Sıfır Bakiye Düzeltme Tutarı; `zero-balance`).**
- Eq. (21): SBDT = Σ(KEYATT − KEYALT) − ΣEDT + ΣKÜPST **[P]** — [RG 31027](https://www.resmigazete.gov.tr/eskiler/2020/02/20200202-1.htm). Only 0- and 1-tagged instructions count. The aim is that the market operator neither profits nor loses. A shortfall is TEİAŞ's debt, and a surplus its receivable (Art. 113) **[P]** — [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5)
- Example, illustrative, reading EDT as net receivable of balancing parties: KEYATT 1.0m, KEYALT 1.5m, ΣEDT −0.8m, ΣKÜPST 0.1m gives (1.0 − 1.5) + 0.8 + 0.1 = **+0.4m TL**, which TEİAŞ collects **[L]**.

**Market operator fee (Piyasa İşletim Ücreti).** The annual revenue ceiling is split equally across advance periods, then by k + l + m + n = 1 among DAM, balancing, imbalance settlement and intraday (Art. 116) **[P]** — same source.

**Price limits (`util/time.py`).**
- Rule: the cap is set from the fixed cost of peakers needed by the market, and EPİAŞ also computes VoLL. If DAM reaches the cap for 20 hours in a month, the cap falls 20%, down to 12.5% of VoLL, and resets on 1 April and 1 October. The floor is 0 or lower **[P]** — [Usul ve Esaslar, Decision 5629-16](https://www.epias.com.tr/wp-content/uploads/2023/07/Gun-Oncesi-Piyasasinda-ve-Dengeleme-Guc-Piyasasinda-Asgari-ve-Azami-Fiyat-Limitlerinin-Belirlenmesine-Iliskin-Usul-ve-Esaslar.docx)
- In practice: that 2023 copy's provisional article fixes the cap at 2,700 and suspends the 20-hour rule until a new decision, so the cap is an administered number **[P]** — same source.
- Values in eptr2, DAM cap then IDM cap: 4,800 and 4,944 from 2022-09-02; 4,200 and 4,326 from 2023-01-01; 3,650 and 3,760 from 2023-02-01; 3,050 and 3,142 from 2023-03-01; 2,600 and 2,678 from 2023-04-01; 2,700 and 2,781 from 2023-07-04; 3,000 and 3,090 from 2024-07-01; 3,400 and 3,502 from 2025-04-05; 4,500 and 4,635 from 2026-04-04 **[L]** — [time.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/time.py)

**Supply price index (Tedarik Fiyat Endeksi; `monthly-index`).** The low index is the active-energy bill at PTF plus the final YEKDEM unit price, divided by the bill at the national tariff. The high index uses the negative imbalance price instead of PTF. Available monthly, daily and yearly, informational only **[P]** — [EPİAŞ method](https://www.epias.com.tr/wp-content/uploads/2018/08/Aktif-Elektrik-Enerjisi-Tedarik-Fiyat-Endeksi-Metodolojisi-1.pdf)

### Inferences
- **A US reader can think of three layers:** cleared (PTF), administered by the operator (SMF, instruction tags), and tariff-like formula (imbalance, KÜPST, YEKDEM, capacity). For the mapping, check whether US settlement has anything like the third layer. Here, the imbalance charge is a designed penalty wedge around two market prices, not a market price of its own.
- **A deviation can pay twice.** A long or short plant pays the imbalance wedge and, past tolerance, KÜPST on the same MWh. Both go into the zero-balance pool, so the cost of imbalance is partly collected and partly transferred to TEİAŞ's account.
- **Negative imbalance prices exist in a market with a zero floor.** DAM and SMF cannot go below 0, yet a long party pays 106 TL/MWh when min(PTF, SMF) is under V. Lowering V from 150 to 100 narrows that band, so fewer solar-hour surpluses are charged.
- **The acceptance rule is the mirror image of what I recall from European day-ahead coupling,** where paradoxically rejected orders are allowed and paradoxically accepted ones are not. Turkey allows the second and forbids the first. That recollection is not sourced here, so verify it before using it in the comparison.
- **SMF can be set by an offer nobody received.** Since NTH nets all instructions and uninstructed offers still count, SMF is a position in the stack, not a clearing of accepted bids. It should not be treated as the marginal cost of any dispatched unit.
- **January 2027 is a data-model change, not just a parameter change.** With quarter-hour DGP, one hourly `smp` becomes up to four SMFs plus two derived prices, SMF_N and SMF_P. eptr2's calculators take a single `smp`, so they would need both, and SMF_N ≠ SMF_P would break the assumption that one number prices both sides. Art. 110(3) keeps plain SMF_t,u for KÜPST, which leaves open what hourly value applies.
- **The capacity budget looks capped per plant.** Ten of 17 plants at exactly 7.00% of the month's total suggests a cap that the regulation text I read does not state, probably in a Board decision.

### Gaps
- **j and p, the YEKDEM tolerance coefficients.** The formulas use them, but I found no value. This session's web search budget ran out before I could look further.
- **The Board decision behind 5% group tolerance.** Only eptr2 gives 5%. It is not among the Gazette items I could open for 2025-12-29.
- **Pre-2026 k, l and KÜPST tolerances.** I have them from eptr2 only. Decision 14029 Art. 5 repeals Decision 13025 of 2024-11-21, which I did not read.
- **Side payment and ÜFB equations.** Terms read, equation images not extracted, so section 10 describes allocation rather than exact algebra. The Usul ve Esaslar copy is from September 2022, while EPİAŞ's method records a change on 2025-02-20.
- **The SMF procedure** dates from 2020 and predates the 2026 amendments. I do not know whether an update exists.
- **EPİAŞ's solver,** time limit and optimality gap are not published in the method document.
- **Capacity parameters.** 2026 budget decision, KKO for 2026, parameters for domestic coal, the base formula for indexing SMB and DMB, and why one plant received 0. June 2026 only lists gas plants.
- **YEKF values** under Presidential Decision 7189. My example uses invented prices.
- **Dashboard `yal` and `yat` meaning.** Whether they include tag 1 instructions is undocumented, so the live direction column is my reading.
- **Profile coefficients (`multiple-factor`) and the İSKK equation** were not worked through. The current profile method is dated 2025-12 — [EPİAŞ procedures](https://www.epias.com.tr/yontem-prosedurler/)
- **Ancillary Art. 19 and 27 equations** were read as terms only. I did not check ancillary procurement timing against the D-2 change in the 2027 list.

## What is unusual about EPTR compared with a typical market data system?

### Takeaway
EPTR's distinguishing features are a single national price, plant-level forward plans, one account for all energy data, and a regulator-written list of every dataset. Its most unusual feature, public organization-level trading volumes, is the one the 2027 list appears to drop.

### Cited Findings
- **One national price.** `mcp` takes only dates, with no zone or node parameter **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json). The live feed returns a single price per hour **[L]** — [dashboard](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/day-ahead-market)
- The rulebook still carries a bidding-zone index: the KÜPST formulas use subscript `t`, "teklif bölgesi", and EPİAŞ defines MCP across "all bidding zones" **[P]** — [Decision 14907](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf), [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)
- **Congestion is visible only through balancing.** 0-coded and 1-coded instructions (r33, r34) and a congestion cost by city (r93) **[P]** — [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf). `congestion-cost` is defined as "the total congestion cost of up and down regulation instructions with code 1" **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json)
- **Plant-level forward plans.** KGÜP and EAK are published D-1 with `org_id` and `uevcb_id` filters; realized generation by source and plant; UEVM "kümülatif ve santral bazlı" **[P]** — [eptr2_api_schema.json](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/eptr2_api_schema.json), [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- **Named outage messages.** Company, plant, unit, reason and hourly loss are served with no login on the dashboard feed **[L]** — [market-message-system](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/market-message-system)
- **One account across commodities.** One TGT works across electricity, gas and reporting roots **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html), [main.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/main.py)
- The same platform carries spot and futures power, spot and futures gas, certificates, hydro, renewable support and gas transmission **[P]** — [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- **A legal catalogue.** Each dataset has a named source, a granularity and a publication time set by the regulator **[P]** — same source
- **Organization-level trading volumes, in today's list.** Row 61: "Organizasyon bazında alış ve satış yönünde saatlik toplam eşleşme miktarları". Row 77: each organization's intraday matches. Row 56: participant-level bilateral volumes "karşı taraf bilgilerine yer verilmeden" **[P]** — [Decision 10711 list](https://www.epias.com.tr/wp-content/uploads/2023/05/seffaflik-platformunda-yayimlanacak-veri-listesi.pdf)
- eptr2 builds a company activity view on these: `get_org_estimated_activity` computes positions, day trade and estimated PnL "by organization id" **[P]** — [org_activity.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/composite/org_activity.py)
- **The 2027 list reads differently.** Row 11: "eşleşen tekliflerin saatlik toplam miktarıdır". Row 17: same form. Rows 49 and 50: "toplam saatlik alış/satış miktarı". No row names organization-level volumes **[P]** — [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- **Bilateral prices are not published.** Listed rows give quantities only **[P]** — [Decision 14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- **Settlement prices can go negative on one side only.** PTF and SMF have a floor of 0 **[P]** — [time.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/time.py). Applying eq. (17) to live prices gives a positive imbalance price of −106 TL/MWh on 2026-11-01 **[L]**, by formula, not by market
- **One market rule favours acceptance.** A block or flexible order in the money cannot be rejected when there is no curtailment, while one out of the money can be accepted, with the uplift charged to the other side of the market **[P]** — [EPİAŞ PTF method](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf)
- **The model itself is published.** The objective, constraints, heuristics and repair steps are public, but solver, time limit and gap are not **[P]** — same source
- **Settlement is monthly and revisable.** Row group 52 to 57 is M+1, and GDDK is a dedicated retroactive adjustment dataset **[P]** — same source
- **A hard price cap in TL.** 0 to 4,500 TL/MWh DAM and 4,635 IDM since 2026-04-04 **[P]** — [time.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/time.py). Foreign-currency prices use the CBRT indicative buying rate **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)
- **Thin operational documentation.** No published limits, date-range rules or history table, as shown under the platform question above **[P]** — [electricity docs](https://seffaflik.epias.com.tr/electricity-service/technical/en/index.html)

### Inferences
- **Top risk for Tideseed: org-level data on 2027-01-01.** Comparing old r56, r61 and r77 with new r11, r17, r49 and r50, the organization-level wording is gone. Art. 6(4) gives EPİAŞ a reason to stop, and `org_id` on `dam-clearing`, `idm-qty`, `bi-long` and `bi-short` could lose its basis. `get_dabi_idm_data` and `get_org_estimated_activity`, a headline of v1.4.0, depend on these. This is my reading of the text. EPİAŞ has announced nothing that I found, Art. 6(2) does not obviously forbid publishing more than the list, and the endpoints may simply continue.
- **Plant-level plans look safer but less explicit.** Old r11 and r13 said "UEVÇB bazında"; new r62 and r64 drop that wording, while r65, r66 and r67 keep plant or unit language. Art. 6(4)'s exception ("piyasanın geneli için önem arz eden veriler") fits this data.
- **For the US comparison, treat these as hypotheses to test,** not claims: is a single unified login normal or rare; are unit-level plans published ahead of delivery; are company-level positions ever public. I did not research US systems.
- **The single-zone design shapes the whole data model.** With no locational price, the interesting spatial signals in Turkey are plans, instructions and congestion cost, and a US mapping has to go the other way: LMPs replace much of what KGÜP and DGP data implies here.

### Gaps
- I found no EPİAŞ statement on what happens to org-level endpoints.
- I could not test `org_id` calls, so I cannot say how they behave today beyond what the code implies.

## What changed in 2025 and 2026?

### Takeaway
2026 rewrote the rules: a new transparency regulation, a new data list effective 2027-01-01, a separate Inside Information Platform, and a new imbalance and KÜPST regime. eptr2 moved from data client to agent-ready tooling in the same period.

### Cited Findings

| Date | Change | Evidence |
|---|---|---|
| 2024-07-30, 2024-08-19 | Credentials announced, then required (background) | [S] [eptr2 0.5.3](https://pypi.org/project/eptr2/0.5.3) |
| 2025-01-01 | DUY amendment RG 32755 in force: Art. 110(3) KÜPST text with the 750 TL floor, Art. 111 group imbalance ratio. Capacity regulation amended 2025-01-03, retroactive to 2025-01-01: the 50/50 budget split | [P] [DUY PDF](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.12985.pdf), [RG 32771](https://www.resmigazete.gov.tr/eskiler/2025/01/20250103-2.htm) |
| 2025-01-21 | DUY amendment: Art. 91(2) adds a 15-minute DGP settlement period, with start barred until 2027-01-01 by Provisional Art. 40 | [P] [DUY consolidated](https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=12985&MevzuatTur=7&MevzuatTertip=5) |
| 2025-02-20 | EPİAŞ PTF method revised after a change to the DAM Usul ve Esaslar | [P] [PTF method](https://www.epias.com.tr/wp-content/uploads/2025/03/Gun-Oncesi-Elektrik-Piyasasi-PTF-Belirleme-Yontemi.pdf) |
| 2025-04-05 | DAM ceiling 3,400 TL/MWh, IDM 3,502 | [P] [time.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/time.py); [S] Decision 13423 per [ETB summary](https://etb.org.tr/public/30012/Cms/33436ad8-a7f8-1247-bae4-14fd8bdf0f47/Ekonomiye%20Dair%20%C3%96ne%20%C3%87%C4%B1kan%20D%C3%BCzenlemeler%2003-09%20Nisan%202025.pdf) |
| 2025-10-13 | Bulk endpoints in eptr2 1.2.2: `dpp-bulk`, `rt-gen-bulk`, `uevcb-list-bulk` | [P] [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md) |
| 2025-10-31 | EPİAŞ changed the TGT method; eptr2 1.2.4 marked CRITICAL. EPİAŞ's CAS REST guide was uploaded in November 2025 per its path | [P] for eptr2 [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md); [P] [cas-rest.pdf](https://www.epias.com.tr/wp-content/uploads/2025/11/cas-rest.pdf) |
| 2025-11-05 | eptr2 1.3.0: MCP server | [P] [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md) |
| 2025-12-29 | DUY amendment, RG 33122, in force 2026-01-01: new eq. (17) with V, B and the 1.05 ceiling factor, a 12-month correction window, and Art. 69/A on false EAK and DGP declarations | [P] [RG](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-1.htm) |
| 2025-12-31 | Capacity regulation amended, in force 2026-01-01: Art. 6(2)(c) and (e) repealed, Art. 5(5) non-delivery rule rewritten at 20% | [P] [Capacity regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.39153.pdf) |
| 2026-01-01 | Decision 14029 sets KÜPST coefficients. Decision 14030 sets imbalance coefficients: deficit l=0.03, k=0.06; surplus l=0.06, k=0.03; balanced both 0.03 | [P] [14029](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-18.pdf), [14030](https://www.resmigazete.gov.tr/eskiler/2025/12/20251229-19.pdf) |
| 2026-02-14 | Transparency and market abuse regulation published; in force 2026-06-01 | [P] [RG 33168](https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm) |
| 2026-04-04 | DAM ceiling 4,500 TL/MWh, IDM 4,635 | [P] [time.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/time.py); [S] [CNBC-e](https://www.cnbce.com/enerji/elektrikte-fiyat-limitleri-yeniden-belirlendi-h27796). The Board decision number is unconfirmed |
| 2026-05-24, 2026-09-06 | eptr2 typed wrappers (1.3.8), CLI and Python 3.11 floor (1.3.9) | [P] [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md) |
| 2026-06-04 | EMRA opened a package of drafts to comment until 2026-06-15: DUY, KÜPST decision, YEKDEM, ancillary, unlicensed generation, non-delivered instructions, DGP offer band. Most reappear as the October texts | [S] [Alomaliye](https://www.alomaliye.com/2026/06/04/elektrik-piyasasinda-mevzuat-degisikligi-taslaklari-goruse-acildi/) |
| 2026-10-19 | DUY amendment, RG 33405, in force on publication. DGP offers and KGÜP move from "saatlik" to "uzlaştırma dönemi" basis. Thermal ramp-based instructions from 2027-01-01 (Provisional Art. 41) | [P] [DUY amendment](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf), read through OCR |
| 2026-10-19 | Decision 14911: V = 100 TL/MWh from the next billing period. Decision 14907: new KÜPST table, replaces 14029, from the next billing period. Decision 14908: non-delivered instruction criteria. Decision 14910: non-hydro DGP offer price band of 50% | [P] [Decisions 14907 to 14913](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf) |
| 2026-07-02 | Decision 14718 revises the forecast YEKDEM cost for July to December 2026 | [S] [Lexpera](https://www.lexpera.com.tr/mevzuat/kurul-kararlari/enerji-piyasasi-duzenleme-kurulunun-02-07-2026-tarihli-ve-14718-sayili-karari-14718) |
| 2026-10-19 | Same Gazette, also in the 33405 DUY text: IDM ceiling restated as cap × (1 + min(k, l)), EDTA and EDTB moved to period-by-period, SMF excludes uninstructed cold and warm reserve offers, and Art. 67 to 78 restated from "saat" to "uzlaştırma dönemi". I did not compare each restated article with its earlier wording, so not every rule quoted from them is new. YEKDEM regulation Art. 12 and 18 amended | [P] [DUY amendment](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-2.pdf), [YEKDEM regulation](https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.18907.pdf) |
| 2026-10-20 | Decisions 14967 and 14968 published | [P] [14967](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-11.pdf), [14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf) |
| 2026-10-21 | DUY amendment, RG 33407, in force on publication: Art. 132/E(4)(c), a participant short of collateral cannot continue in bilaterals, VEP, DAM or IDM | [S, text reproduced] [Alomaliye](https://www.alomaliye.com/2026/10/21/elektrik-piyasasinda-teminat-ve-temerrut-kurali-degisti/) |
| 2026-10-30 | eptr2 1.4.0: main cost functions, `get_org_estimated_activity`, period 26_02 | [P] [CHANGELOG](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/CHANGELOG.md) |
| 2026-11-01 | V = 100 and category KÜPST apply (first billing period after publication) | [P] [Decisions 14907 to 14913](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf), [costs.py](https://github.com/Tideseed/eptr2/blob/17acad60b84bdaa09eff42156d7e5e5d62a7c72b/src/eptr2/util/costs.py) |
| 2027-01-01 | Decision 14968 in force; list grows from 141 to 151 rows; Decision 10711 repealed; consumption KÜPST categories start | [P] [14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf), [10711 list](https://www.epias.com.tr/wp-content/uploads/2023/05/seffaflik-platformunda-yayimlanacak-veri-listesi.pdf), [14907](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf) |

KÜPST table from 2026-11-01 **[P]** — [Decision 14907, Art. 2 and 3](https://www.resmigazete.gov.tr/eskiler/2026/10/20261019-9.pdf):

| Type | Tolerance | Multiplier |
|---|---:|---:|
| Wind (Rüzgar) | 0.15 | 0.05; 0.08 at 30 or more faults |
| Solar (Güneş) | 0.08 | 0.05; 0.08 at 30 or more faults |
| Generation with storage (Depolamalı) | 0.05 | 0.10 |
| Other sources (Diğer) | 0.05 | 0.05; 0.08 at 30 faults if renewable, 25 otherwise |
| Communities formed as a balancing unit (Topluluk) | Weighted by capacity (Art. 4) | 0.05 |
| Unlicensed, transmission-connected | 0.20 | 0.02, by plant |
| Unlicensed, distribution-connected | 0.25 | 0.01, by participant |
| Standalone storage (Müstakil depolama) | 0.20 | 0.02 |
| Consumption units under DUY Art. 17(2)(a) to (ç), from 2027-01-01 | 0.75 | 0.01 |
| Other consumption units, from 2027-01-01 | 0.30 | 0.01 |

- What left the list: rows for planned and unplanned plant maintenance (old r23 to r25) and distribution outages (old r1, r2). Plant and transmission outages reappear under Decision 14967. Distribution outages have no row in either list. Old r34 (constraint volumes, cost, province and time window) narrows to congestion cost by city in r93 **[P]** — [10711 list](https://www.epias.com.tr/wp-content/uploads/2023/05/seffaflik-platformunda-yayimlanacak-veri-listesi.pdf), [14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf), [14967](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-11.pdf)
- What arrived: final consumption programme (r63), installed capacity (r69), hydro electrical capacity (r70), and a storage capacity report (r101) **[P]** — [14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- RİTM wind data changes source from EİGM (old r17) to TEİAŞ at 15 minutes (r80) **[P]** — [10711 list](https://www.epias.com.tr/wp-content/uploads/2023/05/seffaflik-platformunda-yayimlanacak-veri-listesi.pdf), [14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf)
- ETS: Decision 14968 covers electricity, gas and YEK-G only; ETS data is reserved to Climate Law Art. 10(2), while the inside information list does cover ETS (items 15, 16) **[P]** — [14968](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-12.pdf), [14967](https://www.resmigazete.gov.tr/eskiler/2026/10/20261020-11.pdf), [Regulation](https://www.resmigazete.gov.tr/eskiler/2026/02/20260214-5.htm)
- As of 2026-11-01 the balancing feed is still hourly: 24 rows **[L]** — [balancing dashboard](https://seffaflik.epias.com.tr/electricity-service/v1/dashboard/balancing-power-market)

### Inferences
- **Outage data is being split in two.** Facts stay public, but they move to a participant-reported platform with thresholds. Sub-threshold events may become less visible, and `mms` may need a new source. eptr2 has no key for the new platform, because I found no endpoint for it.
- **The move to "uzlaştırma dönemi" prepares for 15-minute balancing.** DUY Art. 91(2) sets the DGP settlement period at 15 minutes, inside a 1-hour settlement period, and Provisional Art. 40 bars it before 2027-01-01. The transparency list's "DGP Uzlaştırma Dönemi" rows fit that date. The start date itself is a "not before", not a commitment.
- **Dates cluster on 2026-11-01 and 2027-01-01.** The first is already live. The second is the one that can break pipelines.

### Gaps
- The exact go-live date of 15-minute DGP settlement, beyond "not before 2027-01-01". The feed was still hourly on 2026-11-01 **[L]**.
- The EPİAŞ implementation plan for Decision 14968, including new endpoints for rows with no path today.
- The Board decision raising the cap to 4,500 on 2026-04-04, whose number stays unconfirmed. The source of the 750 floor before 2025 is also unchecked.

Resolved on this pass: the DGP period length (15 minutes, Art. 91(2)), and the source of V = 150, which is the starting value written into Art. 110(2).
