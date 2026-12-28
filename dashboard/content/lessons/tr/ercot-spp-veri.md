---
id: ercot-spp-veri
track: veriye-dokunma
title: "ERCOT ve SPP'den veri çekmek"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "16 TAC §25.506, Publication of Resource and Load Information, Cornell LII kopyası, değişiklik yürürlüğü 2025-05-28"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-506"
    section: "(a), (b), (c), (c)(1), (c)(2), (c)(5), (d)(3)"
  - title: "Federal Power Act, 16 USC §824"
    url: "https://www.law.cornell.edu/uscode/text/16/824"
    section: "(b)(1), (c)"
  - title: "Congressional Research Service, R47862, Electricity Transmission: What Is the Role of the Federal Government?, 2023-12-04"
    url: "https://www.congress.gov/crs_external_products/R/PDF/R47862/R47862.4.pdf"
    section: "PDF s. 5, ERCOT ve FERC yetkisi"
  - title: "ERCOT Public API, Known Limitations"
    url: "https://developer.ercot.com/applications/pubapi/known-limits/"
    section: "Geographic Rate Limiting, 30 istek ve 1,000 dosya sınırı"
  - title: "ERCOT Public API, Using the API"
    url: "https://developer.ercot.com/applications/pubapi/user-guide/using-api/"
    section: "Başlıklar, `archiveDuration`, `misDisplayDuration`"
  - title: "ERCOT Public API, Registration and Authentication"
    url: "https://developer.ercot.com/applications/pubapi/user-guide/registration-and-authentication"
    section: "Token akışı, bir saatlik ömür"
  - title: "ERCOT Public API, Release Notes"
    url: "https://developer.ercot.com/applications/pubapi/relnotes/"
    section: "2024-R11, 2025-R4, 2025-R11"
  - title: "ERCOT Public API, Deprecation Notices"
    url: "https://developer.ercot.com/applications/pubapi/deprecation-notices/"
    section: "RTC+B ile emekli edilen uç noktalar"
  - title: "ERCOT OpenAPI spec, commit b19bdb8, 2026-12-04"
    url: "https://github.com/ercot/api-specs/blob/main/pubapi/pubapi-apim-api.json"
    section: "250 yol. `/np6-905-cd/spp_node_zone_hub`, `/np6-322-cd/sced_system_lambda`, `/np3-965-er/60_sced_smne_gen_res`, `/np3-991-ex/60_cop_all_updates`, `/archive/{emilId}/download`"
  - title: "ERCOT EMIL, NP6-905-CD ürün kartı"
    url: "https://www.ercot.com/mp/data-products/data-product-details?id=NP6-905-CD"
    section: "Ürün kartı alanları, Display Duration. Kartın 2026-10-22 tarihli kopyası 2026-11-01'de okundu, sayfa 2026-12-28'de bu ağa 403 verdi"
  - title: "ERCOT EWS, LMP ve SPP mesajları"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/Market%20LMPs%2C%20SPPs%2C%20Price%20Corrected%20LMPs%20and%20Price%20Corrected%20SPPs/"
    section: "`LMPsPC`, `SPPsPC`, `value1` ve `value2`"
  - title: "ERCOT EWS Document Revisions"
    url: "https://developer.ercot.com/applications/ews/Document%20Revisions/"
    section: "2026-R7, 2026-07-30 ve NPRR1188, 2027-01-28"
  - title: "ERCOT api-specs issue 146, satır deposu boşlukları"
    url: "https://github.com/ercot/api-specs/issues/146"
    section: "2026-10-15 kapanış yorumu"
  - title: "ERCOT api-specs issue 121, ESR 4 saniyelik veri"
    url: "https://github.com/ercot/api-specs/issues/121"
    section: "RTC+B sonrası batarya şarjı"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "Review of Real-Time Market Outcomes, ORDC adder'ının Aralık 2025'te bitişi"
  - title: "SPP Markets Public Data Guide and Samples v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Rapor listesi, FTP yolları, örnek dosyalar"
  - title: "SPP Public Data Access v3, Temmuz 2023"
    url: "https://www.spp.org/Documents/28853/SPP%20Public%20Data%20Access%2020230707.pdf"
    section: "Programatik erişim FTP ile"
  - title: "SPP System Interfaces Stakeholder Reference Guide, Temmuz 2026"
    url: "https://www.spp.org/media/2598/spp-system-interfaces-stakeholder-reference-guide.pdf"
    section: "Public Reports, destek dışı erişim cümlesi"
  - title: "SPP Settlements Public Data Guide v2.11"
    url: "https://www.spp.org/Documents/73981/Settlements_Public_Data_Guide_v2.11_20250602.pdf"
    section: "Public settlement raporları, API yok cümlesi, FTP girişi"
  - title: "SPP Terms & Conditions"
    url: "https://www.spp.org/terms-conditions/"
    section: "Ticari kullanım için yazılı izin"
  - title: "ERCOT Nodal Protocols, Section 4, 2026-12-01"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.5.2(6), s. 4-93: day-ahead fiyatın kesinleşmesi. Başka bir ağdan 2026-12-28'de okundu"
  - title: "ERCOT Nodal Protocols, Section 6, 2026-12-01"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "§6.3(7): real-time fiyatın kesinleşmesi. Başka bir ağdan 2026-12-28'de okundu"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "3.1.1, 4.3.1, 4.3.2, 4.5.3.1, 4.5.4.1, 4.5.11, 7.2.1.1"
  - title: "SPP MMU Quarterly State of the Market, Summer 2026"
    url: "https://www.spp.org/Documents/78052/SPP%20MMU%20QSOM%20Summer%202026.pdf"
    section: "East ve West yük ve fiyatları"
  - title: "SPP RTO Expansion sayfası"
    url: "https://www.spp.org/western-services/rto-expansion/"
    section: "RTO West, 2026-04-01"
  - title: "gridstatus, ercot.py ve spp.py, istemci kodu, ikincil kaynak"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/ercot.py"
    section: "Yaz saati notları, tekrar yayımlanan belgeler, `SPPOriginal` ve `SPPCorrected`"
  - title: "gridstatus CHANGELOG, ikincil kaynak"
    url: "https://github.com/gridstatus/gridstatus/blob/main/CHANGELOG.md"
    section: "2026-08-27 `Capped*` sütunları, 2026-09-01 düzeltme dosyaları"
  - title: "usgrid, bu deponun istemcisi, canlı test 2026-11-02"
    url: "https://github.com/Egecan33/USA_Energy_Market/blob/main/docs/usgrid.md"
    section: "Live test: `spp-da-lmp`, `ercot-spp`"
quiz:
  - q: "`Hub_Definitions.csv` WAUW.NTWK için 48 düğüm veriyor. Ham ağırlıkların toplamı 142.773, ağırlık çarpı LMP toplamı 3,372.4136. Hub fiyatı kaç $/MWh olur?"
    choices: ["3,372.4136", "23.6208", "70.2586"]
    answer: 1
    why: "Protocols 4.5.4.1 ağırlıkların toplamının 1.0 olmasını ister, dosyadaki ham ağırlıklar ise 142.773 eder. Önce normalize et: 3,372.4136 / 142.773 = 23.6208. İlk seçenek bölmeyi atlar. Üçüncü seçenek çarpım toplamını düğüm sayısına böler, oysa payda ağırlık toplamıdır. Yayımlanan değer de 23.6208'dir."
  - q: "2026-11-01 için HB_NORTH noktasından `np6-905-cd` satırlarını çektin ve 96 satır geldi. Ne anlarsın?"
    choices: ["Veri tamdır, çünkü bir gün 96 çeyrek saattir", "Dört satır eksiktir, çünkü o gün 25 saattir ve 100 çeyrek saat beklenir", "Dört satır fazladır, çünkü o gün 23 saattir"]
    answer: 1
    why: "Saatler geri alındığı gün Central saatle 25 saat sürer. N = 60 × 25 / 15 = 100 aralık. Tek nokta için 100 satır beklenir. Tekrar eden saat büyük olasılıkla bir birleştirme adımında düştü ya da iki kopya tek anahtarda ezildi. Bu yüzden `DSTFlag` veya `RepeatedHourFlag` anahtarın parçasıdır."
  - q: "Bugün 2026-11-01. ERCOT'un kaynak bazlı Settlement Metered Net Energy verisinde görebileceğin en yeni teslimat günü hangisidir?"
    choices: ["2026-10-30", "2026-10-02", "2026-09-02"]
    answer: 2
    why: "§25.506(c) kaynak bazlı veriyi 60 takvim günü sonra açar. 2026-11-01 eksi 60 gün 2026-09-02 eder. D+2 yayımları yalnız toplu veridir, kaynak adı taşımaz. Bu yüzden isimli veri davranış modeli kurmaya yarar, yarının üretimini görmeye yaramaz."
  - q: "Gaz endeksi 3.00 $/MMBtu. ERCOT'ta bir aralıkta takas fiyatı 220 $/MWh oldu. §25.506(c)(2) D+7 yayımında hangi teklifleri açar?"
    choices: ["Yalnız 220 $/MWh ve üzerindeki teklifleri", "150 $/MWh ve üzerindeki teklifleri", "O aralıktaki bütün teklifleri"]
    answer: 1
    why: "Eşik 50 × 3.00 = 150 $/MWh. Takas fiyatı eşiği geçtiği için tetik çalışır. Yayım sınırı takas fiyatı değil eşiktir, yani 150 ve üzerindeki teklifler açılır. Takas fiyatı 140 olsaydı D+7 yayımı hiç doğmazdı."
  - q: "ERCOT API'si bir pencere için HTTP 200 ve `totalRecords: 0` döndü. MIS'te aynı gün için dosya görünüyor. Doğru adım hangisidir?"
    choices: ["O gün yayım olmadı diye boş geç", "Satır sayısını arşiv dosyasıyla karşılaştır ve eksik pencereyi arşivden doldur", "429 aldığını varsay ve bir dakika bekle"]
    answer: 1
    why: "2026 Haziran-Ağustos arasında üç satır deposu durdu, API 200 ve sıfır kayıt dönerken MIS yayımlamaya devam etti (issue 146). 200 yalnız isteğin başarılı olduğunu söyler, verinin tam olduğunu söylemez. 429 ayrı bir durumdur ve hız sınırını anlatır. Beklenen satır sayısını hesapla, sapmayı arşivden kapat."
---

ERCOT ve SPP, ABD'nin iki merkezi elektrik piyasasıdır. Veriyi çok farklı yayımlarlar. ERCOT (Electric Reliability Council of Texas, Teksas şebekesinin operatörü) API önceliklidir: tek rapor kataloğu, sabit rapor kimlikleri, ücretsiz anahtarlı bir REST API. Kaynak adlarını, teklif eğrilerini ve metre verisini 60 gün sonra isimle açar. SPP (Southwest Power Pool, FERC'e bağlı bir RTO, yani Regional Transmission Organization) dosya önceliklidir: anonim CSV, FTP, belgelenmiş public REST API yok. Teklifleri 90 gün sonra maskeli açar, kaynak bazlı üretim yayımlamaz. Bu ders iki sistemden veri çekmeyi, hangi verinin hangi gün önüne geleceğini hesaplamayı ve çektiğin sayıyı doğrulamayı öğretir. Durum 2026-12-28 tarihlidir.

::: dikkat
**Ne test edildi, ne edilmedi.** Bu ders ABD dışındaki bir ağda yazıldı ve denetlendi. 2026-12-28'de ERCOT'un veri hostları (`www`, `api`, `data`) burada 403 verdi, `portal.spp.org`, `pubftp.spp.org` ve `transoutage.spp.org` bağlanmadı. ERCOT nedeni kendisi söylüyor: "Currently, regions outside the United States of America are restricted." SPP için böyle bir açıklama bulunmadı. Buradaki sayılar resmî belgelerden, ERCOT'un yayımladığı API spec'inden ve SPP'nin örnek dosyalarından gelir. Bir canlı test var: 2026-11-02'de bu deponun istemcisi ABD'deki bir ağda çalıştı ve 2026-11-01 işletme gününü çekti. SPP day-ahead 40,500 satır verdi (1,620 lokasyon × 25 saat) ve her satır formül 4'teki toplamı sağladı. ERCOT DAM 28,250 satır verdi (1,130 nokta × 25 saat). ERCOT Nodal Protocols bu ağda açılmıyor. Yalnız iki fiyat kesinleşme kuralı okundu, 2026-12-28'de başka bir ağdan; bu yüzden ERCOT fiyat denklemi burada kural olarak verilmez. Engeli aşma yöntemi kullanılmadı.
:::

## Nasıl çalışır

### ERCOT: tek katalog, birkaç kapı

Her şey EMIL'den (ERCOT Market Information List) başlar. EMIL, Protocols ve bağlayıcı belgelerin gerektirdiği ürünleri listeler. Her ürünün bir EMIL ID'si (`np6-905-cd`) ve sayısal bir Report Type ID'si vardır. Kartta üretim sıklığı, ilk çalışma tarihi, dayandığı kural, kanal, dosya türü ve Display Duration yazar. Ürünlere üç kapıdan ulaşırsın.

| Kapı | Adres | Erişim | Biçim |
|---|---|---|---|
| Public MIS (Market Information System) | `www.ercot.com/misapp/GetReports.do?reportTypeId=<id>` | Hesap yok, ABD IP'si gerekir | CSV veya XML içeren zip |
| Public API | `api.ercot.com/api/public-reports` | Ücretsiz hesap, anahtar ve token, ABD IP'si | JSON satır, ayrıca aynı zip dosyaları |
| Data Access Portal | `data.ercot.com` | API'nin web yüzü, ABD IP'si | Ürün sayfaları |

Belgeler `developer.ercot.com` adresindedir ve bu host ABD dışından da açıldı. Toplayıcının kendisi ABD adresinden çalışmak zorundadır.

MIS'te programatik yol iki adımdır. Önce `IceDocListJsonWS?reportTypeId=<id>` ile belge listesini al, sonra `mirDownload?doclookupId=<docId>` ile indir.

API'de her çağrı iki başlık ister: `Ocp-Apim-Subscription-Key` ve `Authorization: Bearer <id token>`. Anahtarı API Explorer'da hesap açıp "Public API" ürününe abone olarak alırsın. Token'ı `ercotb2c.b2clogin.com` adresine kullanıcı adı ve parolayla POST ederek alırsın. Token bir saat yaşar ve yenilenmez, süresi bitince yeniden POST edersin.

Çağrı biçimi `/{emilId}/{artifact}`'tır. `/{emilId}` o ürünün artifact'lerini, `/archive/{emilId}` geçmiş dosyaları, `/` bütün ürünleri listeler. Toplu indirme `/archive/{emilId}/download` adresine `{"docIds":[...]}` gövdesiyle POST edilir. `/bundle/{emilId}/download` aynı gövdeyi alır ve toplu paketi verir. Bir satır çekimi şöyle görünür; parametre adları spec'ten, nokta adı örnektir:

`GET /np6-905-cd/spp_node_zone_hub?deliveryDateFrom=2026-10-30&deliveryDateTo=2026-10-30&settlementPoint=HB_NORTH&size=100000`

Üyelere özel kanallar ayrıdır. EWS, dijital sertifika isteyen bir SOAP servisidir ve kamuya açık değildir. Yine de EWS mesaj sayfaları açıktır ve alan tanımı için işe yarar. Python tarafında en geniş istemci `gridstatus`'tur (0.37.0, 2026-12-28'de hâlâ son sürüm). 90 günden eski tarihler için arşive geçer, kodu bu eşiğin ürüne göre değişebildiğini not eder.

| Süreç | Rapor | Sıklık |
|---|---|---|
| Day-Ahead Market (DAM) | `NP4-190-CD` DAM Settlement Point Prices | Her DAM çalışması |
| SCED (Security-Constrained Economic Dispatch) | `NP6-788-CD` LMP, `NP6-322-CD` system lambda | Her SCED, normalde 5 dakika |
| 15 dakikalık uzlaştırma aralığı | `NP6-905-CD` Settlement Point Prices | 15 dakika, "SCED LMP'lerinden üretilir" |
| QSE'lerin COP gönderimleri | `NP3-991-EX` | Günlük, 60 gün gecikmeli |

QSE (Qualified Scheduling Entity), ERCOT ile işlem yapan planlama birimidir. COP (Current Operating Plan), QSE'nin kaynakları için verdiği işletme planıdır.

### SPP: dosya ağacı

SPP'de ana sistem Portal'dır: `portal.spp.org`. Rehber sürüm 36 (2026-09-17) üretim listesinde 63 rapor ve 21 grafik sayar. Hesap gerekmez. Programatik yol SPP'nin kendi cümlesiyle FTP'dir: "Programmatic (API) access to public data is via FTP". Adres `ftp://pubftp.spp.org`, kullanıcı `anonymous`. Şifre belgeye göre değişir: Data Guide boş bırak der, Settlements rehberi ise web tarayıcısında boş, programatik erişimde e-posta adresi ister. Adres vermen gerekirse kişisel adres değil, rol adresi kullan. Temmuz 2026 arayüz rehberi aynı kanala "UI, sFTP" der, metni "FTP" der. Hangisinin kabul edildiğini host üzerinde dene.

Portal'ın `file-browser-api` yolu vardır ve `gridstatus` onu kullanır. Bu yol belgelenmemiştir. SPP resmî arayüz dışı erişimi "neither supported nor encouraged" diye niteler. Settlement raporları için de "there are no API methods" der.

| Saat, CPT | Adım | Public çıktı |
|---|---|---|
| D-1, 09:30'a kadar | Day-Ahead teklifleri kapanır | Yok. Teklifler D+90'da maskeli |
| D-1, 13:00'a kadar | Dispatch çözümü, ardından pricing çözümü | `DA-LMP-SL`, `DA-LMP-B`, `DA-MCP`, `DA-MC` |
| D-1, 13:45'e kadar | Day-Ahead RUC başlar (RUC, Reliability Unit Commitment) | `Headroom-Floorroom` |
| Her 5 dakika | RTBM SCED (RTBM, Real-Time Balancing Market) | `RTBM-LMP-SL`, `RTBM-LMP-B`, `RTBM-MCP`. Aralık bitmeden yaklaşık 5 dakika önce |
| D sonrası | Günlük toplamalar | `RTBM-LMP-DAILY-*`, `FUEL-ON-MARGIN`, `RTBM-MC` |
| D+90 | Maskeli teklifler | `DA-ENERGY-OFFERS`, `RTBM-ENERGY-OFFERS` |

CPT, Central Prevailing Time demektir. SPP'nin SCED'i iki çözüm üretir. MW miktarı dispatch çözümünden, fiyat pricing çözümünden gelir. Bu yüzden MW ile fiyatı tek optimizasyonun iki yüzü sanma.

### Neden iki farklı veri rejimi var

Federal Power Act eyaletler arası ticaretteki iletimi ve toptan satışı kapsar, yalnız tek eyalet içinde iletim yapan tesisleri dışarıda bırakır (§824(b)(1)). ERCOT komşularıyla senkron olmayan kendi şebekesini işletir, bu yüzden satışları ve iletimi FERC yetkisinin büyük bölümünün dışında kalır (Congressional Research Service, R47862). Sonuç açık: ERCOT'un yayım görevi Teksas kuralından gelir, SPP'ninki FERC tarifesinin içindedir. FERC çapındaki bir veri reformu ERCOT'a kendiliğinden ulaşmaz.

| Konu | ERCOT | SPP |
|---|---|---|
| Veri kuralını koyan | PUCT (Public Utility Commission of Texas) | FERC, SPP Tariff üzerinden |
| Belge | 16 TAC §25.506, Nodal Protocols | Tariff Attachment AE, Marketplace Protocols |
| Değişiklik yolu | PUCT kuralı, NPRR (Nodal Protocol Revision Request), ERCOT yönetimi | FERC başvurusu, Revision Request |
| Teklifler | Toplu D+2, isimli D+60 | Maskeli D+90 |
| Kaynak bazlı metre | D+60, 15 dakika | Yayımlanmaz |
| Kaynak bazlı plan | COP, D+60, durum ve limit | Yayımlanmaz |
| Geç fiyat düzeltmesi | Fiyat 2. iş günü kesinleşir: day-ahead 10:00'da, real-time 16:00'da (Protocols §4.5.2(6), §6.3(7)). Sonrasında yalnız ERCOT Board değiştirebilir, piyasa 30 gün içinde uyarıldıysa. Düzeltmeler ayrı ürünlerden gelir | 5 iş günü sonrası FERC onayı |

Teslimattan önce kamu yalnız toplu veri görür. ERCOT'ta bunlar `NP3-763-CD` Short-Term System Adequacy Report ve `NP3-233-CD` Hourly Resource Outage Capacity raporlarıdır. Bu ders için okunan hiçbir ERCOT veya SPP raporu teslimat öncesi birim bazlı üretim planı vermez.

ERCOT'un COP dosyası plan değil, durum ve limit taşır. 2026-12-04 tarihli spec'te `NP3-991-EX` alanları QSE, kaynak, tarih, saat, durum, HSL, LSL, acil durum limitleri, yan hizmet alanları ve depolama için en az, en çok ve saat başı planlanan şarj durumudur (SOC, state of charge). MW programı alanı yoktur. HSL (High Sustained Limit) ve LSL (Low Sustained Limit) kaynağın üst ve alt işletme sınırıdır.

Toplu veri D+2'de bile isim taşımaz. Kaynak bazlı metre verisi Settlement Metered Net Energy (SMNE) dosyasıdır, `NP3-965-ER` içinde 15 dakikalık gelir. MW planına en yakın türetim DAM Awarded Quantity (`NP3-966-ER`) artı SCED çıktısıdır (`NP3-965-ER`). O da 60 gün sonra gelir.

### Tarihsel kırılmalar

Çok yıllı boru hattı bu tarihlerde şema kırılması görür.

| Tarih | Olay | Veriye etkisi |
|---|---|---|
| 2025-05-28 | §25.506(d) değişikliği yürürlükte | Kaynak bazlı forced outage (zorunlu arıza) ve derate (kapasite düşümü) verisi |
| 2025-12-05 | ERCOT RTC+B canlı (Real-Time Co-optimization Plus Batteries) | 28 ürün API'ye eklendi, 5 ürün yalnız tarihsel. ORDC (Operating Reserve Demand Curve) adder'ı bitti. Depolama yeni dosyalarda tek `ESR` (Energy Storage Resource) satırıdır. Batarya şarjı talep dışına çıktı |
| 2026-04-01 | SPP RTO West canlı, WEIS (Western Energy Imbalance Service) bitti | `BAA` değerleri `SPP` ve `SWPW`. Doğu ve Batı iki ayrı enerji fiyatı |
| 2026-07-30 | EWS 2026-R7 | Düzeltme raporunda `RTORPA` sütunları kalktı, `SOGLMPsPC` mesajında `DSTFlag` yerine `RepeatedHourFlag` geldi. İstemci günlüğü aynı ad değişikliğini 2026-09-01'den itibaren bara LMP düzeltme raporunda bildirir |
| 2026-08-28 | NPRR1290 ve NPRR1323 | SCED system lambda (`NP6-322-CD`), bara LMP (`NP6-787-CD`) ve SCED rezerv fiyatı (`NP6-332-CD`) raporlarında fiyat sütunu `Capped*` oldu, uncapped değer eklendi. Alan adları 2026-12-04 spec'indedir. Tarih ERCOT'un yürürlük tarihidir ([NPRR1290 Phase 2](https://www.ercot.com/mktrules/issues/NPRR1290), [NPRR1323](https://www.ercot.com/mktrules/issues/NPRR1323)); istemci günlüğü 2026-08-27 yazar. İki değerin yalnız Value of Lost Load üstünde ayrıldığı bilgisi istemci günlüğünden gelir. Settlement point fiyat raporlarının adları değişmedi |
| 2027-01-28, planlı | NPRR1188 | `EnergyBidCurve`, `RTMEnergyBid`'in yerini alır |
| 2027-10, hedef | SPP Markets+ | Ayrı Batı piyasası, public verisi henüz yok |

## Hesap

Bu dersin hesabı fiyat üretmez. Şu dört soruyu sayıya çevirir: veri ne zaman gelir, kaç satır gelmeli, kaç istek gerekir, gelen sayı doğru mu.

### 1. Yayım tarihi ve saklama penceresi

::: formul
$$t_{pub}(D) = D + L$$

$$t_{now} - t_{pub} \le R$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $D$ | Teslimat günü (Operating Day) | tarih | §25.506, SPP Data Guide |
| $L$ | Yayım gecikmesi | gün | Aşağıdaki tablo |
| $t_{pub}$ | Yayım günü | tarih | Türetilmiş |
| $t_{now}$ | Bugün. İkinci eşitsizlik doğruysa dosya hâlâ MIS'tedir | tarih | Türetilmiş |
| $R$ | Display Duration | gün | EMIL ürün kartı |

| Gecikme $L$ | ERCOT, §25.506 | SPP |
|---|---|---|
| 0 | LMP ve fiyatlar, çalışma başına | RTBM LMP, aralık bitmeden önce |
| 2 | Toplu teklif eğrileri, çıktı, gerçek yük, temizlenen teklifler (`NP3-906-EX`, `NP3-907-EX`, `NP3-908-ER`, `NP3-909-ER`, `NP3-910-ER`, `NP3-911-ER`) | Yok |
| 3 | Aralık başına en yüksek fiyatlı seçilen teklif, kuruluş adıyla (`NP3-914-EX`, `NP3-915-EX`, `NP3-916-EX`, `NP3-257-EX`). Ayrıca `NP1-346-ER` | Yok |
| 7 | Eşiği geçen teklifler (`NP3-987-EX`), kuruluş adıyla | Yok |
| 60 | Teklif eğrileri, kaynak çıktısı, dinamik programlar, State Estimator akışları, isimli (`NP3-965-ER`, `NP3-966-ER`, `NP3-991-EX`) | Yok |
| 90 | Yok | Teklifler, maskeli |

Kuralda dört gecikme de takvim günüdür: D+2 (b)'de, D+3 (c)(1)'de, D+7 (c)(2)'de, D+60 (c)'de yazar. D+7, teklifin ait olduğu günden sayılır. §25.506 raporları ada ve zamana göre eşleştirildi. ERCOT'un kendi eşleştirme belgesi bulunamadı.

§25.506(d) ayrı bir saattir. Forced outage veya derate bittikten sonra en geç üçüncü iş gününde kaynak adı, mevsimsel kapasite, arıza sırasındaki kullanılabilir MW, etkin MW düşüşü, başlangıç, beklenen ve gerçek bitiş ile neden yayımlanır. `NP1-346-ER` uygulamada süren arızayı da gün başına D+3'te gösterir. Bu kadans istemci kodundan gelir, ERCOT'un sayfası açılamadı.

| EMIL ürünü | MIS Display Duration $R$ |
|---|---|
| `np6-788-cd` | 5 gün |
| `np6-905-cd` | 7 gün |
| `np4-190-cd` | 31 gün |
| 60 günlük açıklama ürünleri | 1,462 gün |

Bu dört değer 2026-11-01'de okunan ürün kartlarından gelir. Aynı sayı API'nin ürün listesinde `misDisplayDuration` alanıdır, oradan oku. ERCOT'un API rehberinde örnek ürün (`NP3-233-CD`) `misDisplayDuration: 31` ve `archiveDuration: 2555` gün gösterir. Sürüm notu "en az yedi yıl" der.

SPP'de ayrı bir yayım saati daha vardır. Statement'lar (uzlaştırma ekstresi) özeldir, ama fiyatın ne zamana kadar değişebileceğini gösterir.

| Olay | Gün | Kural, Protocols 121 |
|---|---|---|
| Metre verisi son, öğlen | 4, 48, 110. 4. gün Cumartesi veya Pazar ise önceki Cuma | 4.5.11 |
| Statement S7, S53, S120 | 7, 53, 120 veya sonraki iş günü | 4.5.11 |
| Resettlement sınırı | 330. Tariff üst sınırı 365 | 4.5.11 |
| Geç fiyat düzeltmesi için FERC onayı | Beşinci iş günü 17:00'den sonraki bildirim | 7.2.1.1 |

Bu satırlar, 2026-12-28'de yürürlükte olan Protocols 121'den (2026-11-03) okundu.

### 2. Beklenen satır sayısı

::: formul
$$N(d) = \frac{60 \times H(d)}{\Delta t}$$

$$E(d) = N(d) \times S$$

$$\text{Eksik}(d) = E(d) - \text{totalRecords}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $H(d)$ | Yerel günün saat sayısı: 23, 24 veya 25 | saat | Central saat. SPP Data Guide, ERCOT `DSTFlag` |
| $\Delta t$ | Aralık uzunluğu | dakika | ERCOT 15, SPP RTBM 5, day-ahead 60 |
| $N(d)$ | Gündeki aralık sayısı | adet | Türetilmiş |
| $S$ | Çektiğin fiyat noktası sayısı | adet | `NP4-160-SG`, `SL_to_Pnode_to_Zone_with_Area.csv` |
| $E(d)$ | Beklenen satır | adet | Türetilmiş |
| `totalRecords` | API'nin bildirdiği satır | adet | ERCOT yanıtı, `_meta` bloğu |

### 3. API istek bütçesi

::: formul
$$C_{indir} = \left\lceil \frac{F}{1000} \right\rceil$$

$$C_{liste} = \left\lceil \frac{F}{n} \right\rceil$$

$$T_{min} = \left\lceil \frac{C_{indir} + C_{liste}}{30} \right\rceil$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $F$ | Çekilecek arşiv dosyası | adet | Yıl başına çalışma sayısı |
| 1000 | İndirme başına dosya sınırı | dosya | Known Limitations |
| $n$ | Listeleme sayfasındaki kayıt | kayıt | Varsayım, `size` parametresi |
| 30 | Dakikadaki istek sınırı. Aşınca `429` | istek/dakika | Known Limitations |
| $T_{min}$ | İstek sınırının zorladığı en kısa süre. İndirme süresini içermez | dakika | Türetilmiş |

SPP'de karşılığı yoktur. Rehber hız sınırı belirtmez ve bu test edilemedi. SPP'de bütçeyi disk belirler.

### 4. SPP fiyatını doğrulamak

ERCOT'ta bu kontrol kurulamaz. API spec'indeki ERCOT fiyat raporlarında bileşen sütunu yok ve Protocols'taki fiyat denklemi bu ders için okunmadı. SPP her satırda bileşenleri verir, bu yüzden iki özdeşlik kurabilirsin.

::: formul
$$LMP_i = MEC_b + MLC_i + MCC_i$$

$$MLC_i = -MLSF_i \times MEC_b$$

$$MCC_i = -\sum_k Sens_{ik} \times SP_k$$

$$P_{hub} = \sum_k W_k \, LMP_k = \frac{\sum_k w_k \, LMP_k}{\sum_k w_k}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $LMP_i$ | PNode $i$'nin fiyatı (Locational Marginal Price) | \$/MWh | Protocols 4.5.3.1 |
| $MEC_b$ | Marginal Energy Component, BAA $b$ için. Referans baradaki LMP | \$/MWh | 4.5.3.1 |
| $MLC_i$ | Marginal Loss Component | \$/MWh | 4.5.3.1 |
| $MCC_i$ | Marginal Congestion Component | \$/MWh | 4.5.3.1 |
| $MLSF_i$ | Kayıp duyarlılığı, $\partial Loss / \partial P_i$ | MW/MW | 4.5.3.1 |
| $Sens_{ik}$ | Kısıt $k$ akışının $P_i$'ye duyarlılığı | MW/MW | 4.5.3.1 |
| $SP_k$ | Kısıt $k$'nın shadow price değeri | \$/MWh | 4.5.3.1 |
| $W_k$ | Toplamı 1.0 olan sabit hub ağırlığı | oran | 4.5.4.1 |
| $w_k$ | `Hub_Definitions.csv` içindeki ham ağırlık | oran | Data Guide v36 |

BAA, Balancing Authority Area demektir. PNode, fiyatlanan düğümdür. Settlement Location ise uzlaştırma noktasıdır. Protocols 4.5.4.1 ağırlıkların toplamının 1.0 olmasını ister, dosyadaki ham ağırlıklar ise toplamaz. Normalizasyon adımı bu yüzden gerekir.

### 5. D+7 tetiği

::: formul
$$T = 50 \times G$$

$$P_{takas} > T \;\Rightarrow\; p_{teklif} \ge T$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $G$ | Gaz fiyat endeksi | \$/MMBtu | §25.506(c)(2) |
| $T$ | Tetik değeri | \$/MWh | §25.506(c)(2) |
| $P_{takas}$ | Takas fiyatı. $T$'yi geçerse tetik çalışır | \$/MWh | §25.506(c)(2) |
| $p_{teklif}$ | D+7'de açılan teklifin fiyatı | \$/MWh | §25.506(c)(2) |

### 6. Düzeltilmiş seri

ERCOT orijinal ve düzeltilmiş değeri yan yana verir. Elindeki seri düzeltmeyle güncellenir.

::: formul
$$P^{*}_{s,t} = \begin{cases} P^{c}_{s,t} & \text{if corrected, latest PriceCorrectionTime} \\ P^{o}_{s,t} & \text{otherwise} \end{cases}$$

$$\Delta \bar{P} = \frac{P^{c} - P^{o}}{N(d)}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $s, t$ | Settlement Point ve aralık | kimlik | `NP6-905-CD` |
| $P^{o}$ | `SPPOriginal`, EWS'te `value1` | \$/MWh | `NP4-197-M`, EWS `SPPsPC` |
| $P^{c}$ | `SPPCorrected`, EWS'te `value2` | \$/MWh | Aynı |
| $P^{*}$ | Kullanacağın değer: düzeltme varsa en sonuncusu, yoksa orijinal | \$/MWh | Türetilmiş |
| $\Delta \bar{P}$ | Tek düzeltmenin günlük basit ortalamaya etkisi | \$/MWh | Türetilmiş |

SPP'de bu formül uygulanamaz. Düzeltilen fiyatlar için "flagged by SPP" denir, sonuç olağan indirilebilir dosya biçiminde verilir. Ama dosyalarda sürüm sütunu bulunmadı. Düzeltilmiş dosyanın FTP'de üstüne mi yazıldığı, yeni ad mı aldığı görülemedi. Bu yüzden yakın günleri yeniden indir ve checksum karşılaştır. Tahmini fiyatlı aralıkları `ESTIMATED_PRICES_YYYYMM.csv` listeler.

## Örnek

::: ornek
**Sayıların türü.** A ve B bölümündeki fiyatlar SPP'nin yayımladığı örnek dosyalardan gelir. 2026-01-30 tarihli dosyalarda `SWPW` satırı var, RTO West ise 2026-04-01'de başladı. Yani bu dosyalar test ortamındandır, biçim örneğidir, piyasa geçmişi değildir. C ve D bölümleri gerçek takvim kurallarını kullanır. E, F ve G bölümlerindeki fiyat ve varsayımlar örnektir. Bütün hesaplar Python ile çalıştırıldı.

**A. Bir PNode satırını doğrula.** Örnek dosya, day-ahead, saat bitişi 01:00, 2026-01-30, düğüm `CSWS112_WGORLD1`.

| Adım | Hesap | Sonuç |
|---|---|---:|
| 1. Bileşen toplamı | 26.9317 + 0.2877 + 22.5090 | **49.7284** \$/MWh |
| 2. Yayımlanan LMP ile fark | 49.7284 - 49.7284 | 0.0000 |
| 3. Örtük kayıp faktörü | -0.2877 / 26.9317 | -0.01068 |

Üçüncü satırın anlamı: burada 1 MW enjeksiyon kaybı yaklaşık 0.011 MW düşürür. Dosyadaki 215,928 bara satırının tamamında aynı test dört ondalıkta hiç fark vermedi. O saatte MEC Doğu'da 26.9317 veya 26.9318, Batı'da 23.4504 veya 23.4505'tir. İki alan arasındaki fark \$3.4813'tür.

**B. Hub fiyatını yeniden kur.** Aynı saat, `DA-LMP-B` ve `Hub_Definitions.csv`. Fark = yeniden hesap eksi yayımlanan.

| Hub | BAA | Düğüm | $\sum w$ | $\sum w \times LMP$ | Yeniden hesap | Yayımlanan | Fark |
|---|---|---:|---:|---:|---:|---:|---:|
| SPPSOUTH_HUB | SPP | 460 | 460.000 | 15,191.1545 | 33.0242 | 33.0242 | 0.0000 |
| SPPNORTH_HUB | SPP | 449 | 449.000 | 10,935.7691 | 24.3558 | 24.3558 | 0.0000 |
| WRHUB24 | SPP | 44 | 100.000 | 2,261.8192 | 22.6182 | 22.6182 | 0.0000 |
| WAUW.NTWK | SWPW | 48 | 142.773 | 3,372.4136 | 23.6208 | 23.6208 | 0.0000 |
| KCPL_GMOC_HUB | SPP | 523 | 6,979.686 | 169,782.514 | 24.3252 | 24.3261 | -0.0009 |
| WAUE.NTWK | SPP | 654 | 805.565 | 20,396.3324 | 25.3193 | 25.3317 | -0.0124 |

Dört hub tam tutar. Son ikisi az sapar, WAUE.NTWK yüzde 0.049 ile en büyük farktır. Neden saatlik ağırlık değişimi mi, tanım dosyasının fiyatlananla aynı olmaması mı, kurulamadı. Sapmayı hata sayma, ama sessizce de geçme.

Normalizasyonu atlamanın etkisini küçük bir örnekle gör (örnektir). Üç düğüm, ham ağırlıklar 50, 30 ve 20, LMP'ler \$20, \$30 ve \$80. Çarpım toplamı 3,500. Ağırlık toplamı 100. Hub fiyatı 3,500 / 100 = **\$35.00**. Basit ortalama \$43.33 verir ve yanlıştır. Ağırlık toplamına bölmezsen 3,500 çıkar.

**C. Hangi gün neyi görürsün.** Teslimat günü 2026-09-02.

| Veri | Gecikme | Tarih |
|---|---|---|
| ERCOT toplu teklif | D+2 | 2026-09-04, Cuma |
| ERCOT en yüksek seçilen teklif | D+3 | 2026-09-05, Cumartesi |
| ERCOT tetikli teklif, tetik çalışırsa | D+7 | 2026-09-09, Çarşamba |
| ERCOT isimli teklif ve SMNE | D+60 | 2026-11-01, Pazar |
| SPP maskeli teklif | D+90 | 2026-12-01, Salı |

Tersinden bak. 2026-11-01'de ERCOT'un en yeni isimli günü 2026-09-02'dir, SPP'nin en yeni teklif günü 2026-08-03'tür.

Arıza saati: forced outage Cuma 2026-10-30'da biterse, son yayım günü üçüncü iş günü olan Çarşamba 2026-11-04'tür (arada resmî tatil yoksa).

Saklama: 2026-11-01'de 2026-10-20 fiyatlarını arıyorsun. Fark 12 gün. Toplayıcının durduğunu varsay ve yayımı aynı gün say. `np6-788-cd` (5 gün) ve `np6-905-cd` (7 gün) MIS'ten düşmüştür, `np4-190-cd` (31 gün) durur. Gerisini API arşivinden alırsın. Bugün yayımlanan 60 günlük dosya MIS'te 1,462 gün sonra, 2030-11-02'ye kadar kalır.

SPP saati: işletme günü Perşembe 2026-10-15 olsun. Beşinci iş günü 2026-10-22'dir, bu tarihte 17:00'den sonraki düzeltme bildirimi FERC onayı ister. S7 2026-10-22, S53 2026-12-07, S120 2027-02-12'de yayımlanır. 330. gün 2027-09-10, Tariff sınırı 365. gün 2027-10-15'tir.

**D. Bir günde kaç satır.** Central saat ile hesap.

| Gün | $H$ | SPP RTBM, 5 dk | ERCOT, 15 dk | Day-ahead, 60 dk |
|---|---:|---:|---:|---:|
| 2026-03-08, ileri alma | 23 | 276 | 92 | 23 |
| 2026-07-01, normal | 24 | 288 | 96 | 24 |
| 2026-11-01, geri alma | 25 | 300 | 100 | 25 |

HB_NORTH için 2026-11-01'de $E = 100 \times 1 = 100$ satır beklersin. 96 geldiyse dört satır kayıptır. Tam yıl 2026'da 8,760 saat vardır: 35,040 çeyrek saat, 105,120 beş dakika.

SPP dosya hacmi için ölçülen tek günlük boyutları yıla çevir (örnek dosyalar, yaklaşık).

| Dosya | Bir gün | 365 gün |
|---|---:|---:|
| `RTBM-LMP-DAILY-BUS` | 248.7 MB | 90.8 GB |
| `RTBM-LMP-DAILY-SL` | 49.8 MB | 18.2 GB |
| `DA-LMP-B` | 20.6 MB | 7.5 GB |
| `RTBM-ENERGY-OFFERS` | 32.3 MB | 11.8 GB |
| Toplam | | 128.3 GB |

Satır sayısı da tutarlı. `DA-LMP-B`: 215,928 / 24 = 8,997 bara. RTBM bara dosyası: 8,997 × 288 = 2,591,136, ölçülen 2.59 milyon satırla uyuşur.

**E. ERCOT arşivinden bir yıl indir (örnek).** 2025 yılı, 8,760 saat. Varsayımlar: her çalışma bir dosya üretir, SCED tam 5 dakikada bir çalışır, listeleme sayfası $n$ 1,000 kayıttır.

| Ürün | $F$ | $C_{indir}$ | $C_{liste}$ | Toplam istek | $T_{min}$ |
|---|---:|---:|---:|---:|---:|
| `np6-905-cd` | 35,040 | 36 | 36 | 72 | 3 dk |
| `np6-788-cd` | 105,120 | 106 | 106 | 212 | 8 dk |
| `np4-190-cd` | 365 | 1 | 1 | 2 | 1 dk |
| `np3-965-er` | 365 | 1 | 1 | 2 | 1 dk |
| Toplam | | | | 288 | 10 dk |

On dakika yalnız `429` almamak için gereken alt sınırdır, indirme süresi buna eklenir. 2024-R11'den beri günlük veya daha sık ürünlerin aylık arşivleri de var, onlarla dosya sayısı düşer. Tablo dosya dosya inen üst sınırı gösterir. Tek nokta satırı ise başka bir hesaptır: HB_NORTH bir yılda 35,040 satırdır ve `size=100000` ile tek sayfaya sığar. Token bir saat yaşadığı için uzun çekimde yeniden POST et.

**F. D+7 tetiği (örnek).** Gaz endeksi \$3.00. Eşik 50 × 3.00 = \$150/MWh.

| Takas fiyatı | Eşik geçildi mi | Sonuç |
|---|---|---|
| \$220/MWh | Evet | \$150 ve üzerindeki teklifler D+7'de kuruluş adıyla açılır |
| \$140/MWh | Hayır | D+7 yayımı yok |

Gaz \$2.00 olsaydı eşik \$100/MWh olurdu ve aynı \$140 fiyatı tetiği çalıştırırdı. Tetik sabit bir fiyat değil, gazla oynayan bir orandır.

**G. Fiyat düzeltmesi (örnek).** Bir çeyrek saat için `SPPOriginal` \$412.30, `SPPCorrected` \$98.60. Fark -\$313.70. Normal günde günlük basit ortalamaya etkisi -313.70 / 96 = -\$3.2677/MWh. Düzeltme dosyasını birleştirmezsen günün ortalaması bu kadar yüksek kalır.
:::

::: dikkat
**SPP iki şey demektir.** ERCOT verisinde SPP, Settlement Point Price'tır. `spp_node_zone_hub` Southwest Power Pool ile ilgili değildir.

**HTTP 200 veri var demek değildir.** 2026 Haziran-Ağustos arasında `NP6-331-CD`, `NP5-525-CD` ve `NP3-914-EX` satır depoları durdu. API 200 ve `totalRecords: 0` döndü, MIS yayımlamaya devam etti. ERCOT 2026-10-15'te sorunun giderildiğini yazdı. $E(d)$ ile karşılaştır, arşivle kapat.

**Spec eskiyebilir.** ERCOT `pubapi-apim-api.json` dosyasını 2026-12-04'te değiştirdi, 2024-02-21'den beri ilk kez. Dosya 106 yoldan 250 yola çıktı, RTC+B ürünleri bununla girdi. Eski dosyadan üretilmiş bir istemci bu ürünleri bilmez. Canlı katalog için `GET /` kullan.

**Tekrar eden saat bayrağının üç adı var.** 2026-12-04 spec'inde `np6-905-cd` ve `np4-190-cd`'de `DSTFlag`, `np6-788-cd` ve `np6-331-cd`'de `repeatHourFlag`, `np6-322-cd`, `np6-787-cd` ve `np6-332-cd`'de `repeatedHourFlag` olur. SMNE tablosunda böyle bir filtre yoktur. Bayrağı her rapor için ayrı eşle.

**SPP artık tek alan değildir.** `BAA` her anahtarın parçasıdır. 2026 yazında day-ahead ortalaması Batı'da \$42.32/MWh, Doğu'da \$37.26/MWh idi, fark \$5.06. Reel zamanda \$43.98 ile \$35.82, fark \$8.16. İki alanı toplarsan iki ayrı enterkonneksiyonu ve iki ayrı enerji fiyatını toplarsın. Yuvarlanan Doğu ve Batı dosyaları bir aralık kayabilir, zaman kesişimi al.

**Eşleştirme dosyasında tarih sütunu geçmiş değildir.** `SL_to_Pnode_to_Zone_with_Area.csv` örneğinde 296,791 satırın tamamı 12/31/2999'da biter, hiçbir lokasyonun birden çok geçerlilik tarihi yoktur. Tarihli kopyanı kendin sakla. Üzerine yazılan dosyalar da böyledir: `RAMP_SHARING.csv`, `MILEAGE_FACTOR.csv`.

**SPP dosyaları tek biçimde değildir.** Bazı başlıklar boşlukla başlar (` NSI`, ` GMTOperatingHourEnd`). Tarih biçimi dosyaya göre değişir. `Interval` aralık sonudur. `TCR_REF_PRICES_*` ve `VIRTUAL_REF_PRICES_*` rehberin dediğinin aksine boru işaretiyle ayrılır, `TCR_REF_PRICES_*` başlık satırı taşımaz. `Interval` ile `INTERVAL`, kardeş dosyalarda farklı yazılır.

**Geri alma günü dosya adını bozar.** SPP'de tekrar eden saatin 5 dakikalık dosyaları `d` taşır: rehberin kendi örneği `RTBM-LMP-B-201411020105.csv`, ardından `RTBM-LMP-B-201411020105d.csv`. İlkbaharda adlar `0155`'ten `0300`'e atlar. Dosya adını saatten türetemezsin. ERCOT'ta durum dosyaya göre değişir: `RepeatedHourFlag`, `HourEnding` içinde 25 saat ve `xhr` eki görülmüştür. Bir rapor 2026-11-01 için saat 1'i dört kez listeler. ERCOT tarafının kaynağı istemci kodu yorumlarıdır.

**Maske kimlik değildir.** SPP teklif dosyasında `1_` teklif, `0_` bid demektir. RCode bir birimi değil settlement location'ı maskeliyor olabilir, tekrar edebilir. 2025-10-31 örneğinde 1,177 day-ahead kodu vardı, 1,098 reel zaman kodunun tamamı bunların içindeydi. Yani maske bir gün içinde DA ve RT arasında tutuyor. Günler arası tutup tutmadığı burada kurulmadı.

**Lisans.** SPP sitesi "Any commercial use of these materials requires prior, express written authorization" der. Bu metin web sitesi için yazılmıştır, Portal veri akışlarını kapsayıp kapsamadığı yazmaz. ERCOT'un kullanım şartları `ercot.com` üzerindedir ve okunamadı. Yeniden dağıtım öncesi hukuk görüşü al.
:::

## Veride nerede görürsün

::: veri
**ERCOT.** Kök: `api.ercot.com/api/public-reports`. Alan adları 2026-12-04 spec'indendir, 2026-12-28'de okundu. Yanıtın kendisi burada test edilmedi.

| Veri | Rapor, yol | Alan | Yayım |
|---|---|---|---|
| DAM fiyatı | `/np4-190-cd/dam_stlmnt_pnt_prices` | `hourEnding`, `settlementPoint`, `settlementPointPrice` | Her DAM |
| 15 dk fiyat | `/np6-905-cd/spp_node_zone_hub` | `deliveryDate`, `deliveryHour`, `deliveryInterval`, `settlementPoint`, `settlementPointType`, `settlementPointPrice`, `DSTFlag` | 15 dakika |
| SCED LMP | `/np6-788-cd/lmp_node_zone_hub` | `SCEDTimestamp`, `repeatHourFlag`, `settlementPoint`, `LMP` | Her SCED |
| Kaynak davranışı | `NP3-965-ER`, Generation Resource Data in SCED | Base Point, Telemetered Net Output, HSL, LSL, SCED1 ve SCED2 eğrileri (en çok 35 nokta) | D+60 |
| Depolama | `/np3-965-er/60d_sced_esr_data` | Base Point, Telemetered Net Output, SOC, Min SOC, Max SOC, yan hizmet (AS, Ancillary Service) ödülleri | D+60 |
| Metre | `/np3-965-er/60_sced_smne_gen_res` | Interval Time, Interval Number, Resource Name, Interval Value. Filtre `resourceCode`. Birimi doğrulanmadı | D+60, 15 dk |
| DAM kaynak verisi | `NP3-966-ER` | Awarded Quantity, Energy Settlement Point Price, AS ödülleri | D+60 |
| Plan | `/np3-991-ex/60_cop_all_updates` | Durum, HSL, LSL, acil durum limitleri, SOC alanları | D+60, her güncelleme |
| Arıza | `NP1-346-ER` | `Available MW During Outage` | D+3 |
| Fiyat düzeltmesi | `NP4-196-M`, `NP4-197-M`, `rtm_price_corrections_spp` | `SPPOriginal`, `SPPCorrected`, `PriceCorrectionTime` | Olay başına |
| Harita | `NP4-160-SG` | Settlement Point ve Electrical Bus eşleşmesi | Değişince |
| Teklif tavanı | `NP4-791-CD` | Day-Ahead ve Real-Time System Wide-Offer Caps | Kadans kontrol edilmedi |

**SPP.** FTP kökü `ftp://pubftp.spp.org/`.

| Veri | Yol, dosya | Alan | Yayım |
|---|---|---|---|
| Day-ahead LMP | `Markets/DA/LMP_By_Settlement_Loc/`, `DA-LMP-SL-*.csv` | `LMP`, `MEC`, `MCC`, `MLC`, `BAA` | D-1, 13:00 CPT sonrası |
| Reel zaman LMP | `Markets/RTBM/LMP_By_Settlement_Loc/`, `RTBM-LMP-SL-*.csv`, `RTBM-LMP-B-*` | Aynı, `Interval` aralık sonudur | Aralık bitmeden önce |
| Hub tanımı | `Hub_Definitions.csv` | Ham ağırlıklar | Değişince |
| Düğüm haritası | `SL_to_Pnode_to_Zone_with_Area.csv` | Settlement Location, PNode, Reserve Zone | Değişince |
| Rezerv fiyatı | `DA-MCP`, `RTBM-MCP` | Reserve Zone bazlı MCP (Market Clearing Price) | Saatlik, 5 dakika |
| Fiyat tahmini | `Markets/MDFC/`, `MDFC-LMP-SL` | LMP ve MCP tahmini | Çok günlü çalışmalar |
| Teklif | `Markets/HistoricalOffers/`, `DA-ENERGY-OFFERS` | Maskeli RCode, en çok 10 fiyat-MW çifti | D+90 |
| Üretim | `Operational_Data/Gen_Mix/`, `GenMix2Hour_SPP`, `GenMix2Hour_SWPW` | Yakıt türü | 5 dakika, 2 saat yuvarlanan |
| Tahmini aralık | `ESTIMATED_PRICES_YYYYMM.csv` | BAA bazlı aralıklar | Aylık dosya |
| Yan ödeme | `Settlements/reports/` | Make Whole Payment (günlük toplam, 36 ay yuvarlanan), Zonal ve Resource Uplift, Revenue Neutrality Uplift | XLSX |
| İletim kesintisi | `transoutage.spp.org/report.aspx?download=true` | Aktif ve tarihsel kesintiler, CSV | Gün boyu |

SPP'de kaynak bazlı üretim, metre, plan ve dispatch public değildir. Üretim yalnız yakıt türüne göre yayımlanır. Regulation Performance dosyasında bile katılımcı adları maskelidir. State Estimator anlık dosyaları santral MW değeri taşır, ama görmek için NDA gerekir.
:::
