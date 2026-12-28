---
id: uzlasma-takvimi
track: uzlasma
title: "Uzlaştırma takvimi: ilk fatura, düzeltme, yeniden hesap"
minutes: 15
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "PJM Manual 29: Billing, Rev. 32"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§1.1, PDF s. 7-8 (haftalık ve aylık fatura); §1.2, PDF s. 9 (ödeme temerrüdü); §1.5, PDF s. 11 (Billing Adjustment); §2.2.1, PDF s. 15 (Load Reconciliation satırı)"
    date: "2025-05-21"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§3.4, §3.9 (load reconciliation, PDF s. 24, 29); §8.3, §9.3, PDF s. 96, 109; §12.1 (sayaç hatası), PDF s. 126; revizyonlar, PDF s. 9, 171"
    date: "2026-12-01"
  - title: "PJM Operating Agreement, Schedule 1, §3.6 Metering Reconciliation"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§3.6.1, PDF s. 417 (ayın bütün aralıkları üzerinden ağırlıklı ortalama)"
    date: "2019-12-03"
  - title: "PJM Manual 11, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.10, §2.11, PDF s. 75-77 (fiyat gözden geçirme ve yeniden hesap)"
    date: "2026-12-01"
  - title: "PJM Data Miner 2 API Guide, Version 15, 2026-02-10"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "s. 41, 44 (version_nbr, row_is_current), s. 24-25 (hrl_load_*), s. 26-27 (load_recon_bill_deter_*)"
  - title: "MISO BPM-005 Market Settlements, r29"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "§2.1.3, PDF s. 26-27 (S7, S14, S55, S105); PDF s. 50 (veri kesimi); §2.20.5, PDF s. 125-126 (süre sınırları); revizyon geçmişi, PDF s. 3"
    date: "2026-07-12"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Exhibit 9-1, PDF s. 316; §9.1, PDF s. 319 (ex-post fiyatların günlük doğrulaması)"
    date: "2026-09-30"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "Pricing Correction paketleri"
  - title: "SPP Integrated Marketplace Protocols, v121"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.5.11-12, PDF s. 242-249 (statement takvimi, resettlement, fatura); §7.2, PDF s. 329-331 (fiyat düzeltmesi); revizyon geçmişi, PDF s. 527"
    date: "2026-11-03"
  - title: "SPP Markets Public Data Guide and Samples, v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "ESTIMATED_PRICES ve LMP örnek dosyalarının başlıkları"
    date: "2026-09-17"
  - title: "SPP Market Monitoring Unit, State of the Market, Summer 2026"
    url: "https://www.spp.org/Documents/78052/SPP%20MMU%20QSOM%20Summer%202026.pdf"
    section: "PDF s. 7 (RTO West, 2026-04-01)"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§7.2, PDF s. 364-366; §7.4.1, PDF s. 371-375 (fatura ve inceleme); Att. E, 20.1-20.3, PDF s. 632-634 (fiyat düzeltmesi, 2018-05-30)"
    date: "2024-04-16"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.9A, III.2.9B, PDF s. 117-119; III.3.6-III.3.8, PDF s. 138-142"
    date: "2026-11-01"
  - title: "ISO-NE Manual M-28, Rev. 67"
    url: "https://www.iso-ne.com/static-assets/documents/100039/manual_28_revision_rev67_effective_09012026.pdf"
    section: "PDF s. 8 (fatura, beş ay sonra); §6, PDF s. 26-33 (Data Reconciliation Process)"
    date: "2026-09-01"
  - title: "ISO-NE Billing Policy"
    url: "https://www.iso-ne.com/static-assets/documents/2017/09/sect_i_ex_id.pdf"
    section: "§1.3, §2.1, §2.2, PDF s. 3-5"
    date: "2026-10-01"
  - title: "ISO-NE saatlik gerçek zaman LMP dosyaları, prelim ve final"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261001.csv"
    section: "Ekim 2026'dan on gün, okundu 2026-12-28"
  - title: "ISO-NE Internal Market Monitor, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "PDF s. 32 (day-ahead ancillary services, 2025-03-01)"
  - title: "CAISO Tariff, Section 11, Settlements and Billing"
    url: "https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf"
    section: "11.29.7.1, PDF s. 168-170 (statement takvimi, eksik sayaç); 11.29.7.3.2, 11.29.7.4, PDF s. 171-173; 11.29.10, PDF s. 189-190 (fatura)"
    date: "2026-07-22"
  - title: "CAISO Tariff, Section 35, Market Validation and Price Correction"
    url: "https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf"
    section: "35.2, 35.3, PDF s. 2-4 (fiyat düzeltme pencereleri ve istisnaları)"
    date: "2026-05-01"
  - title: "CAISO Tariff, Section 33, Extended Day-Ahead Market"
    url: "https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf"
    section: "33.35, PDF s. 96 (yeni EDAM bölgesinde day-ahead fiyat penceresi)"
    date: "2026-09-11"
  - title: "CAISO Tariff, Section 29, Energy Imbalance Market"
    url: "https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf"
    section: "29.35, PDF s. 96 (yeni EIM bölgesinde gerçek zaman fiyat penceresi)"
    date: "2026-09-11"
  - title: "FERC, order on waiver request, ER27-230"
    url: "https://www.caiso.com/documents/nov-20-2026-order-granting-waiver-request-edam-settlement-dispute-deadlines-er27-230.pdf"
    section: "Mayıs, Haziran ve Temmuz 2026 günlerinin T+70B itiraz süresi, 2026-12-24'e kadar"
    date: "2026-11-20"
  - title: "BPA Energy Imbalance Market Business Practice, Version 5 (CAISO itiraz süreleri, BPA tarafından)"
    url: "https://www.bpa.gov/-/media/Aep/transmission/business-practices/tbp/eim-bp.pdf"
    section: "H.4, PDF s. 19-20 (T+31B, T+92B, T+256B, T+468B)"
    date: "2023-05-30"
  - title: "BPA EIM Workshop, March 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf"
    section: "s. 26-27 (T+7B sayaç gönderimi)"
    date: "2022-03-31"
  - title: "SPP Markets+ Protocols v1.0"
    url: "https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf"
    section: "§4.5.13, PDF s. 504-506 (S7, S53, S120, R-statement)"
    date: "2025-01-31"
  - title: "SPP Markets+"
    url: "https://www.spp.org/western-services/marketsplus/"
    section: "Hedeflenen başlangıç, Ekim 2027; okundu 2026-12-28"
  - title: "ERCOT Nodal Protocols, Section 9, Settlement and Billing"
    url: "https://www.ercot.com/files/docs/2023/06/01/09-120126_Nodal.docx"
    section: "9.2.4, s. 9-5 (day-ahead statement); 9.5.4, 9.5.5, 9.5.8, s. 9-15 ile 9-18 (initial, final, true-up); 9.6, 9.7, s. 9-19 ve 9-20 (fatura ve ödeme)"
    date: "2026-12-01"
  - title: "ERCOT Nodal Protocols, Section 4, Day-Ahead Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "4.5.2(5)-(6), s. 4-92, 4-93 (day-ahead fiyatının kesinleşmesi)"
    date: "2026-12-01"
  - title: "ERCOT Nodal Protocols, Section 6, Adjustment Period and Real-Time Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "6.3(5)-(7), bölüm s. 6-3'ten (gerçek zaman fiyatının kesinleşmesi)"
    date: "2026-12-01"
  - title: "ERCOT Public API Specification"
    url: "https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json"
    section: "NP4-196-M, NP4-197-M düzeltme ürünleri"
  - title: "gridstatus istemci kaynak kodu (ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus"
    section: "ercot.py, miso_api.py, caiso/caiso.py: düzeltme ve sürüm alanları"
  - title: "Grid Status LMP dataset overview (ikincil kaynak)"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "ERCOT düzeltme verileri"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 30 (RTC, 2025-12-05, ORDC adder)"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf"
    section: "PDF s. 7 (dispatch takibi kuralı, 2027'nin ilk yarısı)"
  - title: "BPA BP-26E Final Record of Decision"
    url: "https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-bp-26e-rod.pdf"
    section: "§1.2.1, PDF s. 13 (EDAM, 2026-05-01)"
    date: "2026-11-10"
  - title: "RTO Insider, PGE EDAM entry (basın)"
    url: "https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities"
    section: "2026-10-01 PGE girişi"
    date: "2026-10-01"
quiz:
  - q: "Bir MISO üreticisinin bir saatlik sayacı S7 ve S14'te 200 MWh, S55'te 205 MWh, S105'te 203.5 MWh. RT LMP bütün sürümlerde 30 $/MWh. Day-ahead pozisyonu yok. S105 statement'ı hangi tutarı ekler?"
    choices: ["-$45.00", "$105.00", "$6,105.00"]
    answer: 0
    why: "Her sürüm tutarı baştan hesaplar, ama yalnız önceki sürümle farkı gösterir. S55 tutarı 205 × 30 = $6,150, S105 tutarı 203.5 × 30 = $6,105. Fark -$45.00. $105.00 cevabı S105'i S7 ile kıyaslar, oysa S55 farkı zaten ödenmiştir. $6,105.00 sürümün tam tutarıdır. Onu yeniden faturalamak aynı parayı iki kez saymak olur."
  - q: "Üretici day-ahead'de 300 MWh'ı 45 $/MWh'tan sattı. RT LMP 60 $/MWh. Sayaç S7'de 290, S55'te 294 MWh. Fiyatlar değişmedi. S55 farkı kaçtır?"
    choices: ["$180.00", "$240.00", "$13,140.00"]
    answer: 1
    why: "DA satırı sayaca bağlı değildir, bu yüzden iki sürümde aynıdır ve farkta sadeleşir. Kalan (294 - 290) × 60 = $240.00. Sayaç düzeltmesi her zaman RT fiyatıyla döner. $180.00 cevabı farka DA fiyatını koyar. $13,140.00 ise S55'in tam tutarıdır: 300 × 45 + (294 - 300) × 60."
  - q: "PJM'de bir sayaç hatası düzeltmesinde tie tarafı +5 MWh, üretim tarafı -3 MWh. Aylık yük ağırlıklı RT LMP 44.00, üretimin pnode'undaki aylık üretim ağırlıklı RT LMP 36.50 $/MWh. Hatalı saatin LMP'si 52.00 $/MWh. Meter Correction Charge kaçtır?"
    choices: ["$104.00", "$110.50", "$329.50"]
    answer: 1
    why: "5 × 44.00 - 3 × 36.50 = 220.00 - 109.50 = $110.50. PJM bu düzeltmede saatin fiyatını kullanmaz, aylık ağırlıklı ortalamayı kullanır. $104.00 cevabı net 2 MWh'ı saatin 52.00 fiyatıyla çarpar. $329.50 cevabı üretim düzeltmesinin işaretini kaybeder."
  - q: "ERCOT'ta işletme günü Pazartesi 2026-08-03. Bu günün gerçek zaman Initial Statement'ı ne zaman çıkar?"
    choices: ["Çarşamba 2026-08-05", "Cumartesi 2026-08-08", "Pazartesi 2026-08-10"]
    answer: 2
    why: "Kural, işletme gününden sonraki beşinci gündür. O gün iş günü değilse izleyen iş günü geçerlidir. 5. gün Cumartesi 08-08'dir, bu yüzden statement Pazartesi 08-10'da çıkar. 08-05 ikinci iş günüdür, o gün day-ahead statement'ı çıkar. 08-08 cevabı beş günü sayar ama iş günü kuralını atlar."
  - q: "PJM'de işletme günü Perşembe 2026-07-09. Bu günün ilk haftalık faturası ne zaman çıkar?"
    choices: ["Salı 2026-07-14", "Salı 2026-07-21", "Beşinci iş günü, 2026-08-07"]
    answer: 1
    why: "Salı faturası önceki Çarşamba'ya kadar olan günleri kapsar. 2026-07-14 faturası 07-08'de durur, yani Perşembe 07-09 dışarıda kalır. Gün 2026-07-21 faturasına girer ve ödeme Cuma 07-24 öğlen, EPT saatiyle dolar. 2026-08-07, Temmuz'un aylık faturası için son gündür. O fatura haftalıkların son düzeltmesidir, ilk nakit değildir."
---

ABD'de bir işletme gününün (operating day) parası tek seferde kesinleşmez. ISO önce tahmini veri ve ön sayaçla hesaplar, haftalar içinde parayı döndürür, sonra aylarca düzeltir. Bir üretici için "Temmuz gelirim" sorusunun tek cevabı yoktur. Cevap hangi statement (hesap özeti) sürümüne baktığına bağlıdır. Bu yüzden takvim bir muhasebe ayrıntısı değildir. Nakit akışını, teminat riskini ve bir veri hattının neyi saklaması gerektiğini o belirler.

## Nasıl çalışır

**Üç aile var.** MISO, SPP ve ERCOT işletme gününden sayılan sabit bir takvim kullanır: MISO S7, S14, S55 ve S105, SPP S7, S53 ve S120, ERCOT gerçek zaman piyasasında 5., 55. ve 180. gün. S'den sonraki sayı, işletme gününden kaç gün sonra olduğunu söyler. ERCOT'un day-ahead piyasasında tek statement vardır, ikinci iş gününde çıkar. PJM, NYISO ve ISO-NE haftalık ve aylık faturalar, sonra load reconciliation (yükün sayaca göre düzeltilmesi), sayaç düzeltmesi veya iki ila beş aylık inceleme penceresiyle kapatır. CAISO üçüncü ailedir. T+9B'den T+24M'ye kadar iş günü sayar. Ay etiketleri yalnız addır: T+11M, 234 iş günüdür.

**Sürüm baştan hesaplanır, fark faturalanır.** Her sürüm ücret kalemlerini yeni veriyle yeniden hesaplar. MISO'da her statement tam bir yeniden hesaptır ve artış olarak görünür. SPP'de S53 ve S120 önceki statement üzerindeki "net changes" değerini yansıtır. ERCOT'un Final ve True-Up statement'ları da yalnız farkı gösterir. Yani S55'te bütün tutar yeniden ödenmez, yalnız farkı ödenir.

**Statement ile fatura aynı şey değildir.** Statement bir işletme gününün hesabıdır. Fatura (invoice) ödenecek paradır. SPP günlük uzlaştırır ve haftalık, Perşembe günü faturalar. MISO faturaları 2011-10-01'den beri S7'ye dayanır. CAISO her Çarşamba faturalar. ERCOT faturayı statement'larla aynı iş günü keser ve tek fatura hem day-ahead'i hem gerçek zamanı kapsar.

**Yeniden hesabı çoğunlukla sayaç tetikler.** MISO'da S55 ve S105 esas olarak yeni sayaç verisi alır. S105 son olağan sürümdür. SPP sayaç verisini S7 için 4. gün öğlene, S53 için 48. güne, S120 için 110. güne kadar ister. ERCOT, yeterli interval sayaç verisi gelene kadar True-Up'ı bekletir, ama 365. günü geçemez.

**Fiyat ayrı bir katmandır.** Statement sayacı düzeltirken fiyat da değişebilir. ISO'lar ön fiyatı yayımlar, doğrular, gerekirse düzeltir. Hatalı fiyat için sıkı ve kısa pencereler vardır. Pencere geçince SPP, NYISO ve ISO-NE'de düzeltme FERC'e gider. ERCOT'ta ERCOT Board'a gider.

**Yeniden uzlaştırmanın dar kapıları vardır.** SPP'de resettlement (takvim bittikten sonra yeniden uzlaştırma) yalnız yazılım veya veri hatası, kabul edilen itiraz (dispute) veya mahkeme ve FERC kararıyla açılır. Bu statement'lar güne göre adlanır: R200, işletme gününden 200 gün sonrasıdır. ISO-NE'de çizelge veya dispatch'i etkileyen yazılım ve operatör kararları "not subject to retroactive correction and resettlement" kapsamındadır.

**Hızlı nakit teminat ister.** ABD modeli erken öder ve sonra düzeltir. Bu çıkarımdır: tutar S105 veya S120'ye kadar değişebildiği için bu riski teminat taşır. PJM'de bir katılımcı temerrüde düşerse net satıcılara oransal az ödeme yapılabilir. Takvim bu yüzden kredi riskinin de takvimidir.

## Hesap

::: formul
$$\text{Incremental}_{v}=\text{Amount}_{v}-\text{Amount}_{v-1},\qquad\text{Amount}_{v}=f(\text{meter data}_{v},\ \text{prices},\ \text{bids})$$

$$\sum_{k=1}^{v}\text{Incremental}_{k}=\text{Amount}_{v},\qquad\text{Amount}_{0}=0$$

$$\text{Amount}_{v}=q^{DA}\lambda^{DA}+\bigl(q^{RT}_{v}-q^{DA}\bigr)\lambda^{RT}_{v}$$

$$\text{Meter Correction Charge}=\text{Tie Correction MWh}\times\bar{\lambda}^{\text{load-weighted}}+\text{Gen Correction MWh}\times\bar{\lambda}^{\text{gen-weighted}}$$

$$R^{E}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{E,RT}_h,\quad R^{C}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{C,RT}_h,\quad R^{L}_{h}=\frac{\Delta kWh_h}{1000}(1-\phi_h)\,\pi^{L,RT}_h$$

$$\text{Paid}_{s}=\text{Due}_{s}\times\frac{\text{Recovered}}{\text{Due}_{\text{total}}}$$
:::

Birinci satır bütün takvimin kuralıdır. İkinci satır ondan çıkar: farkların toplamı son sürümün tutarına eşittir. Üçüncü satır iki aşamalı uzlaştırmanın sade halidir, bir saat ve tek fiyatla yazılmıştır. Fiyat değişmediyse $\text{Incremental}_{v}=(q^{RT}_{v}-q^{RT}_{v-1})\lambda^{RT}$ olur, çünkü DA satırı sadeleşir. Dördüncü satır PJM sayaç hatası düzeltmesidir. Beşinci satır PJM load reconciliation hesabıdır. Altıncı satır PJM'in temerrütte net satıcılara oransal ödemesidir.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $v$ | Sürüm: S7, S14, S55, S105 gibi | sıra | MISO BPM-005 §2 |
| $\text{Amount}_{v}$ | $v$ sürümünde o işletme günü için hesaplanan tutar | \$ | MISO BPM-005 §2 |
| $\text{Incremental}_{v}$ | O sürümün eklediği fark | \$ | MISO BPM-005 §2 |
| $q^{DA}$ | Day-ahead temizlenen miktar | MWh | PJM M28 §3.8 |
| $q^{RT}_{v}$ | $v$ sürümünde kullanılan RT sayaç miktarı | MWh | MISO BPM-005 §2 |
| $\lambda^{DA},\lambda^{RT}_{v}$ | DA LMP ve $v$ sürümünde geçerli RT LMP | \$/MWh | PJM M28 §3.8 |
| Tie Correction MWh | Tie hattı sayaç hatasının düzeltmesi | MWh | PJM M28 §12.1 |
| Gen Correction MWh | Üretim sayaç hatasının düzeltmesi | MWh | PJM M28 §12.1 |
| $\bar{\lambda}^{\text{load-weighted}}$ | Aylık yük ağırlıklı RT LMP, RTO geneli | \$/MWh | PJM M28 §12.1; OA Schedule 1 §3.6.1 |
| $\bar{\lambda}^{\text{gen-weighted}}$ | Aylık üretim ağırlıklı RT LMP, pnode'a özel | \$/MWh | PJM M28 §12.1; OA Schedule 1 §3.6.1 |
| $\Delta kWh_h$ | InSchedule (yük sorumluluğu sistemi) ile sayaç arasındaki fark | kWh | PJM M28 §3.9 |
| $\phi_h$ | EDC (electric distribution company) kayıp faktörü: toplam iletim kaybı bölü kayıp dahil toplam yük | boyutsuz | PJM M28 §3.4 |
| $\pi^{E,RT}_h$ | Saatlik RT System Energy Price | \$/MWh | PJM M28 §3.9 |
| $\pi^{C,RT}_h,\pi^{L,RT}_h$ | Sözleşmenin aggregate sink bus'ındaki RT tıkanıklık ve kayıp fiyatı. Residual metered load aggregate ayrıca düzeltilmiş bir dağıtım oranı taşır, burada yoktur | \$/MWh | PJM M28 §8.3, §9.3 |
| $\text{Due}_{s}$, $\text{Paid}_{s}$ | Net satıcı $s$ için ödenecek ve ödenen tutar | \$ | PJM M29 §1.2 |
| $\text{Recovered}$, $\text{Due}_{\text{total}}$ | Tahsil edilen ve ödenmesi gereken toplam | \$ | PJM M29 §1.2 |

MISO ve SPP yükü de aynı statement içinde düzeltir: S55, S105 veya S120 bütün hesabı yeniden koşar. PJM ayrı bir fatura satırı kullanır. Bu satır sayaç farkını o saatin RT fiyatlarıyla fiyatlar. Aynı iki aylık gecikme, operating reserve ve regulation gibi load ratio ile paylaşılan satırlar için de geçerlidir. PJM sayaç hatası ise o saatin LMP'sine hiç dönmez, aylık ortalama kullanır. Yukarıdaki formül tie hatlarını ve üreticileri kapsar. Dynamic schedule ve pseudo-tie ihracatı başka ortalama fiyatlar kullanır (M28 §12.1).

Takvimler ISO'ya göre şöyle ayrılır. Tablo 2026-12-28 durumunu gösterir.

| ISO | Sayaç verisi | İlk para | Sonraki sürümler | Son sınır |
|---|---|---|---|---|
| PJM | InSchedule ve Power Meter günlük. Sayaç hatası düzeltmesi izleyen ayın son iş gününe kadar | Her Salı haftalık fatura: ay başından önceki Çarşamba'ya kadar. Ödeme üç gün sonra öğlen, EPT | Aylık fatura beşinci iş gününe kadar, haftalıkların "final true up" hesabı. Load reconciliation iki ay gecikmeli: Ocak verisi 31 Mart'a kadar | Sayaç hatası, ölçümden "more than two years" sonra bulunursa kabul edilmez. Billing adjustment ilk faturadan itibaren iki yıl |
| MISO | Her koşu bir gün önce öğlene (EST) kadar gelen veriyi alır. Kesin sayaç verisi S105'ten önce | S7'ye dayalı fatura, 2011-10-01'den beri | S7, S14, S55, S105, her biri tam yeniden hesap | 120 takvim günü itiraz sınırı, bir yıl resettlement sınırı. Süren hatalarda 12 aylık etki, günlük brüt piyasa faaliyetinin %0.5'iyle ölçülür |
| SPP | S7 için 4. gün öğlen (hafta sonuysa önceki Cuma), S53 için 48. gün, S120 için 110. gün | Haftalık fatura, Perşembe 08:00 CPT'ye kadar. SPP'ye ödeme izleyen Çarşamba 17:00 CPT'ye kadar, SPP'nin ödemesi ikinci Cuma | S7 "preliminary", S53, S120 "final". Sonra R-statement. Statement günün sonunda veya izleyen iş gününde çıkar | Resettlement 330. günde durur, Tariff'in 365 günlük sınırından önce itiraz süresi kalır |
| NYISO | Üretici, tie ve alt bölge sayaçları ilk faturadan 55 gün artı 5 gün incelenir. LSE (load-serving entity, yük tedarikçisi) bara verisi 70. güne kadar, 75. günde yayım | Haftalık fatura Çarşamba dolayında, aylık fatura 5 iş günü içinde | 90. güne kadar advisory settlement (bilgi amaçlı hesap), 120. gün dolayında düzeltilmiş fatura. Kesin LSE verisi 130. gün, yayım 135. gün, artı 10 ve 5 gün | İlk faturadan beş ay inceleme, sonra "finalized". İtiraz edilen fatura daha geç kapanır: iki aya, olağanüstü hallerde altı aya kadar değerlendirme, sonra Close-Out Settlement |
| ISO-NE | Correction Limit: ayın son işletme gününden 101 gün. Düzeltilen sayaç enerji, NCPC, regülasyon, rezerv, ARR ve FCM hesabını yeniden yapar | Saatlik kalemler haftada iki kez (Pazartesi ve Çarşamba), saatlik olmayanlar aylık | Data Reconciliation Process, işletme ayından beş ay sonra faturalanır. Sonra Requested Billing Adjustment. Resettlement, 9'undan sonraki ilk Pazartesi çıkan aylık statement'ta görünür | Correction Limit'ten sonra sayaç hatası yalnız zamanında bildirilip çözülemediyse ya da varlık başına bir ayda en az 1,000 MWh ise yeniden açılır (III.3.7(f)) |
| ERCOT | True-Up için BUSIDRRQ profilli ESI ID'lerin (sayaç noktası) %99'unda, en az 20 tanesi olan her sayaç okuma kurumunda da %90'ında interval verisi gerekir | Day-ahead statement ve faturası ikinci iş günü. ERCOT'a ödeme, faturadan sonraki ikinci banka iş günü 17:00'ye kadar; ERCOT'un ödemesi izleyen banka iş günü 17:00'ye kadar | Gerçek zaman: Initial 5. gün, Final 55. gün, True-Up 180. gün. O gün iş günü değilse izleyen iş günü | Sayaç verisi gecikirse True-Up bekler, en geç 365. güne kadar. İtiraz süreleri okunmadı |
| CAISO | Gönderim T+7B'ye kadar (BPA, 2022). T+9B'de eksik olan doldurulur: üretimde beklenen enerji, yükte programlanan talep | İlk statement T+9B'de. Fatura her Çarşamba, vade dört iş günü sonra | T+70B her zaman. T+11M, T+21M ve T+24M (234, 446 ve 512 iş günü) gerekirse | T+24M'den sonra yeni statement'ı yalnız Governing Board veya FERC isteyebilir. İtiraz, statement'a göre T+31B, T+92B, T+256B ve T+468B'de kapanır (BPA, 2023) |

MISO, SPP, NYISO, ISO-NE ve ERCOT yaklaşık bir yıl içinde kapanır. PJM'in sınırları iki yıldır, CAISO ise T+24M'ye kadar yeniden hesaplayabilir. T+nB, işletme gününden n iş günü sonrasıdır. CAISO açık olduğu her günü sayar, bazı federal tatiller de buna girer. Eski takvimi, T+3B'den T+36M'ye, yalnız 2018 ile 2020 arasındaki işlem günleri için geçerlidir. ERCOT'ta gün, kural iş günü demiyorsa takvim günüdür.

Fiyat düzeltme kuralları da ayrıdır.

| ISO | Ön fiyattan kesine | Düzeltme kapısı |
|---|---|---|
| PJM | Beş dakikalık LMP'ler ve yan hizmet fiyatları (MCP) uzlaştırmadan önce gözden geçirilir (M11 §2.10-2.11) | Veri girişi, program ve kayıt hataları. Kısıt kaydı dört LPC (Locational Pricing Calculator) aralığından az gecikirse yeniden hesap yok, dört ve üzeriyse var |
| MISO | Aralık ex-post fiyatları günlük doğrulama bitene kadar önceldir (BPM-002 §9.1). Kesin saatlik fiyatın son saati, işletme gününden beş iş günü sonra 17:00'dir | Son halden sonraki düzeltmeler Market Reports'ta adlı paketlerle çıkar, örneğin "July 15 2026 Pricing Correction" |
| SPP | Düzeltme gerektirebilecek hataları SPP işaretler, kamuya açık fiyat dosyalarında sürüm alanı yoktur | Yalnız yazılım veya veri hatası ve "significant" etki. Bildirim işletme gününden beş iş günü sonra 17:00'yi geçerse SPP FERC onayı ister. DA düzeltmesi özgün commitment'ı korur |
| NYISO | Fiyat, saklı tutulmadıkça doğru sayılır | RT için bildirim işletme gününü izleyen takvim günü 17:00'ye kadar, DA için işletme günü başlamadan önce. Düzeltme DA'da 2, RT'de 4 iş günü içinde. Sonrası yalnız FERC veya mahkeme |
| ISO-NE | RT fiyatı provisional yayımlanır. Kesin hal "shall not exceed five business days" (III.2.9A) | Sınır aşılırsa acil FERC başvurusu. DA sonucu yayımlanınca kesindir, işletme günü 00:01'den önce bildirim yoksa. Düzeltilmiş sonuç 3 iş günü içinde çıkar, yoksa ilk sonuç geçerli kalır (III.2.9B) |
| ERCOT | Fiyat, işletme gününden sonraki ikinci iş günü kesinleşir: day-ahead 10:00'da, gerçek zaman 16:00'da (4.5.2(6), 6.3(7)) | Ondan önce düzeltme için eşik vardır: node'da \$0.05/MWh'tan, load zone veya hub'da \$0.02/MWh'tan büyük değişim, day-ahead'de 10'dan, gerçek zamanda 50'den çok değişen fiyat ya da gerçek zamanda \$500'dan büyük etki. Ondan sonra ERCOT fiyatı kendi başına değiştiremez. İşletme gününden sonraki 30 gün içinde piyasaya bildirir, kararı ERCOT Board verir. Düzeltme ayrı raporla çıkar: NP4-196-M (DAM), NP4-197-M (RTM) |
| CAISO | Day-ahead fiyatı işlem gününden sonraki üçüncü iş gününün sonuna, gerçek zaman fiyatı beşinci iş gününün sonuna kadar düzeltilebilir (Section 35.2). Yeni bölgede pencere 10 iş günüdür: day-ahead için EDAM girişinden sonra en çok 180 gün, gerçek zaman için EIM girişinden sonra en çok 90 gün | Ondan sonra yalnız FERC isterse ya da CAISO bir işleme veya yayın hatasını pencere içinde kayda geçirmişse. O zaman sınır 20 iş günüdür, bir EDAM veya EIM bölgesi piyasadan ayrılmışsa 30 (35.3) |

PacifiCorp'un 180 günü en geç 2026-10-28'de bitti. PGE EDAM'a 2026-10-01'de katıldı, bu yüzden uzun day-ahead penceresi 2027-03-30'a kadar sürebilir. Tarife bunun bütün day-ahead fiyatlarını mı yoksa yalnız yeni bölgenin fiyatlarını mı kapsadığını söylemez.

ISO-NE'nin saatlik RT dosyalarında Ekim 2026'dan on günü karşılaştırdık, ayın 1'inden 28'ine kadar her üç günde bir. Ne Hub'da ne başka bir lokasyonda hiçbir fiyat ön halden kesin hale değişmedi. On kesin dosyanın onu da izleyen iş günü üretildi. 1 Ekim'in ön dosyasında ilk saat eksikti, kesin dosyada vardı. Bu kısa bir örneklemdir, kural değildir.

Takvimin ve hesapladığı kalemlerin yakın tarihli değişiklikleri:

| Tarih | ISO | Değişiklik | Durum |
|---|---|---|---|
| 2024-12-16 ve 2025-07-19 | MISO | BPM-005 r27: ER25-117-000 ile resettlement süre sınırı. r28: ER25-1729-000 ile sayaç verisi | Yürürlükte |
| 2025-03 | ISO-NE | Day-ahead rezerv piyasaları, NCPC gelirine yeni terim | Yürürlükte |
| 2025-12-05 | ERCOT | RTC+B başladı, ORDC adder bitti | Yürürlükte |
| 2026-03-01 | PJM | M28 Rev. 104: çevrimdışı temizlenen birimlerde Secondary Reserve fırsat maliyeti \$0 | Yürürlükte |
| 2026-04-01 | SPP | RTO West: fiyat ve uplift'te ayrı East ve West Balancing Authority Area | Yeni |
| 2026-05-01 | CAISO | EDAM PacifiCorp ile başladı, PGE 2026-10-01'de katıldı | Yeni |
| 2026-07-17 | SPP | Protocols v119: formülleri tutan belgenin adı artık Settlements Calculation Guide | Yeni |
| 2026-11-01 | ISO-NE | Section III güncel metni yürürlükte, ER26-105-000 | Yeni |
| 2026-12-01 | PJM | M28 Rev. 105: regulation up ve regulation down için ayrı krediler, ER24-1772 | Yeni |
| 2026-12-24 | CAISO | Mayıs, Haziran ve Temmuz 2026 günlerinin T+70B statement'ına itiraz için son gün. FERC olağan 22 iş gününü bu aylar için uzattı (ER26-3104, ER27-230) | Bitti |
| 2027 ilk yarı, beklenen | PJM | FERC'in 2025-12-05'te onayladığı uplift için dispatch izleme testi | Onaylı, uygulanmadı |
| 2027-10, hedef | Markets+ | S7, S53, S120, 330 güne kadar R-statement | Henüz çalışmıyor |

::: dikkat
"Final" kelimesinin tek anlamı yoktur. MISO'nun iki fiyat dosyası ve dört statement'ı vardır. `rt_lmp_final` kesin fiyattır, S105 kesin para hesabıdır, ikisi ayrı şeydir. Üstelik sonradan çıkan bir Pricing Correction paketi doğru değerleri tutarken günlük `rt_lmp_final` dosyası ilk haliyle kalabilir. Eski dosyanın üzerine yazılıp yazılmadığı doğrulanamadı. Bu yüzden kamu verisinden kurulan gelir iyi bir yaklaşıktır, statement tutarı değildir.
:::

::: dikkat
İlk statement'taki sapma gerçek sapma olmayabilir. T+9B'de sayaç eksikse CAISO üretim için total expected energy değerini kullanır (tarife 11.29.7.1.1). Yük için programlanan talebi alır, gerçek sistem talebi programı %15'ten fazla aşarsa bunu %15 artırır. İlk statement bu yüzden çok az uninstructed imbalance (talimat dışı sapma) gösterebilir veya hiç göstermeyebilir. Gerçek fark T+70B'de gelir.
:::

## Örnek

::: ornek
**Temsilî örnek.** Tutarlar gerçek bir statement değildir. Tarihler kuralların 2026-07-08 Çarşamba işletme gününe uygulanmasıdır. Sadelik için tek saat ve saat boyunca tek fiyat alınmıştır. Hesap Python ile çalıştırıldı.

**1. MISO sürümleri, day-ahead pozisyonu yok.** 100 MW'lık bir üreticinin bir saati, RT LMP \$40.00.

| Statement | Sayaç MWh | Tutar | Fark |
|---|---:|---:|---:|
| S7 | 96.0 | \$3,840.00 | \$3,840.00 |
| S14 | 96.0 | \$3,840.00 | \$0.00 |
| S55 | 99.0 | \$3,960.00 | \$120.00 |
| S105 | 98.5 | \$3,940.00 | **-\$20.00** |

Farkların toplamı \$3,940.00'dır, yani S105 tutarı. Üretici S55'te \$120.00 alır, S105'te \$20.00 geri verir.

**2. Aynı saat, day-ahead'de 100 MWh \$38.00'dan satılmış.** DA satırı her sürümde \$3,800.00 kalır.

| Statement | Sayaç MWh | DA | Balancing | Tutar | Fark |
|---|---:|---:|---:|---:|---:|
| S7 | 96.0 | \$3,800.00 | -\$160.00 | \$3,640.00 | \$3,640.00 |
| S14 | 96.0 | \$3,800.00 | -\$160.00 | \$3,640.00 | \$0.00 |
| S55 | 99.0 | \$3,800.00 | -\$40.00 | \$3,760.00 | \$120.00 |
| S105 | 98.5 | \$3,800.00 | -\$60.00 | \$3,740.00 | -\$20.00 |

Tutarlar değişti, S14'ten sonraki farklar değişmedi. Toplam \$3,740.00'dır. Sayaç düzeltmesi RT fiyatıyla döner.

**3. Fiyat da düzelirse.** S55'te sayaç 99.0 MWh olurken RT LMP \$41.00'a düzelsin. Tutar 3,800.00 + (99 - 100) × 41.00 = \$3,759.00. Fark \$119.00 olur: sayaçtan +\$120.00, fiyattan -\$1.00. Üretici 1 MWh kısa olduğu için yüksek fiyat onu az da olsa üzer.

**4. Takvim, işletme günü 2026-07-08.**

| ISO | Olay | Tarih |
|---|---|---|
| PJM | Haftalık fatura, önceki Çarşamba'ya kadar | Salı 2026-07-14 |
| PJM | Ödeme | Cuma 2026-07-17, öğlen EPT |
| PJM | Temmuz aylık faturası için son gün | Cuma 2026-08-07 |
| PJM | Temmuz sayaç hatası düzeltmesi için son gün | Pazartesi 2026-08-31 |
| PJM | Temmuz load reconciliation verisi için son gün | Çarşamba 2026-09-30 |
| MISO | S7, S14, S55, S105 | 07-15, 07-22, 09-01, 10-21 |
| SPP | S7 sayacı: 4. gün Pazar, bu yüzden önceki Cuma öğlen | Cuma 2026-07-10 |
| SPP | S7 | Çarşamba 2026-07-15 |
| SPP | S53 sayacı, 48. gün | Salı 2026-08-25 |
| SPP | S53: 53. gün Pazar, bu yüzden izleyen iş günü | Pazartesi 2026-08-31 |
| SPP | S120 sayacı, 110. gün | Pazartesi 2026-10-26 |
| SPP | S120 | Perşembe 2026-11-05 |
| SPP | Son resettlement, 330. gün | Perşembe 2027-06-03 |
| SPP | Tariff sınırı, 365. gün | Perşembe 2027-07-08 |
| ISO-NE | Temmuz için Correction Limit: 07-31 artı 101 gün | Pazartesi 2026-11-09 |
| ERCOT | Day-ahead statement ve fatura, ikinci iş günü. İki fiyat da o gün kesinleşir | Cuma 2026-07-10 |
| ERCOT | Gerçek zaman Initial, 5. gün | Pazartesi 2026-07-13 |
| ERCOT | Day-ahead faturasında ERCOT'a ödeme, sonra ERCOT'un ödemesi | Salı 2026-07-14, Çarşamba 2026-07-15 |
| ERCOT | Gerçek zaman Final, 55. gün | Salı 2026-09-01 |
| ERCOT | Gerçek zaman True-Up, 180. gün | Pazartesi 2027-01-04 |
| ERCOT | Sayaç verisi gecikirse en geç True-Up, 365. gün | Perşembe 2027-07-08 |
| CAISO | İlk statement, T+9B | Salı 2026-07-21 |
| CAISO | T+70B, CAISO'nun hangi federal tatillerde çalıştığına göre | 2026-10-14 ile 2026-10-16 arası |

Aynı gün ERCOT'un day-ahead piyasasında iki günde, PJM'de altı günde faturaya girer, MISO'da yedi günde S7'ye ulaşır. Son olağan MISO sürümü ise 105 gün sonradır.

**5. PJM sayaç düzeltmesi.** Tie tarafı +12 MWh, aylık yük ağırlıklı fiyat \$41.20. Üretim tarafı -4 MWh, aylık üretim ağırlıklı fiyat \$38.75.

$$12\times 41.20+(-4)\times 38.75=494.40-155.00=339.40$$

Sonuç \$339.40. Üretim düzeltmesi hatalı saatin LMP'si \$72.00 ile fiyatlansaydı -\$288.00 olurdu. Kural -\$155.00 verir. Aradaki \$133.00, aylık ortalama kullanmanın sonucudur.

**6. PJM load reconciliation.** Fark 2,000 kWh, $\phi=0.02$, enerji \$48.00, tıkanıklık \$6.00, kayıp \$1.50. Düzeltilmiş miktar 2,000 / 1000 × 0.98 = 1.96 MWh.

| Satır | Hesap | Tutar |
|---|---|---:|
| Enerji | 1.96 × 48.00 | \$94.08 |
| Tıkanıklık | 1.96 × 6.00 | \$11.76 |
| Kayıp | 1.96 × 1.50 | \$2.94 |
| Toplam | | \$108.78 |

**7. PJM temerrüdünde oransal ödeme.** Tahsilat alacağın %97'si olsun: \$10,000,000 borca karşı \$9,700,000. \$250,000 alacaklı net satıcıya 250,000 × 0.97 = \$242,500 ödenir, \$7,500 eksik kalır. Kalan temerrüt tutarı Default Allocation Assessment ile dağıtılır.
:::

## Veride nerede görürsün

::: veri
**Para tarafı özeldir.** Statement sürümleri yalnız katılımcıya görünür. SPP statement'ı türü (S7, S53, S120, `R<ddd>`), sürümü ve tekil kimliği taşır. PJM faturasında Load Reconciliation ayrı satırdır, Billing Adjustment "ADJ" sütununda "A" ile işaretlenir ve özgün tutardan netlenir. Kamuya açık iki iz buna yaklaşır. PJM load reconciliation oranlarını bölge bazında `load_recon_bill_deter_daily` ve `load_recon_bill_deter_hrly` ile yayımlar. ERCOT için gridstatus'ta `get_hourly_load_post_settlements` çağrısı vardır.

**Fiyat tarafı kamuya açıktır.**

| Sistem | Ürün | Alan |
|---|---|---|
| PJM Data Miner 2 | `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps` | `version_nbr`, `row_is_current`. Doğrulanmamış feed'de ikisi de yoktur |
| PJM Data Miner 2 | `hrl_load_prelim`, `hrl_load_estimated`, `hrl_load_metered` | `is_verified`, yalnız `hrl_load_metered` içinde |
| MISO | `{date}_rt_lmp_prelim.csv`, `{date}_rt_lmp_final.csv` | Dosya adındaki durum. Keyed API'de `preliminaryFinal` |
| MISO | Market Reports | Pricing Correction paketleri |
| ISO-NE | `lmp_rt_prelim_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv` | Dosya adındaki durum |
| ERCOT | NP4-196-M, NP4-197-M | `SPPOriginal`, `SPPCorrected`, `PriceCorrectionTime`. LMP varyantında `LMPOriginal`, `LMPCorrected` |
| CAISO OASIS | `PRC_CORR_GRP` | `TRADE_DATE`, `CORRECTION_METHOD`, `CORRECTION_REASON`, `REPORT_GENERATED` |
| SPP | `ESTIMATED_PRICES_YYYYMM.csv` | Tahmini fiyatlı aralıklar, BAA bazında. v36 veri rehberinin örnek dosyalarında sürüm alanı yok |

2026-12-28'de canlı deneme: MISO'nun 2026-12-26 için prelim dosyası vardı, final dosyası 404 döndü, 2026-12-22 finali vardı. ISO-NE'nin `lmp_rt_final_20261226.csv` dosyası "No data exists for this period." yazıyordu. Veri hattı bu durumu hata değil, henüz yayımlanmamış sayfa olarak okumalıdır.

Pratik kural: PJM için `version_nbr`, MISO için dosyanın `Last-Modified` değerini sakla, ERCOT'ta düzeltme raporunu özgün seriye bindir. SPP'de sürüm alanı olmadığı için yakın günleri yeniden çek ve sağlama toplamıyla karşılaştır.
:::
