---
id: caiso-bati-veri
track: veriye-dokunma
title: "CAISO, WEIM ve Batı'dan veri çekmek"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "gridstatus, caiso.py, commit e464ba1 (2026-11-01, CAISO'nun kendi metni değil, istemci kodu)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "get_oasis_dataset, _get_oasis, support_date_range, get_curtailment, Today's Outlook okuyucuları"
  - title: "gridstatus, caiso_constants.py, commit e464ba1"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso_constants.py"
    section: "OASIS_DATASET_CONFIG, 37 veri seti"
  - title: "gridstatus CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md"
    section: "v0.29.0 (2025-01-15), v0.35.0 (2026-03-13), v0.37.0 (2026-10-22)"
  - title: "gridstatus, CAISO Oasis örnek defteri"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/docs/Examples/caiso/CAISO%20Oasis.ipynb"
    section: "OPR_DT ve OPR_HR satırı, 2023-04-21"
  - title: "gridstatus, caiso.py, main dalı, commit fc02dee (2026-12-26, v0.37.0 sonrası, henüz sürüm değil)"
    url: "https://github.com/gridstatus/gridstatus/blob/fc02dee6f6d1ea5b3caa5ad3530610c225077513/gridstatus/caiso/caiso.py"
    section: "OASIS_ERROR (1000 ve 1015 kodları), get_price_corrections, _handle_lmp_hasp_15_min"
  - title: "gridstatus PR 867, CAISO DA LMP'ye GHG sütunu (2026-05-04'te birleşti)"
    url: "https://github.com/gridstatus/gridstatus/pull/867"
    section: "Özet: sütun önceden hep 0,0'dı, artık değer taşıyor"
  - title: "Bu deponun usgrid canlı testi (2026-11-02, ABD ağından)"
    url: "https://github.com/Egecan33/USA_Energy_Market/blob/main/docs/usgrid.md"
    section: "Live test, 2026-11-02: caiso-da-lmp, 241.400 satır"
  - title: "BPA Transmission Operations, Wind sayfası"
    url: "https://transmission.bpa.gov/Business/Operations/Wind/default.aspx"
    section: "Dosya listesi, WindGenTotalLoadYTD, 2022 format notu (2026-12-28'de okundu)"
  - title: "BPA baltwg.txt"
    url: "https://transmission.bpa.gov/Business/Operations/Wind/baltwg.txt"
    section: "Başlık notu; 2026-11-01 10:15 PST satırı 2026-11-01'de okundu, dosya yalnız 7 gün tutar"
  - title: "BPA WindGenTotalLoadYTD_2026.xlsx (2026-12-28 sürümü)"
    url: "https://transmission.bpa.gov/Business/Operations/Wind/OPITabularReports/WindGenTotalLoadYTD_2026.xlsx"
    section: "2026-11-01 satırları, UTC sütunu, NET INTERCHANGE (SCADA 45581)"
  - title: "BPA twndbspt.txt"
    url: "https://transmission.bpa.gov/Business/Operations/Wind/twndbspt.txt"
    section: "Başlık notu: Basepoint tanımı, yalnız rüzgâr"
  - title: "BPA Transmission Operations, Misc sayfası"
    url: "https://transmission.bpa.gov/Business/Operations/Misc/default.aspx"
    section: "AreaLoad_1year, SpillFlag, eia dosyaları"
  - title: "BPA EIM Pricing Nodes"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/BPA-EIM-Pricing-Nodes.zip"
    section: "Resource ID ve PNode ID eşlemesi, değişiklik kaydı"
  - title: "BPA Day-Ahead Market Policy and Record of Decision (2025-05-09)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "WEIM'de 21 BAA, RUC adları, EDAM ve Markets+ karşılaştırması"
  - title: "BPA EIM 101 workshop (2018-09-13, kuralları eski olabilir)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 20 advisory aralıkları, s. 87-88 LMP bileşenleri ve GHG"
  - title: "BPA'nın Markets+ önerisi mektubu (2026-03-16)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/2026/bpa-proposed-decision-to-join-Markets-plus-letter-031626.pdf"
    section: "Wave 1, Wave 2, WEIM çıkış tarihi"
  - title: "BPA Day-Ahead Market sayfası (2026-12-28'de okundu)"
    url: "https://www.bpa.gov/learn-and-participate/projects/day-ahead-market"
    section: "Taslak karar yeni yılın başında, dört seçenek"
  - title: "SPP Markets+"
    url: "https://www.spp.org/western-services/marketsplus/"
    section: "Phase Two durumu"
  - title: "SPP WEIS"
    url: "https://www.spp.org/western-services/weis/"
    section: "2026-04-01'de sona erme notu"
  - title: "REglobal, EDAM incelemesi (2026-08-03)"
    url: "https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/"
    section: "Sonuç saatleri, katılım sırası"
  - title: "CAISO Tariff, Section 35, Market Validation and Price Correction, 2026-05-01"
    url: "https://www.caiso.com/documents/section-35-market-validation-and-price-correction-as-of-may-1-2026.pdf"
    section: "§35.2, s. 2 düzeltme pencereleri; §35.3, s. 2-4 istisnalar. Başka bir ağdan 2026-12-28'de okundu"
  - title: "CAISO Tariff, Section 33, Extended Day-Ahead Market, 2026-09-11"
    url: "https://www.caiso.com/documents/section-33-extended-day-ahead-market-as-of-sep-11-2026.pdf"
    section: "§33.35, s. 96: 10 iş günü, en çok 180 gün. Başka bir ağdan 2026-12-28'de okundu"
  - title: "CAISO Tariff, Section 29, Energy Imbalance Market, 2026-09-11"
    url: "https://www.caiso.com/documents/section-29-energy-imbalance-market-as-of-sep-11-2026.pdf"
    section: "§29.35, s. 96: 10 iş günü, en çok 90 gün. Başka bir ağdan 2026-12-28'de okundu"
  - title: "Utility Dive, EDAM ilk günler (Mayıs 2026)"
    url: "https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/"
    section: "2026-05-01 başlangıcı"
  - title: "RTO Insider, PGE'nin EDAM girişi (2026-10-01)"
    url: "https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities"
    section: "PGE katılımı"
  - title: "Utility Dive görüş yazısı, EDAM day-ahead analizi (2026-06-25)"
    url: "https://www.utilitydive.com/news/caiso-edam-day-ahead-pacificorp-analysis/823240/"
    section: "Mayıs 2026 GHG bileşeni"
  - title: "EIA Hourly Grid Monitor, EIA930_BALANCE_2026_Jul_Dec.csv (2026-12-28 sürümü)"
    url: "https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2026_Jul_Dec.csv"
    section: "CISO ve BPAT sütunları"
  - title: "EIA-930 Reference Tables"
    url: "https://www.eia.gov/electricity/930-content/EIA930_Reference_Tables.xlsx"
    section: "CISO notu, SWPW, BHBA, WACM, WAUW kodları (2026-12-27 güncellemesi)"
  - title: "EIA Open Data API belgesi"
    url: "https://www.eia.gov/opendata/documentation.php"
    section: "5.000 satır JSON sınırı, anahtar kuralı"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ICE verisinin kapsamı, iki haftalık güncelleme, endeks formülü I = Σ(P × V)/T"
  - title: "EIA ice_electric-2026.xlsx (2026-12-28'de indirildi, son trade date 2026-12-22)"
    url: "https://www.eia.gov/electricity/wholesale/xls/ice_electric-2026.xlsx"
    section: "Mid C, Palo Verde, SP15, NP15 satırları"
  - title: "SPP Markets Public Data Guide and Samples v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "GMTIntervalEnd sütunu"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-190-CD, NP6-788-CD, NP6-905-CD alanları, DSTFlag, repeatHourFlag"
  - title: "EIA Copyrights and Reuse"
    url: "https://www.eia.gov/about/copyrights_reuse.php"
    section: "Kamu malı ve lisanslı içerik ayrımı"
  - title: "18 CFR 35.10b, Electric Quarterly Reports (eCFR, 2026-12-28'de okundu)"
    url: "https://www.ecfr.gov/current/title-18/section-35.10b"
    section: "§35.10b, Order 917 ile değişen dört aylık son tarihler"
  - title: "FERC Order 917, 91 FR 14306 (2026-03-24)"
    url: "https://www.govinfo.gov/content/pkg/FR-2026-03-24/pdf/2026-05709.pdf"
    section: "¶64, s. 14316: yeni süre XBRL-CSV sistemi çalışana kadar uygulanmaz"
  - title: "18 CFR Part 37, FERC OASIS"
    url: "https://www.govinfo.gov/content/pkg/CFR-2025-title18-vol1/xml/CFR-2025-title18-vol1-part37.xml"
    section: "Part 37"
quiz:
  - q: "Trade date 2026-11-01 için tek düğümde PRC_LMP, DAM çekiyorsun. Pacific saatler o sabah PDT'den PST'ye döndü. Sorgu penceresi ve beklenen satır sayısı nedir?"
    choices: ["20261101T07:00 ile 20261102T07:00, 120 satır", "20261101T08:00 ile 20261102T08:00, 120 satır", "20261101T07:00 ile 20261102T08:00, 125 satır", "20261101T07:00 ile 20261102T08:00, 25 satır"]
    answer: 2
    why: "Gün yerel gece yarısında başlar, o an hâlâ PDT'dir, yani 07:00 UTC. Bitiş ertesi gece yarısıdır, artık PST'dir, yani 08:00 UTC. Fark 25 saattir. Saat başına beş LMP_TYPE satırı gelir: 5 × 25 = 125. 120 satır bu günde eksik veri demektir. 25 satır uzun formatı unutur."
  - q: "31 günlük bir ay için tüm düğümlerde PRC_RTPD_LMP ve PRC_INTVL_LMP çekeceksin. İstemci 5 saniyede bir istek atıyor, hata yok. İş ne kadar sürer?"
    choices: ["10 saniye, her rapora bir istek yeter", "62 dakika", "2,07 saat", "24,3 saat"]
    answer: 2
    why: "31 günlük pencere yalnız tek düğüm içindir. Tüm düğümlerde real-time pencere 1 saattir. 744 saat × 2 rapor × 5 s = 7.440 s = 2,07 saat. 62 dakika tek rapordur. 24,3 saat bir yılın iki raporudur. Yeniden denemeler bu süreye eklenir."
  - q: "OASIS isteğin HTTP 200 döndü. İstemcin boş tablo verdi. O gün için ne yazarsın?"
    choices: ["Veri yok diye işaretlerim, çünkü sunucu 200 döndü", "Hata sayarım. ZIP içinde XML hata dosyası ya da rate limit olabilir, beklerim, yeniden denerim, gövdeyi loglarım", "O günü önceki günün satırlarıyla doldururum", "Sürümü bir artırıp yeniden çağırırım"]
    answer: 1
    why: "OASIS'te veri yok yanıtı HTTP 200 ile gelir ve ZIP içinde XML taşır. Rate limit de son denemeden sonra boş sonuca dönebilir. Henüz üretilmemiş rapor ile limit aynı görünür. Boş sonucu depoya veri yok diye yazarsan delik kalıcı olur. version alanı rapora bağlı sabit bir sayıdır, deneme tahtası değildir."
  - q: "EIA-930'da CISO için Ekim 2026 HE12 ortalamaları: Demand 31.193, Forecast 23.624, Net Generation 20.703, Interchange −1.840, Other −7.795 MW. Bir yük modeli öğlen 7.569 MW hata öğreniyor. En makul okuma nedir?"
    choices: ["CAISO öğlen talebini her gün 7,6 GW eksik tahmin ediyor", "CISO öğlen net ihracatçıdır, fark ihracattan gelir", "Solar sütunu bozuktur, fark solardan gelir", "Demand büyük olasılıkla batarya şarjını içerir, Forecast içermez. Hata gerçek değildir"]
    answer: 3
    why: "Üç ölçü aynı büyüklüğü verir: Demand − Forecast 7.569, −(NG − TI − D) 8.650, −Other 7.795 MW. Other şarj saatlerinde negatife döner. Regresyonda eğim −0,969, R² 0,912 çıkar. Interchange negatiftir, yani CISO net ithalatçıdır. Bu okuma çıkarımdır, EIA böyle yazmaz. Ama Demand ile yük modeli kurmak yanlış sonuç verir."
  - q: "EIA'nın ICE dosyasında 2026-10-28 teslimli Mid C Peak satırı: 25.200 MWh, ağırlıklı ortalama 55,20 USD/MWh. Blok 16 saatlik peak ise ortalama akış ve parasal hacim nedir?"
    choices: ["1.050 MW, 1.391.040 USD", "1.575 MW, 1.391.040 USD", "1.575 MW, 1.113.120 USD", "25 MW, 55.200 USD"]
    answer: 1
    why: "25.200 / 16 = 1.575 MW, 25.200 × 55,20 = 1.391.040 USD. 1.050 MW 24 saate böler, ama bu bir peak bloktur. 25 MW sözleşme birimidir, toplam değil. 16 saat varsayımı dikkat ister: Mid C satırlarının 44'ü çok günlük pakettir, onlarda aynı hacim daha çok saate yayılır."
---

Batı'nın verisi tek yerde durmaz. CAISO (California Independent System Operator) California'nın ISO'sudur. WEIM'i (Western Energy Imbalance Market, 15 ve 5 dakikalık çok bölgeli dengeleme piyasası) ve 2026-05-01'den beri EDAM'ı (Extended Day-Ahead Market) da işletir. Üçünün fiyatı aynı depodan, OASIS'ten gelir. Batı'nın önemli bir kısmında ise RTO yoktur. Orada BPA (Bonneville Power Administration) fiziksel veri yayımlar, EIA saatlik bölge verisi derler, Mid-C ve Palo Verde gibi bilateral hub'ların saatlik kamu fiyatı bulunmaz. Bu ders dosyayı indirmeyi değil, indirdiğin dosyaya güvenmeyi öğretir. Batı'nın en kötü hataları sessizdir: boş tablo 200 ile gelir, 25 saatlik gün 24 saate sığdırılır, bir bölgenin talep sütunu batarya şarjını içerir. Hepsini birkaç küçük hesapla yakalarsın.

::: dikkat
**Bu dersin kanıt sınırı.** Ölçüm yapılan ağdan `caiso.com` altındaki hiçbir adres çözülmüyor, 2026-11-01'de de 2026-12-28'de de. Tek bir OASIS raporu canlı denendi: 2026-11-02'de bu deponun `usgrid` istemcisi, ABD'deki bir ağdan, trade date 2026-11-01 için tüm düğümlerin `PRC_LMP` verisini çekti. Öteki CAISO uç noktaları, sütunları ve limitleri `gridstatus` adlı açık kaynak istemcinin kodundan gelir. Kod `e464ba1` commit'inde (2026-11-01) okundu, `fc02dee` commit'inde (2026-12-26) yeniden kontrol edildi. Bu kod API'nin davranışına iyi kanıttır, ama CAISO'nun metni değildir. OASIS Interface Specification ve BPM'ler okunamadı. CAISO tarifesinden yalnız fiyat düzeltme kuralları okundu, 2026-12-28'de başka bir ağdan. BPA, EIA ve ICE sayıları gerçek dosyalardan gelir ve 2026-12-28'de yeniden kontrol edildi. Bu dosyalar kayar, yeniden çekersen başka sayı görebilirsin.

Düşmenin nedeni bilinmiyor. Sekiz hafta arayla iki test aynı sonucu verdiği için ağ filtresi olasıdır. OASIS ve Today's Outlook kullanım koşulları da okunamadı. Canlı çekimin nereden yapılacağı bu yüzden bilinçli verilecek bir karardır, filtre ihtimalini dolanacak bir yol aranmaz. CAISO erişimi yokken kalan üç yol şunlardır: yük ve üretim için EIA-930, SP15 için EIA hub dosyası (NP15 burada zayıftır), anahtarla çalışan barındırılan Grid Status API'si. Bu API'nin koşulları okunmadı. Düğüm LMP'sinin yerini ancak o tutabilir.
:::

## Nasıl çalışır

### Dört katman

| Katman | Sistem | Ne verir | Erişim |
|---|---|---|---|
| CAISO piyasası | OASIS | Fiyat, ancillary service, tahmin, program, transfer, shadow price | Anahtarsız görünür, istemci hiçbir kimlik göndermez |
| CAISO operasyon | Today's Outlook, günlük raporlar | 5 dakikalık sistem talebi, yakıt karışımı, depolama, kesinti | CSV, HTML, XLSX |
| RTO dışı fiziksel | BPA dosyaları, EIA-930 | Yük, üretim, interchange, akış | BPA açık. EIA toplu CSV anahtarsız, API ücretsiz anahtarlı |
| Bilateral fiyat | EIA hub dosyası, FERC EQR | Günlük peak blok endeksi, çeyreklik işlem kaydı | EIA Excel. EQR PUDL üzerinden, anahtarsız |

SPP'nin RTO West'i 2026-04-01'de açıldı. Verisi SPP sistemlerindedir, bu dersin konusu değildir.

İsim çakışmasına dikkat et. CAISO OASIS bir piyasa veri deposudur. FERC OASIS ise 18 CFR Part 37'nin zorunlu kıldığı iletim rezervasyon sistemidir. BPA'nınki OATI ürünü webSmartOASIS'tir. İkisi başka şeylerdir.

### OASIS: tek kapı, çok rapor

OASIS'te her veri seti için ayrı adres yoktur. Tek uç nokta vardır: `oasisapi/SingleZip`, grup raporları için `oasisapi/GroupZip`. İsteği `queryname` (ya da `groupid`), sabit bir `version`, `market_run_id` ve UTC zaman penceresi belirler. Yanıt bir ZIP'tir. İçinde `resultformat=6` ile CSV, `resultformat=5` ile XML olur. Aşağıdaki istek tek satırdır, okunsun diye bölündü:

```text
https://oasis.caiso.com/oasisapi/SingleZip?resultformat=6
  &queryname=PRC_LMP&version=12&market_run_id=DAM
  &startdatetime=20261101T07:00-0000
  &enddatetime=20261102T08:00-0000
  &node=TH_SP15_GEN-APND
```

Aynı market run farklı raporlarda farklı adla geçer. Fiyat sütununun adı da rapora göre değişir. Bu yüzden her rapor için bir eşleme tablosu tutarsın:

| Run | Aralık | Fiyat raporu | `version` | Run kodu | Fiyat sütunu | Pencere: tek düğüm, tüm düğümler |
|---|---|---|---:|---|---|---|
| Day-ahead, IFM (Integrated Forward Market) | Saatlik | `PRC_LMP` | 12 | `DAM` | `MW` | 31 gün, 1 gün |
| FMM (Fifteen-Minute Market) | 15 dk | `PRC_RTPD_LMP` | 3 | `RTPD`. `SLD_FCST`'te `RTM` ile `execution_type=RTPD` | `PRC` | 31 gün, 1 saat |
| RTD (Real-Time Dispatch) | 5 dk | `PRC_INTVL_LMP` | 3 | `RTM`. Transfer ve `PRC_SPTIE_LMP`'de `RTD` | `VALUE` | 31 gün, 1 saat |
| HASP (Hour-Ahead Scheduling Process) | 15 dk | `PRC_HASP_LMP` | 3 | Rapor adı belirler | `MW` | 1 saat |
| RUC (Residual Unit Commitment) | Saatlik | Fiyat raporu yok, program `ENE_SLRS` | 1 | `RUC` | Yok | 31 gün |

Veri uzun formattadır. `LMP_TYPE` sütunu her fiyat için ayrı satır verir: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG`. Satırlar zamana göre sıralı gelmez. Aralık başlangıcının dört yazımı vardır: `INTERVALSTARTTIME_GMT`, `INTERVAL_START_GMT`, `STARTTIME_GMT`, `START_DATE_GMT`. `OPR_HR` ise hour ending'dir, yani saatin bitişiyle numaralanır. 2023-04-21 13:00 GMT başlangıcı Pacific'te 06:00'dır ve `OPR_HR` 7 olur.

Konum kimlikleri önekle okunur. `TH_NP15_GEN-APND`, `TH_SP15_GEN-APND` ve `TH_ZP26_GEN-APND` üç trading hub'dır. `-APND` eki aggregated node, `DLAP_` öneki default load aggregation point anlamına gelir. WEIM düğümleri aynı raporlardadır, örneğin BPA yükü için `ELAP_BPAT-APND`. Resource ID ile PNode ID ise çoğu zaman benzemez: `ARW_2_RTLSNKRD_Z1` kaynağının düğümü `RTLSNKRD_2_Z1GNODE`'dur. Birleştirmeyi metin benzerliğiyle yapma. APNode ile PNode eşlemesi `ATL_PNODE_MAP`'tedir, ama ağırlıklar gridstatus'un okuduğu alanlarda yoktur. Kimlikler de değişir, BPA'nın dosyası kendi değişiklik kaydını taşır.

::: dikkat
**Boş yanıt, veri yok demek değildir.** Veri yoksa OASIS HTTP 200 döner ve ZIP içinde XML hata dosyası verir. gridstatus bunu üç işaretten anlar: `Content-Disposition` başlığı yok, başlıkta `.xml.zip;` var ya da gövdede `.xml` var. Limit aşılırsa HTTP 429 gelir. İstemci üç kez yeniden dener, sonra yalnız uyarı yazar ve boş tablo döner. Yani limit, hazır olmayan rapor ve gerçek boşluk aynı boş tabloyla biter. Bunları XML gövdesi ayırır: gövdede hata kodu ve açıklaması vardır, istemci koduna göre 1000 veri yok, 1015 ise OASIS'in grup dosyasını hâlâ ürettiği anlamına gelir. Her boş sonucu hata say. Yeniden dene, XML gövdesini logla, depoya "veri yok" yazma.
:::

Limitin resmi metni okunamadı. Elimizde yalnız bir kod yorumu var: "OASIS rate-limits ~1 request per 5s". gridstatus bu yüzden OASIS çağrılarında 5, bazı çağrılarda 4 saniye bekler. Taşıma da değişiyor. gridstatus OASIS'i v0.37.0'da (2026-10-22) HTTPS'e aldı. Önceki v0.35.0'da (2026-03-13) sertifika doğrulamasını kapatmak zorunda kalmıştı. Bir kod yorumuna göre macOS üzerinde `urllib` bu sertifika zincirinde hata verir, `requests` çalışır.

### Today's Outlook ve günlük raporlar

**Today's Outlook** 5 dakikalık, sistem düzeyinde CSV dosyalarıdır, düğüm içermez. Adres `www.caiso.com/outlook/current/{file}.csv`, geçmiş günler için `outlook/history/{yyyymmdd}/{file}.csv` biçimindedir. Dosyalar: `fuelsource.csv`, `demand.csv` (`Current demand`), `storage.csv` (`Total batteries`, negatif değer şarjdır), `rtm_forecast_7day.csv` (`Demand`, `Net Demand`, RA kapasite tahmini), `stats.txt`.

Tuzakları şunlardır. CloudFront aynı URL'de önbelleği verir, gridstatus adrese `?_=<epoch>` ekler. İlkbaharda olmayan saat satırı kalır, ama sütunları boş gelir. Dosya sonunda fazladan satır olabilir, gece yarısı satırı ertesi güne ait olabilir. `rtm_forecast_7day.csv`'de `Time` aralık sonudur. "current" dosyası hâlâ önceki günü tutabilir.

**Daily renewable report** HTML'dir, veri JavaScript dizilerinde durur. Önceki günü saat 10:00 PT'de verir. 5 dakikalık solar ve rüzgârı CAISO ve WEIM için ayrı gösterir. Curtailment'ı Economic, SelfSchCut ve OperatorInstruction olarak böler, her biri Local ya da System'dir. Dosya adı `-corrected` ile değişebilir. Eski curtailment PDF'leri 2025-05-31'de bitti. **Daily Energy Storage Report**'taki dizilerde zaman damgası yoktur, zamanı dizinden kurarsın. 23 ve 25 saatlik günlerde bu hata üretir. Nitekim `get_curtailment` 2026-10-01 sonrası raporlarda `AmbiguousTimeError` verdi, ta ki düzeltilene dek.

**Kesintiler isimle yayımlanır.** İstemcinin okuduğu rapor önceki trade date raporudur (`prior trade date report`), 2021-06-17'den başlar ve XLSX'tir, sayfa adı `PREV_DAY_OUTAGES`. Aynı kesinti günler boyu tekrar eder, `OUTAGE MRID` ile `CURTAILMENT START DATE TIME` üzerinden tekilleştir. Dosya adındaki tarih biçimi 2024-05-31'de ve 2025-01-12'den sonra değişti. Toplu görünüm için `AGGR_OUTAGE_SCH_GRP` trading hub ve yakıt bazında saatlik MW verir. Bu ayrıntıların tümü istemci koduna dayanır, CAISO sayfası açılamadı.

**Public bids** `PUB_DAM_GRP` ve `PUB_RTM_GRP` gruplarında durur, 90 gün gecikmeyle yayımlanır, istek başına bir gündür. 90 gün de bir istemci sabitidir, tarife metni okunmadı. İstemcinin raporları arasında birim bazında teslimat öncesi üretim programı bulunamadı. Toplu program için `ENE_SLRS` vardır.

**CMRI** katılımcı sistemidir, kamuya açık değildir. Ayrıntıları doğrulanamadı.

### Fiyat bir kez yayımlanır, sonra düzeltilir

CAISO'da "ön fiyat, sonra kesin fiyat" diye iki etiket görünmez. Sonuç yayımlanır, düzeltme ayrı rapordan gelir: `PRC_CORR_GRP`. Bir trade date için bir istek atarsın. Sütunlar arasında `TRADE_DATE`, `MARKET`, `AFFECTED_AREA`, `CORRECTION_REASON`, `REPORT_GENERATED` vardır. `REPORT_GENERATED` UTC'dir, `TRADE_DATE` ise Pacific günüdür. 2026-12-28'deki son sürüm gridstatus 0.37.0 ikisini de Pacific okur, bu yüzden düzeltme saatleri 7 ya da 8 saat geç görünür. Düzeltme main dalındadır. `HOUR_ENDING` 25, sonbahar saat değişimi gününde tekrar eden 01:00 saatidir. Düzeltme haftalar sonra gelebilir: 2026-10-20'nin day-ahead fiyatları 2026-11-03'te düzeltildi. Çok nedenli bir düzeltme CSV'ye tırnaksız satır sonu koyar ve ayrıştırıcıyı kırar. Trade date 2026-10-13 için bu oldu.

Tarife düzeltme süresini sınırlar: day-ahead fiyatta işlem gününden sonraki üçüncü, real-time fiyatta beşinci iş gününün sonu (§35.2). Yeni katılımcılar pencereyi 10 iş gününe uzatır. Day-ahead'de bu, bir EDAM katılımcısının ilk işlem gününden sonra en çok 180 gün (§33.35), real-time'da bir EIM katılımcısının ilk gününden sonra en çok 90 gün sürer (§29.35). PacifiCorp'un 2026-05-01'den sayılan 180 günü en geç 2026-10-28'de bitti. Portland General Electric 2026-10-01'de başladı, sınırı 2027-03-30'dur. Yukarıdaki 2026-10-20 düzeltmesi tam onuncu iş gününde geldi. Tarife uzun pencerenin her bölgeyi kapsayıp kapsamadığını yazmaz. Pencereden sonra fiyat yalnız FERC kararıyla ya da CAISO zamanında kaydettiği bir işleme hatasını onarırsa değişir: 20 iş günü içinde, bir EDAM ya da EIM bölgesi piyasadan ayrıldıysa 30 iş günü içinde (§35.3).

Düzeltilen değerin `PRC_LMP`'nin üstüne yazılıp yazılmadığı okunamadı. Güvenli varsayım üstüne yazıldığıdır. Backtest yapıyorsan ilk gördüğün kopyayı indirme saatiyle sakla. Tahminlerde de yayın zamanı çoğunlukla verinin içinde yoktur.

Real-time run'lar binding aralığın ötesinde advisory aralıklar da yayımlar. BPA'nın 2018 anlatımına göre her FMM 4 ile 7, her RTD 9 ile 13 advisory aralık verir. Bir forward aralık değeri kesin fiyat değildir.

### WEIM, EDAM ve Markets+: 2026-12-28 durumu

| Yapı | Durum | Veri |
|---|---|---|
| WEIM | 2014'ten beri canlı, Mayıs 2025 itibarıyla 21 BAA. BPA 2022-05-03'te katıldı | OASIS ve CAISO raporları |
| EDAM | 2026-05-01'de PacifiCorp (PACW, PACE) ile açıldı. PGE 2026-10-01'de girdi. 2027 için BANC, LADWP, PNM, TID planlı. Tarihler basından | OASIS, yeni gruplarla |
| Markets+ | Canlı değil. Wave 1 2027-10-01 hedefli, Wave 2 2028-10-01 | Henüz yok, geçmişi sıfır. Operatör SPP olacak |
| BPA | 2026-03-16 önerisi Wave 2'ye girmek ve WEIM'den 2027-10-01 civarında çıkmaktı. Yeni yönetim önerisini gözden geçiriyor. BPA artık taslak kararı 2027 başında planlıyor. Dört seçenek açık: Markets+, EDAM, mevcut durum ya da başka bir yol | Karar bekliyor |
| WEIS | 2026-04-01'de sona erdi | Artık yok |

Bu tablo veri mühendisliği içindir. Bir BA piyasa değiştirince raporları da değişir. 2027-10-01 ve 2028-10-01 tarihlerini şema göçü takvimine yaz.

EDAM'ın başlıca yeni verileri şunlardır: Imbalance Reserve ve Reliability Capacity fiyatları (`DAM_CAP_PRC_GRP`, 2026-05-01'den başlar) ve BA bazında rüzgâr ve solar tahmini (`EDAM_WND_SLR_FORECAST_GRP`, yalnız XML). Transfer verisi `ENE_EIM_TRANSFER_TIE` sürüm 4'tür. Day-ahead sonuçların hedefi 13:00 PT'dir, ama basına göre Mayıs 2026'da birkaç gün bu hedef kaçtı.

### RTO dışı Batı

**BPA** en iyi fiziksel kaynaktır. Dosyalar düz metin ya da Excel'dir, anahtar gerekmez. `baltwg.txt` 7 günlük 5 dakikalık yük ve üretimi verir. `WindGenTotalLoadYTD_2026.xlsx` geçmiş içindir, sayfa 2007'ye kadar gittiğini söyler. Fiyat yoktur. Kapsam yalnız BPA balancing authority'sidir. Transfer ile servis edilen yükler ve Seattle, Tacoma gibi kendi BA'sı olan müşteriler dışarıda kalır. `twndbspt.txt` içindeki `WindBasepoint` ise BPA'nın notuna göre WEIM'in BPA rüzgâr santralleri için verdiği 5 dakikalık dispatch'lerin toplamıdır, tüm bölgenin değil. Kamuya açık nadir WEIM dispatch toplamlarından biridir.

**EIA-930** Lower 48'in BA'larını saatlik verir, 2026 dosyasında 60 BA vardı. Fiyat yoktur. Toplu CSV anahtarsızdır. API ücretsiz anahtar ister ve JSON yanıtta 5.000 satır verir. Dosya yalnız tamamlanmış günleri tutar ve yerel gece yarısında biter. 2026-12-28'de CISO ve BPAT için 26 Aralık'a kadar geliyordu. Kodlar da değişir: `SWPW` ve `BHBA` 2026-04-01'de açıldı, `WACM` ve `WAUW` kapandı.

**Bilateral hub'lar.** Mid-C ve Palo Verde'nin saatlik kamu fiyatı bulunamadı. Kamuya açık kayıt iki parçadır. Birincisi EIA'nın iki haftada bir izinle yeniden yayımladığı ICE günlük endeksidir. 2026 dosyasında peak bloktan başka ürün yoktur. İkincisi FERC EQR'dır (Electric Quarterly Reports). İşlem düzeyinde fiyat taşır, ama dosyalama penceresi çeyrek bitiminden bir ay sonra kapanır (30 Nisan, 31 Temmuz, 31 Ekim, 31 Ocak). Order 917, 18 CFR 35.10b'yi 2026-05-26'dan geçerli olarak dört aya çıkardı, ama FERC uzun pencereyi ancak yeni XBRL-CSV dosyalama sistemi çalışınca uygulayacak ve bunun tarihi belli değil. EQR, PUDL'ın yayımladığı Parquet kopyasından teslim noktası ya da satıcı bazında anahtarsız okunabilir, `federal-veri` dersi bunu anlatır.

ICE dosyasının 2026 istatistikleri, trade date 2025-12-26 ile 2026-10-27 arası:

| Hub | Gün | Günlük ort. MWh | Medyan işlem | Ağırlıklı USD/MWh | Min | Max | Tek işlemli gün |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mid C Peak | 189 | 23.731 | 46 | 35,72 | −0,40 | 130,89 | 0 |
| Palo Verde Peak | 189 | 4.351 | 7 | 34,98 | 2,33 | 100,25 | 9 |
| SP15 EZ Gen DA LMP Peak | 187 | 19.084 | 27 | 32,29 | −2,80 | 87,38 | 1 |
| NP15 EZ Gen DA LMP Peak | 90 | 2.542 | 3 | 40,69 | 5,00 | 85,99 | 21 |

Mid-C'nin hacmi Palo Verde'nin 5,45 katı, medyan işlem sayısı 6,57 katıdır. NP15'te günlerin %23,3'ü tek işlemdir ve 90 günün 36'sında high ile low eşittir. Tek işlemli gün endeks değil, tek bir anlaşmadır. Bir peak blok da solar çukurunu ve akşam rampasını tek sayıda ortalar. Batı'da değeri belirleyen şekli göremez.

Lisans da ayrı bir konudur. EIA verisi kamu malıdır, ama EIA ICE verisini izinle yayımlar ve lisanslı içeriğin korunabileceğini söyler. Yeniden dağıtmadan önce bunu kontrol et.

**WECC** güvenilirlik kuruluşudur, piyasa değildir. Fiyat verisi bulunamadı, ana sitesi scriptlere 403 verdi. **WRAP** (Western Resource Adequacy Program) Western Power Pool'un programıdır, sitesinin çoğu giriş ister. BPA'nın planına göre binding operasyon Kasım 2027'de başlar.

## Hesap

Bu dersin hesapları settlement hesabı değildir, veri doğrulama hesabıdır. Tarife bölümü numarası bu yüzden yok: CAISO Tariff ve BPM'ler okunamadı. Her hesabın dayanağı yanında yazılıdır.

### 1. Operating day'den UTC pencereye ve satır sayısına

OASIS saati UTC ister, `-0000` son eki harfiyen yazılır. Pacific gün ise yerel gece yarısında başlar.

::: formul
$$t^{UTC}_{start}=d+00{:}00-\delta(d),\qquad t^{UTC}_{end}=(d+1)+00{:}00-\delta(d+1)$$

$$H_d=\frac{t^{UTC}_{end}-t^{UTC}_{start}}{1\text{ saat}},\qquad N_{DA}=5\times H_d$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $d$ | Trade date, Pacific takvimi | tarih |
| $\delta(d)$ | O gün yerel gece yarısındaki UTC farkı: PDT −7, PST −8 | saat |
| $H_d$ | Günün saat sayısı: 23, 24, 25 | saat |
| $5$ | `LMP_TYPE` sayısı: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` | satır/saat |
| $N_{DA}$ | Tek düğüm, `PRC_LMP`, `DAM` için beklenen satır | satır |

Dayanak: gridstatus `caiso.py`, istek biçimi ve satır testi. 2026-11-02'de canlı test edildi: trade date 2026-11-01 için 9.656 düğümün her birinde 25 saat vardı. İstemci beş tipi zaten sütunlara çevirdiği için 5 çarpanı istemci koduna dayanır. Bu test day-ahead içindir. Real-time raporda aralık sayısını ve tip sayısını önce ilk dosyadan oku.

Saat alanı piyasaya göre değişir. Aynı birleştirme kodu hepsinde çalışmaz:

| Piyasa | DST bitiş günü | Anahtar | Kanıt |
|---|---|---|---|
| CAISO | GMT alanı `INTERVALSTARTTIME_GMT`, aralığın başı | UTC | İstemci kodu |
| SPP | Fiyat dosyalarında GMT alanı `GMTIntervalEnd`, aralığın sonu | UTC | SPP veri rehberi v36 |
| PJM | `datetime_beginning_utc` | UTC | İstemci kodu |
| NYISO | `Time Zone` sütununda `EDT` gibi değer | Sütun | İstemci kodu |
| ERCOT | `DSTFlag` (NP4-190-CD, NP6-905-CD), `repeatHourFlag` (NP6-788-CD) | Bayrak, adı rapora göre değişir | API tanımı |
| ISO-NE | 25 saat, tekrar eden saat `02X` | Yerel etiket | Dosya okundu |
| MISO | Yıl boyu EST, gün 24 saat | Sabit fark | Dosya okundu |

### 2. Çekim süresi

OASIS bir toplu iş kaynağıdır. Süreyi önceden hesapla.

::: formul
$$N=\left\lceil\frac{D}{W}\right\rceil,\qquad T=N\,(s+p\,r)$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $D$ | Çekilecek dönem | gün ya da saat |
| $W$ | Rapor penceresi, yukarıdaki tablodan | $D$ ile aynı |
| $N$ | İstek sayısı | adet |
| $s$ | İstek başına bekleme, 5 | saniye |
| $p$ | Yeniden denenen istek oranı, varsayım | oran |
| $r$ | Üç denemenin toplam beklemesi: 5 + 5 + 10 = 20 | saniye |
| $T$ | Rapor başına toplam süre, indirme süresi hariç | saniye |

Dayanak: gridstatus `_get_oasis`, `support_date_range`. 5 saniye bir kod yorumudur, CAISO metni değildir. Limitin IP başına olup olmadığı okunamadı. Dosya boyutları da bilinmiyor.

### 3. LMP bileşen kimliği

CAISO'da LMP'nin bir bileşeni daha vardır. Enerji, congestion ve kayba ek olarak GHG (greenhouse gas) satırı gelir. Bu kimlik her çekimde kontrol edilecek satır testidir.

::: formul
$$LMP_{i,t}=MCE_{i,t}+MCC_{i,t}+MCL_{i,t}+MGHG_{i,t}$$
:::

| Terim | `LMP_TYPE` | Anlam | Birim |
|---|---|---|---|
| $MCE$ | `MCE` | Marginal cost of energy | USD/MWh |
| $MCC$ | `MCC` | Marginal cost of congestion | USD/MWh |
| $MCL$ | `MCL` | Marginal cost of losses | USD/MWh |
| $MGHG$ | `MGHG` | Greenhouse gas bileşeni | USD/MWh |

Dayanak: `LMP_TYPE` değerleri gridstatus'ta, toplam ise canlı veride sınandı. 2026-11-02'de trade date 2026-11-01'in 241.400 düğüm-saatinin tümünde 0,01 USD/MWh içinde tuttu. BPA'nın EIM çalıştayı aynı parçaları sayar: enerji, congestion, kayıp ve California yükünü beslemenin GHG uyum maliyeti. Ayrıca WEIM'de CAISO dışındaki düğümlerin negatif GHG değeri taşıyabileceğini söyler. CAISO'nun kendi tanımı, tarife Appendix C, okunamadı. GHG satırı seride bir kırılmadır: gridstatus day-ahead değerin hep 0,0 olduğunu, EDAM'dan beri sayı taşıdığını yazar. İstemci bu sütunu 2026-05-04'e kadar atıyordu, yani eski bir depoda hiç olmayabilir.

### 4. WEIM transfer netleme

::: formul
$$T^{net}_{b,i}=\sum_{k\in b}s_k\,VALUE_{k,i},\qquad s_k=\begin{cases}-1 & DIRECTION_k=\text{I}\\+1 & \text{aksi halde}\end{cases}$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $b$ | BAA, `FROM_BAA` ya da `TO_BAA` | kod |
| $i$ | Aralık, tek `MARKET_TYPE` içinde: `RTD` ya da `RTPD` | zaman |
| $k$ | Satır, `TIE_NAME` bazında | satır |
| $VALUE$ | Transfer miktarı. İstemci MW diye etiketler | MW |
| $DIRECTION$ | `I` import demektir, işareti çevrilir | kod |

Dayanak: gridstatus `ENE_EIM_TRANSFER_TIE` işleyişi, canlı test edilmedi. `RTD` ile `RTPD` satırlarını toplama, aynı transferi iki kez sayarsın.

### 5. Kaynak bazında kullanılabilir kapasite

::: formul
$$A_{r,t}=P^{max}_{r}-C_{r,t}$$
:::

| Terim | Sütun | Birim |
|---|---|---|
| $P^{max}_r$ | `Resource PMAX MW` | MW |
| $C_{r,t}$ | `Curtailment MW` | MW |
| $A_{r,t}$ | Kullanılabilir kapasite, yayımlanmaz, türetilir | MW |

Bu formül bu dersin kendi çıkarma işlemidir, CAISO alanı değildir. Sütun adları istemci kodundan gelir, güncel dosyada sınanmadı.

### 6. EIA-930 dengesi ve CISO'nun şarj farkı

EIA-930'un temel denetimi basittir. Pozitif interchange net ihracattır.

::: formul
$$\text{Fark}_{h}=NG_{h}-TI_{h}-D_{h}$$

$$ND_{h}=F_{h}-Solar_{h}-Wind_{h}$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $NG$ | Net Generation | MWh, saatlik ortalama MW ile aynı |
| $TI$ | Total Interchange, pozitif net ihracat | MWh |
| $D$ | Demand | MWh |
| $F$ | Demand Forecast | MWh |
| $ND$ | Net demand, bu derste forecast yükle hesaplanır | MWh |
| $O$ | Other Fuel Sources | MWh |

Dayanak: EIA-930 dosyası, Temmuz-Ekim 2026, 2026-12-28 kopyasından yeniden hesaplandı. Fark BPAT, PACE, PACW ve AZPS'te neredeyse sıfırdır: medyan 0, p99 en çok 2 MW. CISO'da medyan mutlak fark 1.441 MW, p99 11.479 MW'tır.

CISO'da `Battery Storage` sütunu boştur. EIA'nın tablosu CISO için "Not yet able to report new sources" der. Bataryalar `Other` içinde görünür: Ekim 2026'da $O$'nun saatlik ortalaması −7.795 ile +7.566 MW arasında salınır. Aşağıdaki model bu bulgunun çıkarımdır, EIA böyle yazmaz. $C$ şarj, $L$ şarj dışı yük, $G$ brüt üretim olsun. Fiziksel denge $G-C-TI=L$ ise:

::: formul
$$NG=G-C,\quad D=L+C\quad\Rightarrow\quad \text{Fark}=(G-C-TI)-(L+C)=-C$$
:::

Yani şarj iki kez sayılır: bir üretimden düşer, bir talebe eklenir. Bu okumanın üç bağımsız ölçüsü vardır: $D-F$, $-\text{Fark}$ ve $-O$. Temmuz-Ekim verisinde $O<0$ olan 1.539 saatte $D-F$'nin $O$ üzerine regresyonu eğim −0,969, R² 0,912 verir. $O>1{,}500$ olan 884 saatte medyan $D-F$ −6 MW'tır. Deşarj saatinde talep ile tahmin örtüşür. Desen Kasım ve Aralık'ta da sürdü: eğimler −0,898 ve −0,878.

### 7. BPA örtük net interchange

::: formul
$$NI_t=(VER_t+Hydro_t+Fossil_t+Nuclear_t)-Load_t$$
:::

| Terim | `baltwg.txt` sütunu | Birim |
|---|---|---|
| $VER$ | VER, rüzgâr ve solar gibi değişken kaynaklar | MW |
| $Hydro$ | Hydro | MW |
| $Fossil$ | Fossil/Biomass | MW |
| $Nuclear$ | Nuclear | MW |
| $Load$ | Load, BA yükü | MW |

Dayanak: BPA dosyası. Pozitif sonuç net ihracat demektir. BPA'nın `baltwg3.txt` görünümü ölçülen net interchange'i de verir ve ikisi arasında sabit bir fark vardır: 2026-12-28'de yayımlanan değer 1.768 satırda bu formülün ortalama 41 MW üstündeydi (26 ile 61 MW arası), 2026 yıllık dosyası da aynı medyanı verir. BPA bunu açıklamaz. Yayımlanan sütun varsa onu kullan.

### 8. Hub endeksi ve blok hacmi

::: formul
$$\bar p=\frac{\sum_j p_j\,q_j}{\sum_j q_j},\qquad \text{Notional}=Q\,\bar p,\qquad \overline{MW}=\frac{Q}{16\,n}$$
:::

| Terim | Anlam | Dosya sütunu | Birim |
|---|---|---|---|
| $p_j, q_j$ | Tek işlemin fiyatı ve miktarı, yayımlanmaz | Yok | USD/MWh, MWh |
| $\bar p$ | Ağırlıklı ortalama | `Wtd avg price` | USD/MWh |
| $Q$ | Günlük hacim | `Daily volume MWh` | MWh |
| $n$ | Peak teslim günü sayısı. Batı'da pazar sayılmaz | Teslim başlangıç ve bitiş tarihinden | gün |
| $16$ | Peak blok saati. Veriden okuma: bir günlük hacim hep 400 MWh'nin, iki günlük hacim 800'ün katıdır, 400 = 25 MW × 16 saat | Yok | saat/gün |

Dayanak: EIA toptan veri sayfası. Sayfa endeksi $I=\sum(P\times V)/T$ diye verir ve hacmin yalnız satış tarafını saydığını söyler. Blok büyüklüğü ICE sözleşmesinden değil, veriden çıkarıldı. Sözleşme okunmadı.

::: dikkat
**ICE satırları göründüğü gibi değildir.** Mid C'nin 43 satırı 2 günlük, 1 satırı 3 günlük pakettir. 3 günlük olan 2026-01-03 Cumartesi ile 2026-01-05 Pazartesi arasıdır ve iki peak gün içerir, çünkü 20.800 MWh'si 800'ün katıdır, 1.200'ün değil. Yani bir satır her zaman bir teslim günü değildir. `Change` sütunu önceki satırla farkı 188 Mid C durumunun yalnız 167'sinde verir, onu gün farkı sanma. Satırı olmayan gün çoğunlukla ICE işlemi olmayan gündür, sürekli seri gibi kullanma.
:::

## Örnek

::: ornek
**Bu bir örnektir.** Adım 1 ile 4 kurgudur, çünkü burada gösterilebilecek bir OASIS satırı yok. Bileşen sayıları temsilidir. Adım 5 ile 9 gerçektir: 2026-11-01'de okunan EIA, BPA ve ICE dosyalarından gelir ve 2026-12-28 kopyalarından yeniden hesaplandı. Tüm aritmetik Python ile çalıştırıldı.

Görev: SP15 için trade date 2026-11-01 day-ahead fiyatını çek, doğrula, sonra CAISO erişimi olmayan katmanlarla Batı'nın o haftaki resmini kur.

**Adım 1, pencere.** 2026-11-01 Pacific gece yarısı hâlâ PDT'dir. Ertesi gece yarısı PST'dir.

| Trade date | Başlangıç | Bitiş | $H_d$ | $N_{DA}$ |
|---|---|---|---:|---:|
| 2026-03-08 | `20260308T08:00-0000` | `20260309T07:00-0000` | 23 | 115 |
| 2026-07-15 | `20260715T07:00-0000` | `20260716T07:00-0000` | 24 | 120 |
| 2026-11-01 | `20261101T07:00-0000` | `20261102T08:00-0000` | 25 | 125 |
| 2026-11-02 | `20261102T08:00-0000` | `20261103T08:00-0000` | 24 | 120 |

İstek `TH_SP15_GEN-APND`, `PRC_LMP`, sürüm 12, `DAM` için yukarıdaki 25 saatlik penceredir.

**Adım 2, güvenli ilk çekim.** Yanıtta sırayla şunları kontrol et. ZIP içinde CSV var mı? Satır sayısı 125 mi? `MW` sütunu dolu mu? Satırları `LMP_TYPE`'a göre pivot et ve zamana göre sırala. `OPR_HR`'yi hour ending oku.

**Adım 3, bileşen testi.** Tek saat, temsilî sayılar: MCE 30,00, MCC +4,50, MCL +0,80, MGHG +2,28 USD/MWh.

$MCE+MCC+MCL+MGHG$ = 30,00 + 4,50 + 0,80 + 2,28 = **37,58 USD/MWh**.

Dosyadaki `LMP` 37,58 ise satır geçer. MGHG'yi unutan kod 35,30 bulur ve 2,28 eksik kalır. 2,28 keyfi değildir: Mayıs 2026'da CAISO day-ahead GHG bileşeni ortalama yaklaşık 2,28 USD/MWh idi. Öğle bloğunda 0,14 idi ve o saatlerin %96'sı tam 0'dı. Kaynak bir görüş yazısıdır. Yani bu ortalama saatlere eşit dağılmaz, öğle saatinde sıfır görmek hata değildir.

**Adım 4, tarihçe planı.** $s$ = 5 saniye.

| İş | $D$ | $W$ | $N$ | $T$ |
|---|---:|---:|---:|---:|
| Tek düğüm DA, bir yıl | 365 gün | 31 gün | 12 | 60 s |
| Tüm düğümler DA, bir yıl | 365 gün | 1 gün | 365 | 30,4 dk |
| Tüm düğümler RT, bir rapor, bir yıl | 8.760 saat | 1 saat | 8.760 | 12,17 saat |

FMM ve RTD birlikte 24,3 saat, DA ile 24,8 saat sürer. %2 istek yeniden denenirse ($p$ = 0,02, varsayım) tek RT raporu 8.760 × (5 + 0,02 × 20) = 47.304 s, yani 13,14 saat olur. Hız tavanın dakikada 12, günde 17.280 istektir. Tek sıralı işçi doğal tasarımdır.

**Adım 5, EIA-930 dengesi.** Önce sağlam bir BA: BPAT dosyasının ilk satırı 12.911 − 6.435 = **6.476**. Demand ile aynıdır, fark 0.

Şimdi CISO, Ekim 2026 saatlik ortalamaları, MW. Fark sütunu dosyadaki değerlerle hesaplandı. Yuvarlanmış ortalamalarla yeniden çarpınca en çok 1 MW oynar.

| HE | Forecast | Demand | Net gen | Interchange | Solar | Other | Fark |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 22.022 | 22.895 | 16.707 | −5.634 | −46 | −608 | −554 |
| 9 | 25.196 | 28.350 | 21.509 | −2.618 | 10.428 | −3.175 | −4.224 |
| 12 | 23.624 | 31.193 | 20.703 | −1.840 | 15.953 | −7.795 | −8.650 |
| 16 | 28.549 | 32.015 | 25.863 | −1.579 | 14.452 | −3.427 | −4.574 |
| 19 | 32.317 | 32.184 | 27.173 | −4.831 | 160 | +7.566 | −181 |
| 22 | 29.647 | 29.289 | 24.366 | −5.075 | −45 | +5.395 | +152 |

HE12: 20.703 − (−1.840) − 31.193 = **−8.650 MW**. Denge tutmuyor.

**Adım 6, şarjı üç yoldan tahmin et.** Şarj saatlerinde üç ölçü yan yana gelir, MW:

| HE | $D-F$ | $-\text{Fark}$ | $-O$ |
|---:|---:|---:|---:|
| 9 | 3.154 | 4.224 | 3.175 |
| 12 | 7.569 | 8.650 | 7.795 |
| 16 | 3.466 | 4.574 | 3.427 |

HE12'de üç sayı 7,6 ile 8,7 GW arasındadır. HE19'da ise $O$ +7.566'dır, yani bataryalar deşarj ediyor. Fark −181 MW'a iner, $D-F$ de −133 MW'tır. Model tutarlıdır. Ortalamalar farklı günleri karıştırdığı için bu tablo büyüklük gösterir, kesin şarj vermez.

Düzeltme denemesi: $D+\min(O,0)$. HE12'de 31.193 − 7.795 = 23.398 MW, tahminden 226 MW aşağı. HE9'da 25.175 MW, 21 MW aşağı. HE16'da 28.588 MW, 39 MW yukarı.

**Adım 7, net demand.** Forecast yükle: HE12 23.624 − 15.953 − 1.808 = **5.863 MW**. HE19 32.317 − 160 − 2.019 = **30.138 MW**. Salınım 24.275 MW, yedi saate bölünce 3.468 MW/saat. Bunlar aylık ortalamadır. Aynı hesabı Demand ile yaparsan HE12 13.432, HE19 30.005 MW çıkar. Salınım 16.573 MW'a iner, yani rampa %31,7 küçük görünür.

**Adım 8, BPA.** 2026-11-01 10:15 PST satırı, MW: VER 638, Hydro 4.938, Fossil/Biomass 1.189, Nuclear 1.152, Load 7.699.

(638 + 4.938 + 1.189 + 1.152) − 7.699 = 7.917 − 7.699 = **+218 MW**, net ihracat. 7 günlük dosyada ortalama +373 MW, aralık −1.086 ile +2.174 MW. `baltwg.txt` yalnız 7 gün tutar, bu satır bugün dosyada yok. Yıllık dosya aynı aralığı az farklı, enterpole değerlerle saklar: orada formül +226 MW verir, BPA'nın kendi net interchange sütunu ise +268 MW yazar.

Saat tuzağı aynı gündedir. 7 gün × 288 aralık = 2.016 satır beklersin, dosya 2.028 satır verir. 01:00 ile 01:55 arası 12 etiket `PDT` ve `PST` ile iki kez geçer. Son eki atarsan satırlar çakışır. Yıllık dosyada son ek yoktur, yalnız UTC'li ikinci bir sütun vardır: onu kullan. Dosya 10:24:33'te indirildi, son dolu satır 10:15'ti, yani 9,55 dakika geride. Gelecek satırlar boş olarak önceden ayrılmıştır. Dosya adlarında da gün sırası kullanılır: `BPATdaily3052026.csv`, 2026'nın 305. günü, yani 2026-11-01.

**Adım 9, hub.** Trade date 2026-10-27, teslim 2026-10-28:

| Hub | $\bar p$ USD/MWh | $Q$ MWh | $Q$/400 | $\overline{MW}$ | Notional USD |
|---|---:|---:|---:|---:|---:|
| Mid C | 55,20 | 25.200 | 63 | 1.575 | 1.391.040 |
| SP15 | 37,19 | 14.400 | 36 | 900 | Hesaplanmadı |
| NP15 | 47,53 | 1.600 | 4 | 100 | Hesaplanmadı |
| Palo Verde | 27,83 | 2.400 | 6 | 150 | Hesaplanmadı |

O gün Mid C − Palo Verde = **27,37 USD/MWh**, Mid C − SP15 = 18,01, NP15 − SP15 = 10,34. Tek gün yanıltır: o güne kadar üç hub'ın da işlem gördüğü 187 teslim gününde Mid C − Palo Verde ortalaması yalnız +0,30, SP15 − Palo Verde −7,32 USD/MWh idi. Ortalama da oynar. 2026-12-22'ye kadarki işlemlerle böyle 220 gün var ve iki sayı +3,77 ve −5,53 oluyor. Mid C satırı 57 işlem, Palo Verde satırı 6 işlem taşır. Spreadi ağırlıklandırmadan önce hangi bacağın ince olduğuna bak.
:::

::: dikkat
**CISO'nun Demand sütununu yük diye kullanma.** Bu sütunla eğitilen tahmin modeli öğlen yaklaşık 7.500 MW'lık sahte bir hata öğrenir. Aynı nedenle CISO için ağırlıklı mutlak hata, $\sum\lvert F-A\rvert/\sum A$, %8,17 çıkar ve anlamsızdır. Aynı hesap Ekim 2026'da BPAT için %1,33, PACE için %8,55, NEVP için %9,37, AZPS için %11,04 verir. BPAT'in sayısı o kadar düşüktür ki tahmin sütununun hangi anda üretildiğine bakmak gerekir. Bu dosyadan çıkarılan yakıt karışımı da bataryayı sıfır, Other'ı negatif gösterir. Yük için tahminle tutarlı seriyi ya da CAISO'nun kendi serisini kullan.
:::

## Veride nerede görürsün

::: veri
| Sonuç | Sistem | Rapor ya da dosya | Alan |
|---|---|---|---|
| DA LMP ve bileşenleri | CAISO OASIS | `PRC_LMP`, sürüm 12, `DAM` | `LMP_TYPE`, `MW`, `OPR_DT`, `OPR_HR`, `INTERVALSTARTTIME_GMT` |
| FMM LMP | CAISO OASIS | `PRC_RTPD_LMP`, sürüm 3, `RTPD` | `LMP_TYPE`, `PRC` |
| RTD LMP | CAISO OASIS | `PRC_INTVL_LMP`, sürüm 3, `RTM` | `LMP_TYPE`, `VALUE` |
| Fiyat düzeltmesi | CAISO OASIS | Grup `PRC_CORR_GRP`, sürüm 1 | `TRADE_DATE`, `MARKET`, `CORRECTION_REASON`, `REPORT_GENERATED` |
| WEIM ve EDAM transferi | CAISO OASIS | `ENE_EIM_TRANSFER_TIE`, sürüm 4 | `TIE_NAME`, `FROM_BAA`, `TO_BAA`, `DIRECTION`, `VALUE`, `MARKET_TYPE` |
| IR ve RC fiyatı | CAISO OASIS | Grup `DAM_CAP_PRC_GRP`, sürüm 1 | `MARGINAL_CLEARING_PRICE`, `CAPACITY_PRICE`, `CONGESTION_PRICE`, `LOSS_PRICE` |
| EDAM rüzgâr ve solar tahmini | CAISO OASIS | Grup `EDAM_WND_SLR_FORECAST_GRP`, XML | `BAA_GRP_ID`, `SOLAR`, `WIND` |
| Yük tahmini ve gerçekleşen | CAISO OASIS | `SLD_FCST` | Run: `7DA`, `2DA`, `DAM`, `ACTUAL` |
| Düğüm eşlemesi | CAISO OASIS | `ATL_PNODE_MAP` | `APNODE_ID`, `PNODE_ID` |
| 5 dakikalık talep ve batarya | Today's Outlook | `demand.csv`, `storage.csv` | `Current demand`, `Total batteries` |
| Adlı kesinti | CAISO kesinti raporları | `PREV_DAY_OUTAGES` sayfası | `OUTAGE MRID`, `CURTAILMENT START DATE TIME`, `Resource PMAX MW`, `Curtailment MW` |
| BA dengesi | EIA-930 | `EIA930_BALANCE_2026_Jul_Dec.csv` | Demand, Net Generation, Total Interchange, Forecast, yakıt sütunları |
| BPA yükü ve üretimi | BPA | `Wind/baltwg.txt`, yıllık `Wind/OPITabularReports/WindGenTotalLoadYTD_2026.xlsx` | Load, VER, Hydro, Fossil/Biomass, Nuclear |
| BPA akış yolu ve TTC | BPA | `Paths/icf_data_summary.csv` | 15 dakikalık geniş format |
| Hub endeksi | EIA, ICE | `ice_electric-2026.xlsx` | `Wtd avg price`, `Daily volume MWh`, `Number of trades` |
| İşlem düzeyi satış | FERC EQR | Çeyreklik dosya; PUDL Parquet kopyası | Bkz. `federal-veri` |
:::
