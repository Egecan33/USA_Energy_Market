---
id: uplift-mantigi
track: uzlasma
title: "Uplift neden var: make-whole ve PJM operating reserve"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [uplift-makewhole]
sources:
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§5.1-5.2.1, PDF s. 45-53 (krediler); §5.3-5.3.2.5, PDF s. 65-71 (kim öder, sapmalar); §1A.1, PDF s. 18 (yük için saatlik değer)"
  - title: "PJM Manual 29: Billing, Rev. 32, yürürlük 2025-05-21"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§2.2, PDF s. 13 (Operating Reserve fatura satırları)"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf"
    section: "PDF s. 1 (segmentler), s. 2 (Fern, yoğunlaşma), s. 6 (dispatch takibi kuralı), Table 4-1 PDF s. 7, Table 4-8 ve 4-9 PDF s. 14, Table 4-10 ve 4-11 PDF s. 15, Table 4-13 PDF s. 16, Table 4-14 PDF s. 17, Table 4-15 PDF s. 18"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf"
    section: "PDF s. 3 (ilk dokuz ay toplamı), s. 7 (dispatch takibi kuralı, 2027'nin ilk yarısı)"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec3.pdf"
    section: "PDF s. 51, 70 (virtual işlemler ve UTC'ler uplift öder, 2020-11-01'den beri)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf"
    section: "PDF s. 2, Table 4-1 PDF s. 7, PDF s. 4-5 (Order 844 ve üniteye özel yayın)"
  - title: "FERC Order 844, 83 FR 18134, 2018-04-25"
    url: "https://www.govinfo.gov/content/pkg/FR-2018-04-25/html/2018-08609.htm"
    section: "Bölge ve kaynak bazında aylık uplift raporu. Real-time uplift dağıtım önerisi geri çekildi"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.14, PDF s. 78-79 (BORCA)"
  - title: "Potomac Economics, 2025 State of the Market Report for the MISO Electricity Markets"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. 13 (uplift neden izlenir), PDF s. 13, 14, 60 (RSG tutarları)"
  - title: "MISO MS-OP-029 r61 (2026-11-11) ve MS-OP-031 r51 (2026-12-01), BPM-005 Market Settlements paketi"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "MS-OP-029 B.11-B.12, PDF s. 105-121; D.13.5, PDF s. 271-272; D.14-D.15, PDF s. 279-317. MS-OP-031 §D.7, PDF s. 49 (gün ve Commitment Period pencereleri)"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "PDF s. 95 (guarantee payment uplift)"
  - title: "NYISO Market Services Tariff, Attachment C"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§18.2.2, PDF s. 608, yürürlük 2025-10-31"
  - title: "NYISO Open Access Transmission Tariff, Rate Schedule 1, yürürlük 2025-10-31"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "§6.1.10, §6.1.12, PDF s. 254-259 (DAMAP ve BPCG'yi kim öder)"
  - title: "ISO New England Market Rule 1, Appendix F, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf"
    section: "§III.F.2.1.2, PDF s. 10; §III.F.2.2.2.5, PDF s. 20; §III.F.3.1.1-2, PDF s. 44-46; §III.F.4, PDF s. 55"
  - title: "ISO-NE Internal Market Monitor, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "PDF s. 16 (NCPC 42 milyon dolar)"
  - title: "SPP Market Monitoring Unit, 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "PDF s. 15, 19"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-17"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.12-13, PDF s. 95, 145; §2.7.8, PDF s. 345; §2.7.10, PDF s. 452"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 99, 101, 102 (RUC make-whole, clawback, maliyeti kim öder)"
  - title: "BPA 2026 Transmission, Ancillary, and Control Area Service Rate Schedules (BP-26, Appendix E)"
    url: "https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26/Final-Proposal/Appendix-EFinal-Proposal-Transmission-Rate-Schedules-and-GRSPsBP26A01AP02.pdf"
    section: "Section IV.F, PDF s. 76; EIM Measured Demand tanımı, PDF s. 119"
  - title: "BPA, EIM 101 Workshop, 2018-09-13"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 77 (WEIM uplift dağıtımı)"
  - title: "PJM Data Dictionary"
    url: "https://www.pjm.com/markets-and-operations/data-dictionary"
    section: "Preliminary Operating Reserves Rates tanımı ve düzeltme süresi"
  - title: "PJM Data Miner 2 API Guide, Version 15, 2026-02-10"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "s. 23 (gen_specific_uplift_credit), s. 35 (ops_init_commit), s. 39 (prelim_or_rates), s. 48 (uplift_by_zone, uplift_charges_by_zone)"
quiz:
  - q: "Bir ünite PJM emriyle 2 saat 30 MW çalışıyor, day-ahead programı yok. Start-up 900 dolar, no-load 150 dolar/saat, enerji teklifi 60 dolar/MWh, LMP 45 dolar/MWh. Balancing kredisi kaç dolar olur?"
    choices: ["900", "1,200", "2,100", "4,800"]
    answer: 2
    why: "Maliyet 900 + 2 × 150 + 60 × 60 = 4,800. Gelir 60 MWh × 45 = 2,700. Kredi 2,100. 900 değeri yalnız enerji farkıdır, commitment maliyetlerini unutur. Asıl kaybı onlar yaratır. 1,200 start-up'ı atar. 4,800 geliri düşmeyi unutur."
  - q: "Bir ünitenin iki ayrı segmenti var. İlkinde maliyet 3,000, gelir 1,800 dolar. İkincisinde maliyet 1,000, gelir 1,900 dolar. PJM balancing kuralıyla ve tüm günü netleştiren bir kuralla kredi kaç dolar olur?"
    choices: ["300 ve 300", "1,200 ve 300", "1,200 ve 1,200", "2,100 ve 300"]
    answer: 1
    why: "Segment kuralında ilk segment 1,200 kredi alır. İkinci segmentin kârı 900'dür, sıfıra sabitlenir ve ilkine sayılmaz. Toplam 1,200. Günlük kuralda toplam maliyet 4,000, toplam gelir 3,700, kredi 300. Aynı fiziksel gün, dört kat para. Tek bir max içine her şeyi koymak segment kuralını gün kuralına çevirir."
  - q: "X aynı zone'da day-ahead 50 MWh demand ve 10 MWh DEC temizledi, real-time yükü 58 MWh. O gün bir INC sahibinin sapması 8 MWh, diğer herkesin toplamı 30 MWh. Sapmalara kalan havuz 1,200 dolar. X kaç dolar öder?"
    choices: ["240", "386", "60", "1,200"]
    answer: 2
    why: "Aynı konumda pozisyonlar netleşir: |50 + 10 − 58| = 2 MWh. Toplam sapma 2 + 8 + 30 = 40 MWh, oran 30 dolar/MWh, X 2 × 30 = 60 dolar öder. 386 netleşme yokmuş gibi hesaplar: 8 + 10 = 18 MWh, toplam 56 MWh. 240 INC sahibinin payıdır."
  - q: "Bir ünitenin DA OR Target değeri 800, BOR Target değeri 500 dolar. Offset ve ayarlanmış day-ahead kredisi kaç dolar olur?"
    choices: ["500 ve 300", "300 ve 500", "800 ve 0", "0 ve 800"]
    answer: 1
    why: "Offset = max(800 − 500, 0) = 300. Ayarlanmış kredi 800 − 300 = 500. Yani kredi BOR Target'a iner. Real-time geliri day-ahead açığın 300 dolarını kapatmıştır. Offset olmasa ünite aynı 300 doları iki kez alırdı."
  - q: "900 dolarlık tek bir balancing kredisi var. Gün içinde toplam sapma 60 MWh, real-time yük artı ihracat 3,000 MWh. Saf bir INC sahibinin 10 MWh sapması var, hiç yükü yok. Kredi sapmalara ve reliability sınıfına yazılırsa bu kredi için kaç dolar öder?"
    choices: ["3 ve 150", "150 ve 3", "0 ve 0", "150 ve 0"]
    answer: 3
    why: "Sapma sınıfında oran 900 / 60 = 15 dolar/MWh, INC 150 dolar öder. Reliability sınıfında oran 900 / 3,000 = 0.30 dolar/MWh, ama taban yük artı ihracattır. INC'in yükü yoktur, payı 0 olur. Kredinin miktarı aynı kalır, faturayı kimin ödediği değişir. Bu yüzden BORCA virtual işlem yapan için bir risktir."
---

**Uplift**, piyasa fiyatının dışında ödenen yan paradır. ABD'de LMP (locational marginal price) her MWh'e tek fiyat öder. Ama bir santralin başlatma (start-up) ve boşta çalışma (no-load) maliyeti MWh başına değildir. Operatörün çalıştırdığı bir ünite bu yüzden emre uyduğu halde zarar edebilir. Uplift, yani **make-whole** ödemesi, bu açığı kapatır ve faturayı başkasına keser. PJM'de bu ödemelerin adı **operating reserve credit**. Adındaki reserve yanıltıcıdır, burada rezerv ürünü satılmaz. Tutar küçük değildir. PJM'de enerji uplift kredileri 2025'te \$764.8 milyon oldu, 2024'e göre yüzde 183.4 arttı. 2026'nın ilk yarısında \$1,132.5 milyona çıktı. Altı ay, 2025'in tamamının 1.48 katı. MISO'nun piyasa izleyicisi uplift'i izlemek için iki sebep sayar: tahmin edilmesi ve hedge edilmesi zordur, ayrıca genelde piyasa fiyatının yakalayamadığı sistem ihtiyaçlarını gösterir.

## Nasıl çalışır

### Sorun: tek fiyat, kesintili maliyet

LMP sürekli bir optimizasyonun gölge fiyatıdır. Bir sonraki MWh'in maliyetini söyler. Commitment maliyeti ise 0 ya da 1 kararıdır. Bir türbin açıldığında start-up öder, sonra her saat no-load öder, sonra da belli bir minimum çıkışın (EcoMin) altına inemez.

Sonuç şudur. Sisteme 12 MWh eksik gelir, türbin en az 20 MWh üretmek zorundadır. Fazla 8 MWh için ucuz ünite geri çekilir. Bir sonraki MWh'i o ucuz ünite karşıladığı için fiyatı o koyar. Türbin kendi maliyetinin altında bir fiyata satar. Üstelik fiyat, commitment maliyetini hiç taşımaz. Hesap Örnek A'da.

### İki kredi

PJM aynı mantığı iki kez çalıştırır (M28 §5.1, §5.2.1).

- **Day-ahead Operating Reserve credit.** Day-ahead'de temizlenen ünite için. Teklif tutarı day-ahead gelirini aşarsa fark ödenir. Pencere bütün gündür.
- **Balancing Operating Reserve (BOR) credit.** Real-time'da PJM'in emriyle çalışan ünite için. Aynı karşılaştırmayı real-time teklif, day-ahead değer, balancing değer ve rezerv geliri ile yapar. Pencere operating segment'tir.

İki koşul vardır. Ünite **pool-scheduled** olmalıdır, yani PJM commit etmiş olmalı. **Self-scheduled** ünite, yani kendi kararıyla çalışan ünite, make-whole almaz. PJM onu aşağı çekerse yalnız LOC alabilir. İkincisi, ünite PJM'in açma ve kapama saatlerine uymalıdır. Nükleer üniteler, PJM'in istediği düşürme gibi istisnalar dışında kapsam dışıdır.

### Faturayı kim öder

- **Day-ahead kredi.** RTO genelinde cleared day-ahead demand, DEC (decrement bid), UTC (up-to congestion) sink tarafı ve ihracat öder.
- **Balancing kredi, deviations.** PJM'in ihtiyacı sapmalardan doğduysa, gün içinde day-ahead programından sapanlar öder. Taban MWh sapmadır. Yük, INC, DEC, UTC, ithalat, ihracat ve dispatch'i izlemeyen üretici buraya girer.
- **Balancing kredi, reliability.** Ünite güvenilirlik için çalıştıysa real-time yük artı ihracat öder.

Sınıfı **BORCA** (Balancing Operating Reserve Cost Analysis) belirler. PJM bu analizle kredinin neden doğduğunu saptar. Ayrıca her krediyi RTO, East ya da West bölgesine yazar. 345 kV ve altı bir iletim kısıtı için çalışan ünitenin maliyeti bölgede kalır (M28 §5.3.2). Bu ayrım sonucu değiştirir. Aynı kredi Örnek A'da \$50.00/MWh ya da \$4.19/MWh olur. Ölçüt, PJM'in üniteyi ne zaman çağırdığına bağlıdır (Manual 11 §2.14). Operating day'den önce çağrılan ünitede sebep belirler: tahmin edilen yük artı rezerv ihtiyacı içinse sapmalar, ek güvenilirlik payı içinse yük ve ihracat öder. Gün içinde çağrılan ünitede fiyat belirler: LMP bir saatin en az dört beş dakikalık aralığında teklife ulaştıysa sapmalar, ulaşmadıysa yük ve ihracat öder.

Black start, reactive services ve transfer interface kredileri ayrı dağıtılır. Yerel kısıt için transmission owner adına ya da özel ünite kısıtı için çalışan ünitenin maliyeti talep edene doğrudan yazılır (M28 §5.3).

### Ölçek

Etiketler aynı şeyi ölçmez, bu yüzden tabloyu ISO'lar arasında toplamak yanlış olur. Sadece büyüklük fikri verir.

| ISO | Kalem | Dönem | Tutar |
|---|---|---|---:|
| PJM | Enerji uplift kredileri | 2025 | \$764.8m, +%183.4 |
| PJM | Aynı kalem | H1 2026 | \$1,132.5m, H1 2025'in \$569.2m'si üzerinden +%99.0 |
| PJM | Aynı kalem | Ocak-Eylül 2026 | \$1,405.8m, bir yıl öncesine göre +%112.5 |
| MISO | Day-ahead RSG | 2025 | \$47.8m, +%55 |
| MISO | Real-time RSG | 2025 | +%58, yaklaşık \$0.16/MWh |
| NYISO | Guarantee payment uplift | 2025 | \$81m, +%102 |
| SPP | Make-whole payments | 2025 | \$257m, yüzde 54'ü RUC |
| SPP | Revenue neutrality uplift | 2025 | \$290m, önceki yıl \$163m |
| ERCOT | RUC make-whole | 2025 | \$21m üstü, clawback \$4.5m |
| ISO-NE | NCPC | 2025 | \$42m, önceki yıl \$35m |
| CAISO | Bid cost recovery | | Tutar bulunamadı |

PJM'in kırılımı \$ milyon olarak şöyle (IMM Table 4-1):

| Kategori | 2025 | H1 2026 |
|---|---:|---:|
| Day-ahead generator | 200.9 | 239.1 |
| Balancing generator | 518.1 | 746.1 |
| Lost opportunity cost (LOC) | 43.0 | 144.3 |
| Dispatch differential LOC | 2.1 | 0.9 |
| Reactive services | 0.6 | 2.1 |
| Toplam | 764.8 | 1,132.5 |

Para Ocak 2026'da yığıldı. Day-ahead ve balancing charge'ları o ay \$859.4 milyon oldu, ilk yarı toplamının yüzde 75.9'u. IMM bunu Winter Storm Fern için alınan commitment kararlarına bağlar ve sonucu "vindicated PJM's strategy" diye yorumlar. Yani yüksek uplift burada bir arıza değil, tutucu işletmenin bilinen bedelidir. Toplam PJM faturasının yüzde 1.9'udur (H1 2026). Dağılım dengesizdir. İlk 10 ünite kredilerin yüzde 36.0'ını, ilk 10 şirket yüzde 77.6'sını aldı. Day-ahead kredilerin yüzde 94.9'u kömür dışı buhar ünitelerine, balancing generator kredilerinin yüzde 55.5'i gaz türbinlerine gitti. Balancing charge'larının yüzde 71.1'i (\$633.8m) reliability, yüzde 28.7'si (\$255.8m) deviation olarak yazıldı.

### Değişen kural

Bugünkü rakam üzerinden konuşurken bir değişikliği bilmek gerekir. IMM'e göre mevcut uygulamada üniteler PJM'in dispatch talimatını izlemedikleri halde ürettikleri enerji için make-whole alabiliyor. Tarife uymayanı dışarıda sayar, uygulama böyle değildir. PJM dispatch takibini uplift için ön eleme yapan kuralları 2025-10-07'de FERC'e sundu. FERC 2025-12-05'te onayladı. PJM uygulamayı 2027'nin ilk yarısında bekliyor. Bu ders 2026-12-01'den beri yürürlükte olan Manual 28 Rev. 105'i anlatır.

Bir tartışma da açık. IMM uplift'in saatlik segmentlerle değil günlük netleşmesini ve day-ahead operating reserve kredilerinin tamamen kalkmasını savunuyor. Bu, piyasa izleyicisinin önerisidir, kural değildir. IMM bu konuda taraf olarak okunmalı.

Real-time uplift'in dağıtımını FERC merkezden değiştirmedi. Order 844 (2018) aylık raporlamayı zorunlu kıldı, dağıtım önerisini geri çekti. Bu yüzden her ISO'nun dağıtım kuralı kendine özgüdür.

## Hesap

Kaynak PJM Manual 28 Rev. 105, yürürlük 2026-12-01. Aşağıdaki hedef ve kredi denklemleri Manual metniyle terim terim karşılaştırıldı.

::: formul
**Day-ahead kredi, bir ünite, bir gün:**

$$\text{DA OR Credit}_{u,d}=\max\Bigl(\sum_{h}\text{Offer}^{DA}_{u,h}-\sum_{h}q^{DA}_{u,h}\,\lambda^{DA}_{u,h},\ 0\Bigr)$$

**Balancing değer, beş dakikalık aralık:**

$$V^{Bal}_{u,i}=\frac{(MW^{RT}_{u,i}-MW^{DA}_{u,i})\,\lambda^{RT}_{u,i}}{12}$$

**Balancing kredi, bir operating segment:**

$$\text{BOR Credit}_{u,seg}=\max\Bigl(\sum_{i\in seg}\text{Offer}^{RT}_{u,i}-V^{DA}-V^{Bal}-C^{DA\,OR}-R^{SR}-R^{NSR}-R^{Sec}+\text{MRNO}-C^{React},\ 0\Bigr)$$

**Day-ahead offset:**

$$\text{DA OR Target}=(\text{Start-up}+\text{No-load and Energy Offer Costs})-\text{DA Revenues}$$

$$\text{BOR Target}=\text{Resource Costs}-(\text{RT Energy Revenue}+\text{Reserve Revenue})$$

$$\text{DA OR Offset}=\max(\text{DA OR Target}-\text{BOR Target},\ 0)$$

**Oran ve pay:**

$$\text{DA Charge}_{p,d}=C^{DA}_{d}\times\frac{D_p+DEC_p+UTC_p+X_p-LR_p}{\sum_j\left(D_j+DEC_j+UTC_j+X_j-LR_j\right)}$$

$$\text{Rate}^{dev}_{r,d}=\frac{C^{dev}_{r,d}}{\sum_{p}\text{Dev}_{p,r,d}},\qquad\text{Charge}^{dev}_{p,r,d}=\text{Rate}^{dev}_{r,d}\times\text{Dev}_{p,r,d}$$

$$\text{Charge}^{rel}_{p,r,d}=C^{rel}_{r,d}\times\frac{L^{RT}_{p}+X^{RT}_{p}}{\sum_j\left(L^{RT}_{j}+X^{RT}_{j}\right)}$$

**Sapmalar, konum başına, bir saat:**

$$\text{Dev}^{W}_{p,loc,h}=\frac{1}{12}\sum_{i=1}^{12}\Bigl\lvert D^{DA}+DEC+UTC^{sink}+X^{DA}-L^{RT}-X^{RT}-LR\Bigr\rvert_{i}$$

$$\text{Dev}^{I}_{p,loc,h}=\frac{1}{12}\sum_{i=1}^{12}\Bigl\lvert INC+M^{DA}-M^{RT}\Bigr\rvert_{i}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $u,d,h,i$ | Ünite, gün, saat, beş dakikalık aralık | | |
| $seg$ | Operating segment. Day-ahead program ile minimum çalışma süresinin uzun olanı bir segmenttir. Bunu aşan, PJM emriyle işletilen aralık bloğu ayrı segmenttir. Soak süreci olan ünitede commitment başlamadan önceki aralıklar ikisine de girmez | | M28 §5.2.1 |
| $r$, $p$, $loc$ | Bölge (RTO, East, West), katılımcı, konum (zone, hub, interface) | | M28 §5.3.2 |
| $\text{Offer}^{DA}$ | Committed Offer ile hesaplanan start-up, no-load ve enerji teklifi | \$ | M28 §5.2.1 |
| $\text{Offer}^{RT}$ | Real-time teklif tutarı, no-load / 12 ve start-up dahil. Committed Offer ile Final Offer'dan küçük olanı kullanılır | \$ | M28 §5.2.1 |
| $q^{DA}$ | Day-ahead planlanan üretim | MWh | M28 §5.2.1 |
| $\lambda^{DA}$, $\lambda^{RT}$ | Ünite barasında LMP | \$/MWh | M28 §5.2.1 |
| $V^{DA}$ | Segmentteki toplam day-ahead değer, $\sum q^{DA}\lambda^{DA}$ | \$ | M28 §5.2.1 |
| $V^{Bal}$ | Segmentteki toplam balancing değer | \$ | M28 §5.2.1 |
| $MW^{RT}$, $MW^{DA}$ | Real-time MW, saatlik programın düz profili. Ünite kendi teklifini yükselttiği için programının altına düştüyse, düşük üretimin yerine PJM'in hâlâ istediği MW kullanılır | MW | M28 §5.2.1 |
| $C^{DA\,OR}$ | Zaten ödenen day-ahead kredi | \$ | M28 §5.2.1 |
| $R^{SR},R^{NSR},R^{Sec}$ | Synchronized, Non-Synchronized ve Secondary Reserve'ün maliyet üstü geliri | \$ | M28 §5.2.1 |
| $\text{MRNO}$ | Bu üç ürün için Market Revenue Neutrality Offset | \$ | M28 §5.2.1 |
| $C^{React}$ | Reactive Services make-whole kredisi | \$ | M28 §5.2.1 |
| Reserve Revenue | Rezerv maliyet üstü geliri, eksi MRNO, artı $C^{React}$ | \$ | M28 §5.2.1 |
| RT Energy Revenue | Balancing değer artı DA Revenues | \$ | M28 §5.2.1 |
| Resource Costs | Real-time start-up, no-load ve enerji teklif maliyeti, yalnız day-ahead programı olan aralıklarda | \$ | M28 §5.2.1 |
| $C^{DA}$ | Günün toplam day-ahead kredisi, black start, reactive ve transfer interface hariç | \$ | M28 §5.3.1 |
| $C^{dev}$, $C^{rel}$ | Bölgenin sapma ve reliability kredileri | \$ | M28 §5.3.2.1-2 |
| $D,DEC,UTC,X,LR$ | Cleared day-ahead demand, DEC, UTC sink, ihracat, Load Response. LR yalnız yükü o MW kadar düşen LSE için çıkarılır | Payda MWh, sapmada MW | M28 §5.3.1, §5.3.2.4 |
| $INC$, $M$ | Cleared increment offer, ithalat | MW | M28 §5.3.2.5 |
| $L^{RT}$ | Real-time yük, kayıplardan arındırılmış ve load reconciliation dahil | MW | M28 §5.3.2.4 |
| $\text{Dev}$ | Sapma. Üretici sapması da ayrı hesaplanır, M28 §5.3.2.3 | MWh | M28 §5.3.2.3-5 |

**Üç ayrıntı parayı değiştirir.**

- **Teklifin küçüğü.** Real-time'da teklif tutarı Committed Offer ile Final Offer'ın küçüğüdür. Bir ünite teklifini gün içinde yükseltip kaybını büyütemez. Ayrıca Real-time MW, Operating Reserve Desired MW'nin yüzde 110'unu aşarsa maliyet Desired MW üzerinden sayılır.
- **Yükte beş dakika saatlik değerdir.** Yükün her aralıktaki değeri saatlik MWh'e eşittir (M28 §1A.1). Yani $\text{Dev}^{W}$ yük için pratikte saatlik farktır.
- **Kıtlıkta istisna.** Real-time yük day-ahead'den düşükse, Primary ya da Synchronized Reserve kıtlığı olan aralıkta ve PJM acil yük azaltımı isterken bu sapma toplama girmez (M28 §5.3.2.4). Sisteme yardım eden sapma cezalandırılmaz.

Üretici sapmasının kendi eşikleri vardır: yüzde 10 ve yüzde 20 dispatch dışı testi, yüzde 5 ve 5 MWh muafiyeti. Bu hesap "Talimata uymamanın bedeli" dersindedir. Internal bilateral transaction'lar (IBT) sapmaya girmez, kural 2018-11-01'den beri geçerlidir (ER18-86-002). LOC kredisi "Kayıp fırsat maliyeti kredisi", dispatch differential LOC "Dispatch run, pricing run ve fast-start" dersindedir.

### ISO'lar nasıl ayrılır

Her ISO aynı şeyi hesaplar: $\max(0,\ \text{teklif maliyeti}-\text{piyasa geliri})$. Ayrıldıkları yer pencere, ödeyen ve sapma tanımıdır. Formüller "Her ISO'da uplift" dersindedir.

| ISO | Ad | Netleştirme penceresi | Kim öder |
|---|---|---|---|
| PJM | Operating reserve | DA gün, balancing segment | DA hacmi. Balancing'de sapma ya da yük artı ihracat |
| MISO | RSG | DA gün, RT Commitment Period | DA çekiş hacmi. RT'de CMC, DDC ve VLR kovaları, kalan Revenue Neutrality Uplift |
| NYISO | BPCG, DAMAP | DA bütün gün | Çekişler: yerel güvenilirlikte ilgili Subzone, kalanında herkes |
| ISO-NE | NCPC | DA'da ardışık kabul edilen saatler. RT'de Minimum Run Time'a kadar dönem bölümü, sonrası en iyi durma noktasına göre | RT enerji NCPC sapma payıyla, kalan DA kısmı DEC dahil Load Obligation ile |
| SPP | Make Whole Payment | DA'da ve RUC'ta her commitment, Operating Day içinde | DA: Demand Bid, ihracat ve Virtual Energy Bid. RUC: RTBM sapmaları |
| ERCOT | RUC make-whole | Protokol formülü doğrulanmadı. Fazla gelir clawback ile geri alınır | Önce capacity-short QSE, sonra load ratio share |
| CAISO | Bid cost recovery | Tarife formülü okunmadı | WEIM'de entity aktarır. BPA sayaçtaki yük artı ihracatı kullanır (tarife cetveli IV.F) |

::: dikkat
**Rate tablosunu olduğu gibi okuma.** IMM Table 4-13 PJM'in on ayrı oranını verir. İki yeri bozuktur. RTO Deviation Max sütunu 0.017 yazar, ortalama 1.288 iken bu imkânsızdır ve değer Canceled Resources satırıyla aynıdır. Day-Ahead ortalaması 0.000 görünür, oysa aynı raporda day-ahead charge toplamı \$239.0 milyondur. Bu tutarı \$0.0005/MWh altında bir oranla toplamak için 478,000 TWh hacim gerekirdi. Bu yüzden day-ahead satırını hesapta kullanma. Ortalamalar gün sayısına göre basit ortalamadır, MWh ağırlıklı değildir.

**Rakam düzeltmesi.** IMM'in 2025 metni balancing generator kredisini \$397.7 milyon yazar. Bu sayı Table 4-1'in değişim sütunudur. Tablodaki 2025 değeri \$518.1 milyondur, bu derste o kullanıldı. Kalemler ancak böyle toplamı verir, kalan \$0.1 milyon yuvarlamadır.
:::

## Örnek

::: ornek
**Sayıların türü.** A, B, C ve D bölümleri örnektir, piyasa verisi değildir. E bölümünde oranlar gerçektir. Hesaplar Python ile çalıştırıldı, commitment MILP ve fiyat LP'si HiGHS ile çözüldü.

**A. Bir gün, üç ünite (örnek).** Tek bara, dört saat, minimum çalışma bir saat.

| Ünite | Çıkış | Enerji | No-load | Start-up |
|---|---|---:|---:|---:|
| A | 0-60 MW | \$20 | | |
| B | 0-40 MW | \$35 | | |
| C | 20-50 MW | \$50 | \$200/saat | \$1,000 |

| Saat | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Day-ahead yük, MW | 70 | 90 | 98 | 80 |
| Real-time yük, MW | 72 | 92 | 112 | 82 |
| Fark, MW | 2 | 2 | 14 | 2 |
| Dispatch A, B, C | 60, 12, 0 | 60, 32, 0 | 60, 32, 20 | 60, 22, 0 |
| Real-time LMP | \$35 | \$35 | \$35 | \$35 |

1. **Day-ahead.** MILP C'yi açmaz. Maliyet **\$8,230**, LMP her saat \$35.
2. **Real-time.** Saat 3'te yük 112 MW, A ve B en fazla 100 MW verir. C açılır, EcoMin yüzünden 20 MW üretir. B 40 MW'tan 32 MW'a iner. Maliyet **\$10,430**.
3. **Fiyat.** Hareket edebilen ünite B'dir. C sabit. LMP **\$35** kalır, C'nin \$50 teklifinin altındadır.
4. **C'nin maliyeti.** $\text{Offer}^{RT}$ = 1,000 + 200 + 20 × 50 = **\$2,200**. Bu 20 MWh için ortalama \$110/MWh eder.
5. **C'nin geliri.** Day-ahead programı yok, $V^{DA}$ = 0, $C^{DA\,OR}$ = 0. $V^{Bal}$ = (20 − 0) × 35 = **\$700**.
6. **Kredi.** max(2,200 − 0 − 700 − 0, 0) = **\$1,500**.
7. **Kontrol.** 700 + 1,500 − 2,200 = 0. C kâr etmez, zarar da etmez.

**Kim öder, deviations sınıfı.** LSE-1 yükün yüzde 70'ini, LSE-2 yüzde 30'unu taşıyor. Toplam fark 20 MWh, payları 14 ve 6 MWh. 6 MWh'lik bir INC'in real-time karşılığı yoktur, sapması 6 MWh'tir. Bir üretici dispatch dışında kalıp 4 MWh sapıyor. Toplam 30 MWh. Oran 1,500 / 30 = **\$50.00/MWh**.

| Taraf | Sapma, MWh | Pay, deviations | Yük, MWh | Pay, reliability |
|---|---:|---:|---:|---:|
| LSE-1 | 14 | \$700 | 250.6 | \$1,050 |
| LSE-2 | 6 | \$300 | 107.4 | \$450 |
| INC | 6 | \$300 | 0 | \$0 |
| Üretici | 4 | \$200 | 0 | \$0 |
| Toplam | 30 | \$1,500 | 358.0 | \$1,500 |

BORCA aynı krediyi reliability yazarsa oran 1,500 / 358 = **\$4.19/MWh** olur. Oran 11.93 kat düşer, INC ve üretici çıkar, yük tüm faturayı alır. Kredi değişmedi, sadece ödeyen değişti. Burada doğru sınıf hangisi? C'nin barasında LMP \$35'tir ve \$50'lik teklifine hiç ulaşmaz. PJM C'yi gün içinde çağırdıysa kredi reliability'ye yazılır. Bir gün önce yük tahminini karşılamak için çağırdıysa sapmalara yazılır.

**B. Day-ahead offset (örnek).** Ünite day-ahead'de 100 MW × 4 saat temizlendi. Teklif \$45, no-load \$250/saat, start-up \$1,000, DA LMP \$47.50. Real-time'da PJM 120 MW istedi, RT LMP \$52.50.

1. Day-ahead maliyet 1,000 + 1,000 + 18,000 = \$20,000. DA Revenues \$19,000. **DA OR Target = \$1,000.**
2. Real-time maliyet 1,000 + 1,000 + 21,600 = \$23,600.
3. Balancing değer (120 − 100) × 4 × 52.50 = \$4,200. RT Energy Revenue = 4,200 + 19,000 = \$23,200. **BOR Target = \$400.**
4. Offset = max(1,000 − 400, 0) = **\$600**. Ayarlanmış day-ahead kredi 1,000 − 600 = **\$400**.
5. BOR kredisi = max(23,600 − 19,000 − 4,200 − 400, 0) = **\$0**.
6. Kontrol: 19,000 + 4,200 + 400 − 23,600 = 0. Offset olmasa ünite 1,000 alır ve **\$600** fazla kazanırdı.

Bu \$400 day-ahead kredi günün day-ahead hacmine dağılır. Örnek hacim LSE 800, DEC 150, UTC 50 MWh olsun. Oran 400 / 1,000 = \$0.40/MWh, paylar \$320, \$60 ve \$20.

**C. Pencere (örnek).** Aynı ünite iki kez çalışıyor. Sabah maliyet \$2,200, gelir \$700. Akşam maliyet \$1,800, gelir \$2,800.

| Kural | Hesap | Ödeme | Ünitenin günü |
|---|---|---:|---:|
| Segment (PJM balancing) | max(1,500, 0) + max(−1,000, 0) | **\$1,500** | +\$1,000 |
| Bütün gün (PJM day-ahead yapısı) | max(1,500 − 1,000, 0) | **\$500** | \$0 |

Akşamın \$1,000 kârı yalnız günlük netleştirmede sabah kaybını kapatır. Segment kuralında ünite o kârı tutar. Üstelik uplift havuzu üç katına çıkar. Aynı 30 MWh sapmayla oran \$50.00 yerine \$16.67/MWh olurdu.

**D. Konum netleşmesi (örnek).** Bir LSE zone Z'de 100 MWh demand ve 20 MWh DEC temizledi. Real-time yükü 118 MWh.

- DEC aynı zone'da: |100 + 20 − 118| = **2 MWh**.
- DEC, zone'un içinde olmayan bir hub'da: |100 − 118| + |20 − 0| = **38 MWh**.
- DEC hiç yok: |100 − 118| = **18 MWh**.

Zone içindeki DEC yükün sapmasını azaltır. Başka konumdaki aynı DEC, sapmayı iki katına çıkarır. Hub ve aggregate bir zone'un tamamen içindeyse o zone ile netleşir.

**E. Gerçek oranlar (IMM Table 4-13, 2026 ilk yarı ve 2025 ilk yarı, günlük oranların basit ortalaması).** INC şunları öder: RTO deviation, bölge deviation, LOC ve canceled resources. UTC, day-ahead artı RTO deviation ve bölge deviation öder. LOC ve canceled resources ödemez.

| Oran, \$/MWh | H1 2025 | H1 2026 |
|---|---:|---:|
| RTO deviation | 0.545 | 1.288 |
| East deviation | 0.158 | 0.958 |
| West deviation | 0.018 | 0.034 |
| LOC | 0.114 | 0.875 |
| Canceled resources | 0.000 | 0.000 |
| RTO reliability | 0.692 | 1.471 |
| **East INC toplamı** | **0.817** | **3.121** |
| **West INC toplamı** | **0.677** | **2.197** |
| East UTC, day-ahead rate hariç | 0.703 | 2.246 |

East INC için 1.288 + 0.958 + 0.875 + 0.000 = **\$3.121/MWh**. 100 MWh'lik INC **\$312.10** öder. Oran bir yılda 3.82 kat arttı. A bölümünün \$50 oranı oyuncak bir piyasadan gelir, bu ortalamanın 16.0 katıdır.
:::

::: dikkat
**\$3.12 bir maliyet tahmini değildir.** Bu sayı dönem ortalamasıdır ve ilk yarının day-ahead ve balancing charge toplamının yüzde 75.9'u yalnız Ocak 2026'dadır. Ocak dışındaki sıradan bir gün büyük olasılıkla çok daha düşüktür. Havuz gün bitince belli olur, sınıfı da BORCA sonradan belirler. Virtual işlem yapan oranı işlemden önce bilemez.

**Make-whole kâr garantisi değil, zarar tabanıdır.** Ünite marjını korumaz. Bir aralıkta yüksek kâr eden ünite o segment içinde başka aralığın kaybını kendisi karşılar, çünkü toplam segment üstünden alınır.
:::

## Laboratuvar

Önce LMP'yi başabaş olan \$110'a kadar çek, sonra akşam gelirini düşür ve segment ödemesi ile gün ödemesinin nasıl ayrıştığını izle.

{{lab:uplift-makewhole}}

## Veride nerede görürsün

::: veri
| Sistem | Rapor ya da feed | Alan | Ne görürsün |
|---|---|---|---|
| PJM Data Miner | `prelim_or_rates` | `da_operating_reserve_rate`, `rto_bal_op_res_dev_rate`, `rto_bal_op_res_reliab_rate`, East ve West için aynı çift | Günlük operating reserve oranları. LOC oranı yok. Takip eden ayın beşinci iş gününe kadar değişebilir |
| PJM Data Miner | `uplift_by_zone`, `uplift_charges_by_zone` | `operating_reserve_credit_da`, `operating_reserve_credit_bal`, `lost_opportunity_cost_credit`; `charge_category`, `charge_reason`, `region`, `uplift_charges` | Zone bazında günlük kredi ve charge |
| PJM Data Miner | `gen_specific_uplift_credit` | `generator`, `zone`, `pnode_id`, `credit_category`, `uplift_credit` | Kaynak bazında kredi. Aylık, bir ay gecikmeli, Order 844 gereği |
| PJM Data Miner | `ops_init_commit` | `zone`, `economic_max_mw`, `reason` | Operatör başlatan commitment |
| PJM MSRS | Fatura satırları | "Operating Reserve (Day-ahead) charges", "Operating Reserve (Balancing) charges" ve aynı adlı krediler | Yalnız katılımcının kendi tutarı |
| IMM raporu | Table 4-1, 4-8, 4-10, 4-11, 4-13, 4-14 | Kategori, oran, ödeyen | Dönem toplamı ve oranlar |
| MISO | `YYYYMMDD_Total_Uplift_by_Resource.xlsx` | Resource adı, toplam uplift tutarı | Kaynak bazında aylık toplam, ayın birinde ve yaklaşık üç ay gecikmeyle yayımlanır |
| ISO-NE | `/transform/csv/loadzonencpc`, `/transform/csv/monthlyassetncpc` | Asset adı, kredi | Zone için yaklaşık D+6, named asset için yaklaşık dört ay gecikme. 2026-11-01'de okundu; site 2026-12-28'de doğrudan isteği geri çevirdi |

Data Miner API ücretsiz bir PJM anahtarı ister. Örnek A'daki \$1,500 gerçek bir günde `gen_specific_uplift_credit` içinde C'nin satırına, \$50.00'lık oran da `prelim_or_rates` içinde deviation oranına düşerdi. Kaynak bazındaki satır aylık gelir, oran günlüktür.
:::
