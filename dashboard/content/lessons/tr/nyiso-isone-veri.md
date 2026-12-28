---
id: nyiso-isone-veri
track: veriye-dokunma
title: "NYISO, ISO-NE ve Güneydoğu'dan veri çekmek"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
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
  - q: "NYISO fiyat dosyasında bir satır: `LBMP` 35.40, `Marginal Cost Losses` 0.40, `Marginal Cost Congestion` 5.00. Yayımlanan tıkanıklık sütunu tarifenin ters işaretlidir. Bu satırın enerji bileşeni kaç dolar/MWh'dir?"
    choices: ["30.00", "35.00", "40.00", "40.80"]
    answer: 2
    why: "E = LBMP - L + C = 35.40 - 0.40 + 5.00 = 40.00. Dosyada +5.00 görünen sayı tarifede -5.00'dır, yani tıkanıklık fiyatı düşürür. 30.00, sütunu ISO-NE gibi toplayan hatadır. Sınama basittir: aynı aralıkta her satırın E değeri aynı çıkmalıdır."
  - q: "2026-03-15 tarihli bir teklif ISO-NE ve NYISO'da gecikmeli açıklanacak. ISO-NE'de hangi gün açılır?"
    choices: ["2026-06-15", "2026-07-01", "2026-08-01", "2026-06-13"]
    answer: 1
    why: "ISO-NE kuralı gün saymaz. Teklifin geçerli olduğu aydan sonraki dördüncü takvim ayının ilk günü açıklar: Mart + 4 = Temmuz, yani 108 gün. 2026-06-15, NYISO'nun üç ay kuralıdır. 2026-06-13, sabit 90 gün varsayar. ISO-NE'de gecikme 90 ile 123 gün arasında gezer. Bu yüzden iş zamanlayıcısı ayın 1'ine kurulur."
  - q: "SEEM'de bir eşleşme: Bid 50, Offer 34, satıcının kayıp maliyeti 1.20, alıcınınki 0.60 dolar/MWh. Offer'ın üst sınırı yok. Energy Exchange Price kaç dolar/MWh olur?"
    choices: ["41.70", "42.00", "42.30", "42.90"]
    answer: 2
    why: "P = (50 + 34)/2 + (1.20 - 0.60)/2 = 42 + 0.30 = 42.30. Sınama: alıcı 50 - 42.30 - 0.60 = 7.10, satıcı 42.30 - 34 - 1.20 = 7.10 kazanır. Kural net faydayı eşit böler. 42.90 kayıpları toplar, 41.70 farkın işaretini çevirir."
  - q: "Parser'ın ISO-NE day-ahead dosyasında lokasyon başına 24 saat bekliyor ve saati `int(hour)` ile okuyor. 1,207 lokasyonlu 2026-11-01 dosyasında ne olur?"
    choices: ["Dosya 28,968 satırdır, sorun çıkmaz", "Dosya 30,175 satırdır, `02X` etiketi çevrilemez", "Dosya 27,761 satırdır, bir saat eksiktir", "Dosya UTC olduğu için saat değişmez"]
    answer: 1
    why: "ABD o sabah standart saate döndü. Gün 25 saattir: 1,207 × 25 = 30,175. Tekrarlanan saat `02X` diye yazılır ve o gün Hub iki farklı fiyat aldı, 37.10 ve 39.49. 1,207 × 23 = 27,761 ilkbahardaki 23 saatlik günün sayısıdır. Etiket yerel Doğu saatidir, UTC değildir."
  - q: "Güneydoğu için geçen haftanın saatlik fiyat göstergesi isteniyor. En iyi açık yol hangisidir?"
    choices: ["EIA'nın ICE hub dosyası", "SEEM günlük raporundaki saatlik ağırlıklı ortalama match price", "FERC EQR'daki geçen haftanın satırları", "EIA-930 bakiye dosyası"]
    answer: 1
    why: "SEEM Daily raporu ertesi gün 06:00 Central'a kadar yayımlanır ve ücretsiz hesap ister. Yalnız non-firm 15 dakikalık işlemleri kapsar, yani bölge fiyatı değil göstergedir. EIA hub listesinde Güneydoğu yoktur. EIA-930 fiyat taşımaz. EQR çeyrek bitiminden bir ay sonra gelir, en kötü durumda 122 gün gecikir."
---

Bu ders üç bölgenin kamu verisini anlatır: NYISO (New York), ISO-NE (New England) ve merkezi piyasası olmayan Güneydoğu. Üçü üç ayrı durumdur. ISO-NE düğüm fiyatını hesap açtırmadan, düz CSV olarak verir. NYISO fiyatı açıkça yayımlar, ama dosya sunucusunu taşıyor ve tıkanıklık sütununu ters işaretle yazar. Güneydoğu'da ise takas fiyatı yoktur. Dikey bütünleşik şirketler santrallerini kendileri çalıştırır, kamu ise dört ince katman görür. Veriyi elde etmek işin yarısıdır. Öteki yarısı, satırın doğru olduğunu sınamaktır. Bu yüzden ders dosya adlarını sayıp bırakmaz. Her kaynak için yeniden hesaplanabilen sınamayı kurar: satır sayısı, bileşen toplamı, hub ortalaması, açıklama tarihi, SEEM fiyatı ve EIA dengesi.

## Nasıl çalışır

### NYISO: açık veri, taşınan adres

**Önce sınır.** Test ağından ne 2026-11-01'de ne 2026-12-28'de bir NYISO dosyası doğrudan okunabildi. MIS'in liste sayfaları ve NYISO'nun LBMP eğitimi 2026-12-28'de başka bir ağdan okundu. `*.nyiso.com` adları DNS'te çözülmedi, `oasis-postings.prod.nysdi.com` ise CloudFront'tan 403 "Request blocked" döndü. Bu yüzden bu bölüm tarifeye, piyasa izleyicisine, `gridstatus` istemci koduna ve EIA'in bölge fiyatı kopyasına dayanır. Kendi ağından dene. Bu deponun `usgrid` istemcisi, ABD'deki bir bağlantıdan 2026-11-01 day-ahead dosyasını okudu: 19,150 satır, 766 lokasyon.

**İki arşiv.** Eski arşiv MIS'tir (Market Information System): `http://mis.nyiso.com/public/`. Altmış kadar rapor ailesi taşır: LBMP, yan hizmet fiyatı, yük, tahmin, kısıtlar, arayüz akışları, uplift. LBMP (locational bus marginal price), NYISO'nun LMP için kullandığı addır. MIS bir REST servisi değildir. Dosya yolu kalıbını bilirsin: `csv/{dataset}/{YYYYMMDD}{dataset}{_zone veya _gen}.csv`. Üçüncü taraf bir deneme 2026-07-27'de anahtarsız 200 aldı.

Yeni adres `oasis-postings.prod.nysdi.com`'dur: `{FOLDER}/CSV/{YYYY/MM/DD}/{filename}-{YYYYMMDD}.csv`. `gridstatus` (açık kaynak Python istemcisi) günlük serilerin neredeyse hepsini artık buradan okur, day-ahead fiyatta 1999'a kadar geri gider. İstemcinin notları MIS'in `isolf`, `btminstalledcapacitytracking` ve `btmactualforecast` serilerini Ekim 2026'da durdurduğunu yazar. NYISO'nun kendi liste sayfaları üçünü de 2026-12-27 ya da 2026-12-28'de güncellenmiş gösterir, bu yüzden MIS'i bırakmadan önce liste sayfasındaki tarihe bak. Yakıt karışımı 2026-11-23'ten beri güneşi ayrı verir ve bunu yalnız yeni sunucu gösterir. Liste sayfaları dışında bütün bunlar istemcinin kodundan ve değişiklik günlüğünden gelir. Pull request'i, NYISO'nun kendi yük sayfasının da yeni sunucuya bağlandığını yazar. Bu sunucu GlobalSign Root R46 sertifikasına zincirlenir. Eski sertifika depolarında bu yoktur, bu yüzden 403'ten önce TLS hatası görebilirsin. 2026-12-28'de `certifi` 2026.10.23 hatasız bağlandı.

**Takvim, 2026-12-07 tarife metni.**

- Teklifler ve LSE yük tahminleri, gün öncesi sabah 5'e kadar gelir. LSE (load-serving entity) perakende yükü taşıyan kuruluştur.
- SCUC (security constrained unit commitment) day-ahead LBMP'yi kurar. NYISO programı 11:00'e kadar yayımlar. Birim programları gizlidir: "All schedules shall be considered proprietary" (§4.2.5). Yayımlanan şey eyalet toplamıdır.
- RTD (Real-Time Dispatch) beş dakikada bir, beş zaman noktası üzerinden koşar. Yalnız ilk nokta bağlayıcıdır.
- RTC (Real-Time Commitment) 15 dakikada bir koşar ve 15 dakika arayla on zaman noktasına bakar. Tarife bu süreyi §2.18'de iki saat on beş dakika, §4.4.1.1'de iki buçuk saat diye yazar.

**Düzeltme.** NYISO düzeltme için ayırmadıkça fiyat geçerlidir. Gerçek zaman fiyatı için bildirim, operasyon gününden sonraki takvim günü 17:00'ye kadardır. Day-ahead için operasyon günü başlamadan önce yapılır. Ayrılan fiyat 2 iş günü (day-ahead) veya 4 iş günü (gerçek zaman) içinde düzeltilir. Sonrasında yalnız FERC veya mahkeme değiştirebilir (§20.3). Uzlaştırma daha uzun yaşar: fatura ilk kesimden sonra 5 ay inceleme için açıktır, düzeltilmiş fatura yaklaşık 120. gündedir (§7.4.1).

**Kapasite.** ICAP aylık raporları `nyiso.com/documents/20142/{year_code}` altındaki yıllık klasörlerdedir. Klasör kodunu istemci elle tutar (2026 için 56195933). `icap.nyiso.com` adresine denemede ulaşılamadı. Üç açık artırma vardır: altı aylık strip, aylık ve spot. Eyalet geneli dışında üç Locality bulunur: New York City (zone J), Long Island (zone K) ve G ile J arasındaki zone'ların tamamı (§2.12). İzleyici raporuna göre spot, 2026'nın ilk çeyreğinde New York City'de ortalama \$6.25/kW-month, başka her yerde \$3.37/kW-month oldu.

### ISO-NE: en açık sistem

ISO Express iki yol sunar. İkisi de hesap istemez.

| Yol | Örnek | Erişim, 2026-12-28 |
|---|---|---|
| Statik geçmiş | `/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_YYYYMMDD.csv` | Çerez gerekmez, `/histRpts/...` yoluna yönlenir |
| Dinamik rapor | `/transform/csv/fiveminlmp/current?type=prelim` | Soğuk istek 403. Önce herhangi bir kamu sayfası açılır, oturum çerezi alınır. Bazı raporlar `start` ile `end`i birlikte ister |

Dosyada her satır etiketlidir: `C` yorum, `H` iki başlık satırı, `D` veri, `T` satır sayısı taşıyan kapanış. `C` satırlarından biri üretim zamanını verir: "Report generated: 09/30/2026 12:42:14 EDT". 2026-10-01'de 1,207 lokasyon vardı: 1,139 network node, 32 hub node, 20 demand response zone, 8 load zone, 7 external node ve 1 hub.

**API.** `https://webservices.iso-ne.com/api/v1.1` yaklaşık 90 kaynak grubu sunar ve XML ile JSON döner. HTTP Basic ister, anonim çağrı 401 alır. Hesap için "Requests to Access Software and Systems" sayfasından başvurulur. Belge herkese açıktır ve rate limit yazmaz. Bu, yalnız kolaylık ekler. Fiyat için hesap gerekmez.

**Lisans asıl engeldir.** Kullanım şartları şöyle der: "Any duplication of the Content or non-personal use may violate copyright, trademark, and other laws." Açık erişim, yeniden dağıtım izni değildir.

**Takvim.** Day-ahead teklifleri gün öncesi 10:30'da kapanır (III.1.10.1A). Sonuç 13:30'a kadar çıkar (III.1.10.8(b)). 2026-11-01 örneklerinde üretim damgaları 12:42 ile 13:24 EST arasındaydı, 2026-09-14'te ise bir kez 14:42'ye sarktı.

Gerçek zaman fiyatı iki kez yayımlanır. Preliminary dosya ertesi gün yaklaşık 00:07'de, final dosya genelde sonraki iş günü 10:45 ile 16:30 arasında gelir. Kural üst sınırı beş iş günü koyar (III.2.9A(a)). Bunun ötesi FERC'e acil başvuru ister. Ekim 2026'daki 10 günlük testte 286,059 lokasyon-saatin yalnız 2'si değişti, en büyük fark \$0.11 oldu, Hub hiç değişmedi. İki değişiklik de New York ile Roseton arayüzündeydi. Bu sakin bir ayın sonucudur, stresli günleri kanıtlamaz.

Day-ahead sonucu yayımlandığında finaldir. Tek istisna, operasyon günü 00:01'den önce verilen bildirimdir, düzeltme 3 iş günü içinde gelir (III.2.9B). Sayaç verisi için Correction Limit, ayın son operasyon gününden 101 gün sonradır (III.3.6.1). Yeniden uzlaştırma, ayın 9'undan sonraki ilk Pazartesi kesilen aylık ekstrede görünür.

**Kapasite.** FCA 18 (Forward Capacity Auction), 2024'te 2027/28 için 31,556 MW'ı \$3.580/kW-month'tan temizledi. Bu son forward açık artırmadır. FERC, 2026-03-30'da ER26-925 ile prompt piyasayı kabul etti, kural 2026-03-31'de yürürlüğe girdi. Yeni açık artırma, dönemden yaklaşık bir ay önce yapılır. Maskeli yeniden yapılandırma teklifleri `hbfcmara` ve `hbfcmmra` dosyalarındadır.

**Day-ahead yan hizmet (DASI).** Mart 2025'ten beri ISO-NE, RT Hub üstüne yazılan call opsiyonu olarak dört ürün satar: TMSR (ten-minute spinning reserve), TMNSR (ten-minute non-spinning), TMOR (thirty-minute operating reserve) ve Energy Imbalance Reserve. Sonuç `daasreservedata`, strike `daasstrikeprices` dosyasındadır. Ekim 2026'daki kural değişikliği strike dosyasının anlamını değiştirdi, Hesap bölümünde gösterilir.

### Güneydoğu: fiyat yok, dört katman var

Burada merkezi kliring yoktur. Bu yüzden "Southern fiyatı" diye tek bir sayı aranmaz. Dört kaynak vardır, hiçbiri tek başına yetmez.

- **SEEM (Southeast Energy Exchange Market).** Kasım 2022'den beri çalışır. Yaklaşık iki düzine kuruluş, 12 eyalet ve 180,000 MW üstü kapasite kapsar. Ürün, boş iletim kapasitesinde 15 dakikalık non-firm enerjidir, alt sınır 4 MW'tır. İletim ücreti \$0/MWh'tir, kayıplar ayrı ödenir. Teklifler aralıktan 7 gün ile 15 dakika öncesi arasında verilir. 2025 hacmi 1,303,000 MWh, segment ortalama fiyatları \$20 ile \$90/MWh arasındaydı.
- **EIA-930.** Saatlik talep, üretim, yakıt ve alış verişi 60 ABD balancing authority (dengeleme alanı) için verir: `SOCO`, `TVA`, `DUK`, `CPLE`, `FPL` gibi. 53'ü talep verir. Fiyat yoktur.
- **FERC EQR (Electric Quarterly Report).** Satıcıların fiyatlı işlem kaydıdır. Satıcı adı görünür, 5 dakikalık spottan çok yıllık PPA'ya (uzun vadeli alım anlaşması) kadar işlemleri kapsar. Her public utility ile yıllık toptan satışı 4,000,000 MWh'i aşan kamu dışı kuruluşlar dosyalar. Hacmi büyüktür, ham veri yaklaşık 100 GB'tır ve eski dosyalar yıllar sonra revize olabilir.
- **Utility OASIS.** İletim sağlayıcılar ATC'yi (available transfer capability, satılabilir boş kapasite) kendi tarife yöntemleriyle yayımlar. Örnekler OATI webOASIS üzerindedir. Test ağından bu sunucu zaman aşımına uğradı, içerik ve erişim kuralı doğrulanamadı.

| İhtiyaç | En iyi açık yol | Gecikme |
|---|---|---|
| Son gösterge | SEEM önceki saat ortalaması. 2026-01-05 uzlaşmasından gelir. WRI yayında olduğunu söyler, biçimi doğrulanmadı | Saat ve üstü |
| Saatlik, günlük | SEEM Daily raporu, ağırlıklı ortalama match price | Ertesi gün 06:00 Central |
| Aylık aralık | SEEM Monthly raporu | 5. iş günü |
| Gerçek ikili fiyat, adlı satıcı | FERC EQR | Çeyrek sonundan bir ay sonra |
| İşlem gören endeks | Açık kaynak yok. EIA'da Güneydoğu hub'ı yok | Yok |
| Yük ve yakıt | EIA-930 | Saatler ile bir gün |

SEEM raporları ücretsiz hesap ister. Sayfa "anyone can view Public Data" der, ama `/reports/` oturum açma sayfasına yönlenir. SEEM yalnız kendi işlemlerini gösterir. Denetçi, en büyük 20 tek segment yolunda Nisan 2025 ile Nisan 2026 arasında 625,062 MWh SEEM, 661,223 MWh OASIS saatlik rezervasyonu saydı. Yani ikili saatlik ticaret de aynı boydadır.

Batı'nın RTO dışı bölgesinde durum farklıdır. Mid-C ve Palo Verde, EIA'nın ICE dosyalarında işlem gören hub'lardır. Ayrıntısı "CAISO, WEIM ve Batı'dan veri çekmek" dersindedir.

### Teklif verisi: gecikmeli ve maskeli

İki ISO da tüm teklifleri ad vermeden, üç-dört ay geç yayımlar. ISO-NE teklif dosyasında temizlenen miktar sütunu yoktur, NYISO da birim programını gizli sayar.

| | NYISO | ISO-NE |
|---|---|---|
| Kural | MST §6.3, yürürlük 2010-06-30 | Information Policy 3.0(a), yürürlük 2024-07-26 |
| Gecikme | Teklif verildikten üç ay sonra | Geçerli olduğu aydan sonraki dördüncü takvim ayının ilk günü |
| Maske | Ad yok, tek tek izlenebilir | Varlık, sahip ve kuruluş adı yok, tek tek izlenebilir |
| Doğrulama | Kural okundu, dosyalar görülmedi | 2026-12-28'de Ağustos açıktı, Eylül açılmamıştı |

Maskeli kimlik değişmeden sürer. ISO-NE'de 2026-07-31'deki 369 varlığın 365'i 2026-06-01'de, 356'sı 2025-07-31'de de vardı. 2026-07-31 day-ahead dosyası 8,856 satır, 110 katılımcı ve 369 varlık taşır. Satırda `Economic Maximum`, `Economic Minimum`, `Unit Status`, başlangıç ve no-load fiyatları ile en çok 10 segment fiyat ve MW çifti bulunur.

Ad taşıyan istisnalar vardır. ISO-NE `monthlyassetncpc` varlık adıyla NCPC kredisi verir, örnek `MANCHESTER 10/10A CC`. NCPC (Net Commitment Period Compensation), ISO-NE'nin uplift ödemesidir. NYISO'da Resource-Specific Uplift Report her üretici için aylık toplam verir, ay sonundan en geç 90 gün sonra çıkar (§4.1.3.3). SEEM'in maskeli verisi de dört ay gecikmeyle gelir.

## Hesap

Veriyi çektikten sonra her dosya için aşağıdaki sınamaları koş. Hepsi kuraldan ya da dosyanın kendi kimliğinden gelir.

### Satır sayısı

::: formul
$$N_{satir}=N_{lok}\times N_{saat},\qquad N_{saat}\in\{23,24,25\}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $N_{lok}$ | Dosyadaki lokasyon sayısı, 2026-10-01'de 1,207 | adet | ISO-NE DA dosyası |
| $N_{saat}$ | Günün saat sayısı. Saat değişiminde 23 veya 25 | saat | Canlı dosya, `02X` etiketi |

Teklif dosyası da aynı kalıba uyar: 369 varlık × 24 saat = 8,856 satır.

### NYISO LBMP ve yayımlanan işaret

::: formul
$$\mathrm{LBMP}_i=\lambda^R+\gamma^L_i+\gamma^C_i$$

$$\gamma^L_i=(DF_i-1)\,\lambda^R,\qquad DF_i=1-\frac{\partial Loss}{\partial P_i},\qquad \gamma^C_i=-\sum_k GF_{ik}\,\mu_k$$

$$C^{dosya}_i=-\gamma^C_i\quad\Rightarrow\quad E=\mathrm{LBMP}_i-L^{dosya}_i+C^{dosya}_i$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $\lambda^R$ | Reference Bus sistem marjinal fiyatı. NYISO'da Marcy | \$/MWh | MST §2.18, §17.1.1 |
| $\gamma^L_i$ | Marjinal kayıp bileşeni | \$/MWh | MST §17.1.1 |
| $DF_i$ | Delivery factor | birimsiz | MST §17.1.1 |
| $Loss$, $P_i$ | NYCA kaybı, $i$ barasındaki enjeksiyon | MW | MST §17.1.1 |
| $\gamma^C_i$ | Tarifedeki tıkanıklık bileşeni | \$/MWh | MST §17.1.1 |
| $GF_{ik}$ | $i$ barasının $k$ kısıtındaki shift factor'ü | birimsiz | MST §17.1.1 |
| $\mu_k$ | $k$ kısıtının gölge fiyatı, Transmission Shortage Cost ile sınırlı | \$/MWh | MST §17.1.1, §17.1.4 |
| $L^{dosya}_i$ | `Marginal Cost Losses ($/MWHr)` sütunu | \$/MWh | gridstatus, EIA kopyası |
| $C^{dosya}_i$ | `Marginal Cost Congestion ($/MWHr)` sütunu | \$/MWh | gridstatus, EIA kopyası |
| $E$ | Enerji bileşeni. Aynı aralıkta her lokasyonda aynıdır, çünkü $\lambda^R$ ortaktır | \$/MWh | Tanımdan çıkar |

Zone fiyatı için tarife her bileşenin yük ağırlıklı ortalamasını alır ve ağırlıkların toplamı birdir (§17.1.5).

::: dikkat
**Yayımlanan işaret tarifenin tersidir.** Tarife tıkanıklığı ekler, dosya sütunu ise ters işaret taşır. EIA'in beş dakikalık bölge fiyatı kopyası bunu gösterir. 2025-01-01 ile 2025-06-23 arasında tıkanıklık 37,327 aralıkta bölgeler arasında en az 5 cent ayrıldı. Ters işaretle $E$, bunların hepsinde 11 bölgede 2 cent içinde aynı çıktı. Düz işaretle hiçbirinde aynı çıkmadı. EIA'in day-ahead dosyaları da Ocak 2024 ile Haziran 2025 arasındaki böyle 9,312 saatin hepsinde aynı sonucu verir. NYISO'nun kendi LBMP eğitimi de aynı kuralı yazar: LBMP, enerji artı kayıp eksi tıkanıklıktır (s. 8 ve 32). `gridstatus` sütunu çevirir, orada artı sayı fiyatı yükseltir. Aynı sınamayı ilk dosyanda yap: $E$'yi tüm lokasyonlar için iki işaretle hesapla. Doğru işaret aynı aralıkta tek değer verir.
:::

### ISO-NE satır kimliği, hub ve saatlik fiyat

::: formul
$$LMP_{i,h}=E_h+C_{i,h}+L_{i,h}$$

$$P_{Hub,h}=\frac{1}{N}\sum_{n=1}^{N}LMP_{n,h}$$

$$\overline{LMP}_{i,h}=\sum_{k\in\{E,C,L\}}\mathrm{round}\left(\frac{1}{12}\sum_{t=1}^{12}k_{i,t},\ 2\right)$$

$$P_{Zone,h}=\frac{\sum_n w_{n,h}\,LMP_{n,h}}{\sum_n w_{n,h}}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $LMP_{i,h}$ | `Locational Marginal Price` | \$/MWh | III.2.5, III.2.6.1 |
| $E_h$ | `Energy Component`, tüm lokasyonlarda aynı | \$/MWh | Canlı test |
| $C_{i,h}$ | `Congestion Component`, işaret düz toplanır | \$/MWh | Canlı test |
| $L_{i,h}$ | `Marginal Loss Component` | \$/MWh | Canlı test |
| $N$ | Hub düğümü sayısı, 32 | adet | Canlı dosya, III.2.8(b) |
| $k_{i,t}$ | $k$ bileşeninin 5 dakikalık değeri: enerji, tıkanıklık ya da kayıp. Saatte 12 aralık | \$/MWh | III.2.5(b), canlı test |
| $w_{n,h}$ | Düğüm yükü. Gerçek zamanda State Estimator yük dağılımı | MW | III.2.7(a), (j) |

Kural yalnız "integrated" der, yöntemi dosyalar gösterir. Her bileşenin 12 aralık ortalaması alınır ve sente yuvarlanır, sonra üçü toplanır. Bu, sınanan 9,656 lokasyon-saatin hepsini yeniden üretti: 2026-10-15 ve 2026-10-29, HE17 ile HE20 arası. LMP sütununun ortalamasını alıp bir kez yuvarlamak tutmaz. Hub'ın 2026-10-29 HE17 ortalaması 36.5483'tür ve 36.55'e yuvarlanır, ama yayımlanan 36.54'tür.

Zone hesabı da birebir tutmaz. Ağırlık dosyası saatlik ve tam MW'tır, gerçek hesap ise 5 dakikalıktır. Vermont (4003) için 2026-09-01'de yeniden kurulan 24 değerin hepsi yayımlananın altında kaldı, fark en çok \$0.105 oldu. Hub ve satır kimliğini yeniden üretebilirsin, zone fiyatına ise yalnız yaklaşırsın. Ağırlıklar sonraki ayın 20'si civarında çıkar.

### Açıklama tarihi

::: formul
$$T^{ISO\text{-}NE}(d)=\mathrm{ilk}\big(\mathrm{ay}(d)+4\big),\qquad T^{NYISO}(d)=d+3\ \text{ay}$$

$$\Delta(d)=T(d)-d$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $d$ | Teklifin geçerli olduğu gün. NYISO'da verildiği gün | tarih | Attachment D 3.0(a), MST §6.3 |
| $T$ | Dosyanın açıldığı gün. $\mathrm{ilk}(m)$, $m$ ayının ilk günüdür | tarih | Aynı |
| $\Delta$ | Gecikme | gün | Hesap |

ISO-NE için $\Delta$, 2020 ile 2030 arasındaki her gün taranınca 90 ile 123 gün arasındadır. 90, artık yıl olmayan yıllarda 31 Ocak'ta çıkar. 123, 1 Mayıs, 1 Temmuz ve 1 Ekim'de çıkar. NYISO'nun yayım sıklığı ve dosya adları bilinmiyor, yani $T^{NYISO}$ yalnız kuralın alt sınırıdır.

### SEEM fiyatı

::: formul
$$P=\frac{B+O}{2}+\frac{1}{2}\left(L_S-L_B\right),\qquad P^{*}=\min\left(P,\bar P_O\right)$$

$$\text{Fayda}=(B-O-L_S-L_B)\times MWh$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $P$ | Energy Exchange Price | \$/MWh | Market Rules IV.C |
| $B$, $O$ | Bid ve Offer fiyatı | \$/MWh | Market Rules IV.C |
| $L_S$, $L_B$ | Satıcının ve alıcının ödediği kayıp | \$/MWh | Market Rules IV.C |
| $\bar P_O$ | Offer'ın yazdığı üst fiyat, varsa | \$/MWh | Market Rules IV.C |

Algoritma contract path üzerindeki kayıplardan sonra toplam faydayı en büyük yapar. Formülün mantığı cebirden çıkar: alıcının kazancı $B-P-L_B$, satıcınınki $P-O-L_S$ olur. $P$ yerine yazılınca ikisi de $(B-O-L_S-L_B)/2$ verir. Yani kural net faydayı eşit böler. Üst sınır bağlarsa fayda alıcıya kayar, toplam değişmez.

Bu yüzden SEEM fiyatı, marjinal maliyet fiyatı veya bölge fiyatı değildir. Her eşleşmenin kendi orta noktasıdır. Denetçi, \$3 altındaki bid-offer farklarının büyük olasılıkla kayıpları karşılayamadığı için eşleşmediğini yazar.

### EIA-930 dengesi ve EQR gecikmesi

::: formul
$$D=NG-TI$$

$$\Delta^{EQR}=T_{son}-d,\qquad T_{son}=T_{Q}+1\ \mathrm{ay}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $D$ | `Demand (MW)` | MW | EIA-930 canlı dosya |
| $NG$ | `Net Generation (MW)` | MW | Aynı |
| $TI$ | `Total Interchange (MW)`, net çıkış artı işaretli | MW | Aynı. İşaret EIA-930 yönergesinden |
| $T_{son}$ | Son dosyalama günü: 30 Nisan, 31 Temmuz, 31 Ekim, 31 Ocak | tarih | 18 CFR 35.10b, Order 917 P 64 |
| $T_{Q}$ | Çeyreğin son günü | tarih | Aynı |
| $d$ | İşlem günü | tarih | |

Denge her yerde aynı ölçüde tutmaz. 1 Temmuz ile 27 Aralık 2026 arasında SOCO'nun 4,297 saatinin hepsinde, DUK'un 4,272 saatinin 4,271'inde tam tuttu, TVA'nın ise 4,297 saatinin yalnız 279'unda. Yani TVA'daki bir fark, parser'ın hakkında pek bir şey söylemez.

2026 takviminde $\Delta^{EQR}$, 30 ile 122 gün arasındadır. Bu tarihler bugün geçerlidir ve değişecektir. Güncel CFR metni şimdiden 31 Temmuz (Q1), 31 Ekim (Q2), 31 Ocak (Q3), 30 Nisan (Q4) diye yazar. FERC ise bu değişikliği yeni XBRL-CSV sistemi açılana kadar uygulamayacağını söyledi. Tarih henüz açıklanmadı.

### DASI strike dosyası

::: formul
$$K=\max\big(\max(\hat P_{Hub}+10,\ 0),\ K_{floor}\big)$$

$$\text{Close-out}=\max(P^{RT}_{Hub}-K,\ 0)\times Q$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $K$ | `Strike Price` | \$/MWh | III.1.8.2 |
| $\hat P_{Hub}$ | Beklenen saatlik RT Hub fiyatı | \$/MWh | III.1.8.2 |
| $K_{floor}$ | Günlük taban, verimli distillate yakıtlı gaz türbini marjinal maliyeti | \$/MWh | III.1.8.2 |
| $P^{RT}_{Hub}$ | Saatlik RT Hub fiyatı | \$/MWh | III.3.2.1(q) |
| $Q$ | Yükümlülük | MWh | III.3.2.1(q) |

::: dikkat
**Taban, dosyanın anlamını değiştirdi.** FERC tabanı 2026-09-14'te ER26-3176-000 ile kabul etti, yürürlük 2026-10-22'dir. `GMM Calculated Strike Price` ve `Floor` sütunları 2026-10-22 teslimatıyla başlar, o gün taban henüz 0'dı. Taban ilk kez 2026-10-23 teslimatında \$270.17 ile bağladı ve strike o gün tüm saatlerde düz oldu. Taban günlük belirlenir: 2026-12-28 teslimatında \$161.13'tü. 10-23 ile 12-29 arasında bakılan yedi teslimat gününde beklenen Hub fiyatı \$73.26'yı hiç geçmedi. Yani opsiyon paranın çok dışındadır ve satılan ürün artık kuyruk riskidir.

GMM strike ile beklenen Hub farkı düz \$10 değildir. Saat 10:30 dolayında hesaplanan dosyalarda 6.79 ile 13.79 arasında gezdi. Hâlâ 05:08 koşusunu taşıyan 2026-12-29 dosyasında ise her saatte tam 10.00'dı. Büyük olasılıkla strike erken koşudan, beklenen fiyat sonraki koşudan gelir. Bu bir çıkarımdır.
:::

## Örnek

::: ornek
ISO-NE ve EIA satırları gerçektir ve bütün sayılar 2026-12-28'de dosyalardan yeniden hesaplandı. HE08, 07:00-08:00 saatidir (hour ending). İki baralı NYISO tablosu ile SEEM sayıları **örnektir**. Kurallar gerçektir.

**1. Satır sayısı (gerçek).** `WW_DALMP_ISO_20261001.csv` indirildi. `D` etiketli satırlar sayıldı: 28,968. Lokasyon 1,207, saat 24.

$$1{,}207\times 24=28{,}968$$

Saat değişimi günü 2026-11-01'de beklenen sayı 1,207 × 25 = 30,175'tir. Dosya tam bunu verir.

**2. Satır kimliği (gerçek).** Aynı dosyada Hub satırı:

```text
"D","10/01/2026","08","4000",".H.INTERNAL_HUB","HUB",45.56,45.27,0.08,0.21
```

$$45.27+0.08+0.21=45.56$$

Kimlik 28,968 satırın hepsinde tuttu. HE08'de `Energy Component` tek değer verdi: 45.27.

**3. Hub ortalaması (gerçek).** `Location Type = HUB NODE` olan 32 satır, HE08. Ortalama 45.5562, yayımlanan 45.56.

**4. Saatlik gerçek zaman (gerçek).** Hub, 2026-10-29, final dosyalar.

| Saat | 12 aralık ortalaması | Yuvarlanmış enerji + tıkanıklık + kayıp | Yayımlanan |
|---|---:|---:|---:|
| HE17 | 36.5483 | 36.37 + 0.00 + 0.17 = 36.54 | 36.54 |
| HE18 | 57.4042 | 57.07 + 0.02 + 0.32 = 57.41 | 57.41 |
| HE19 | 60.5567 | 60.18 + 0.07 + 0.31 = 60.56 | 60.56 |
| HE20 | 43.7208 | 43.33 + 0.08 + 0.31 = 43.72 | 43.72 |

Önce bileşenleri yuvarlamak dört saatte de yayımlanan fiyatı verir. HE18'de aralıklar 50.84 ile 74.19 arasında gezdi. Saatlik sayı bu dağılımı gizler.

**5. Preliminary ve final (gerçek).** On gün, sekizi 28,968, biri 26,554, biri 27,761 eşleşme.

$$8\times 28{,}968+26{,}554+27{,}761=286{,}059$$

$$\frac{2}{286{,}059}=0.0007\%$$

Düşük iki gün 1,207'nin tam katıdır, 22 ve 23 saat eder. Preliminary dosyada bütün saatler eksiktir: 2026-10-15'te HE14, 2026-10-20'de HE17 ve HE18. Final dosyalarda 24 saatin hepsi vardır.

**6. NYISO işaret sınaması (önce örnek, sonra gerçek).** $\lambda^R=40$, $\mu=50$, iki bara.

| | $DF$ | $GF$ | $\gamma^L$ | $\gamma^C$ | LBMP | Dosya $L$ | Dosya $C$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 0.97 | -0.20 | -1.20 | +10.00 | 48.80 | -1.20 | -10.00 |
| B | 1.01 | +0.10 | +0.40 | -5.00 | 35.40 | +0.40 | +5.00 |

Doğru işaret, $E=\mathrm{LBMP}-L+C$: A için 48.80 + 1.20 - 10.00 = 40.00, B için 35.40 - 0.40 + 5.00 = 40.00. İki bara aynı sonucu verir.

ISO-NE gibi toplarsan, $E=\mathrm{LBMP}-L-C$: A için 60.00, B için 30.00. Enerji bileşeni baradan baraya değişemez, demek ki işaret yanlıştır.

Gerçek satırlar da böyle davranır. EIA kopyasında, 2025-01-13, Eastern 21:25 ile 21:30 arasında, Long Island'da LBMP 87.38, kayıp 6.12, tıkanıklık -25.66'dır. West'te 34.73, -6.06 ve 14.81'dir. Doğru işaret iki bölgede de 55.60 verir. Düz işaret 106.92 ve 25.98 verir.

Zone: 48.80 ve 42.00 baralar, ağırlık 0.6 ve 0.4: 0.6 × 48.80 + 0.4 × 42.00 = 46.08.

**7. Açıklama takvimi (gerçek kural).**

| Teklif günü | ISO-NE açılışı | Gecikme | NYISO, üç ay |
|---|---|---:|---|
| 2026-01-01 | 2026-05-01 | 120 gün | 2026-04-01 |
| 2026-01-31 | 2026-05-01 | 90 gün | 2026-04-30 |
| 2026-07-01 | 2026-11-01 | 123 gün | 2026-10-01 |
| 2026-07-31 | 2026-11-01 | 93 gün | 2026-10-31 |
| 2026-08-01 | 2026-12-01 | 122 gün | 2026-11-01 |

Test bunu doğruladı. 2026-12-28'de `hbdayaheadenergyoffer_20260831.csv` açıktı, `_20260901.csv` ise 200 ile "No data exists for this period." döndü.

**8. SEEM (örnek).** Bid 40, Offer 30, satıcı kaybı 1.00, alıcı kaybı 0.50.

$$P=\frac{40+30}{2}+\frac{1}{2}(1.00-0.50)=35.25$$

Alıcı 40 - 35.25 - 0.50 = 4.25, satıcı 35.25 - 30 - 1.00 = 4.25 kazanır. Toplam 8.50. Offer üst sınırı 35.10 ise fiyat 35.10 olur: alıcı 4.40, satıcı 4.10, toplam yine 8.50. 10 MW, 15 dakika 2.5 MWh eder, fayda 2.5 × 8.50 = \$21.25 olur. 4 MW'lık en küçük işlem ise 1 MWh'tir.

**9. EIA-930 (gerçek).** SOCO, 2026-12-15, 18:00'de biten saat: 33,336 - 713 = 32,623 MW, dosyadaki talep ile tam eşit. Aynı saatte TVA 23,724 + 590 = 24,314 MW verir, bildirilen talep 24,316'dır.

**10. EQR (gerçek kural).** 2026-07-01'deki bir işlem en geç 2026-10-31'de gelir: 122 gün. 2026-09-30'daki işlem 31 gün sonra gelir.

**11. Strike (gerçek).** 2026-11-02 teslimatı, HE18: GMM 83.15, taban 272.93, beklenen Hub 73.26.

$$K=\max(\max(73.26+10,\ 0),\ 272.93)=272.93$$

HE19'da TMSR fiyatı \$10.09, atanan 343.2 MW. Saatlik kredi: 343.2 × 10.09 = \$3,462.89. RT Hub \$120 olsa bile close-out sıfırdır, çünkü 120 < 272.93. Taban olmasaydı HE19'un GMM strike'ı 76.06 ile fark 43.94 dolar/MWh, tutar ise 343.2 × 43.94 = \$15,080.21 olurdu.
:::

## Veride nerede görürsün

::: veri
| Sistem | Rapor ve yol | Alan veya not |
|---|---|---|
| NYISO, day-ahead LBMP | MIS `damlbmp`, yeni `DAM_LBMP_ZONE`, `DAM_LBMP_GEN` | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)`. 60 dakika başı damgası |
| NYISO, gerçek zaman | MIS `realtime`, yeni `RT_LBMP_ZONE`, `RT_LBMP_GEN` | 5 dakika sonu damgası |
| NYISO, saatlik | MIS `rtlbmp`, yeni `RT_TW_LBMP_ZONE`, `RT_TW_LBMP_GEN` | Zaman ağırlıklı, 60 dakika başı |
| NYISO, yan hizmet | `damasp`, `rtasp`, yeni `DAM_ASP`, `RT_ASP` | Başlangıç damgası |
| NYISO, yük | `pal`, `palIntegrated`, `isolf`, yeni `RT_ACTUAL_LOAD`, `INT_RT_ACT_LOAD`, `ISO_LF` | Tahmin her gün, P-7 listesinde 07:10 ile 08:25 EST arası |
| NYISO, kısıt | `LimitingConstraints`, `DAMLimitingConstraints`, `ExternalLimitsFlows` | 5 dakika sonu, 60 dakika başı. `gridstatus`, `ExternalLimitsFlows` damgasını 5 dakikanın başı sayar |
| NYISO, kimlik | `generatorname.csv`, `load.csv` | PTID, NYISO'nun lokasyon numarasıdır. Örnek PJM 61847, `PJM_GEN_KEYSTONE` 24065. Referans `NYISO_LBMP_REFERENCE` |
| NYISO, uplift | Zonal rapor ay sonundan 20 gün sonra, kaynak bazlı rapor 90 gün sonra | MST §4.1.3.2-4.1.3.4. Dosya adı doğrulanmadı |
| ISO-NE, day-ahead | `/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_YYYYMMDD.csv` | `Location ID`, `Location Name`, `Location Type`, `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |
| ISO-NE, saatlik RT | `.../rt-lmp/lmp_rt_prelim_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv` | Preliminary: `LMP`, `Energy`, `Congestion`, `Loss` |
| ISO-NE, 5 dakika | `.../5min-rt-final/lmp_5min_YYYYMMDD_00-04.csv` | 4 saatlik dosyalar |
| ISO-NE, kimlik | `Location ID` | 4000 Hub, 4001-4008 load zone, 4010-4018 external, 6352-6385 hub node |
| ISO-NE, teklif | `.../da-energy-offer/hbdayaheadenergyoffer_YYYYMMDD.csv`, `.../rt-energy-offer/hbrealtimeenergyoffer_YYYYMMDD.csv`, `.../da-dmd-bid/hbdayaheaddemandbid_YYYYMMDD.csv` | `Masked Asset ID`, `Masked Lead Participant ID`, `Segment Price`, `MW` |
| ISO-NE, uplift | `/transform/csv/loadzonencpc?start=`, `/transform/csv/monthlyassetncpc?month=` | Zone 6 ile 8 gün sonra, varlık yaklaşık 4 ay sonra |
| ISO-NE, DASI | `/transform/csv/daasreservedata?start=&end=`, `/transform/csv/daasstrikeprices?start=&end=` | Clearing price, designated MW, `Strike Price`, `Floor`, `Expected RT Hub LMP` |
| ISO-NE, yük ve yakıt | `hourlysystemdemand?start=&end=`, `fiveminuteestimatedzonalload?start=&end=`, `genfuelmix?start=` | Yakıtta `Marginal Flag` |
| SEEM | southeastenergymarket.com raporları, ücretsiz hesap | Daily: saatlik ağırlıklı ortalama match price. Monthly: min, max, ortalama, ATC. Saklama 3 ay açık, 5 yıl arşiv |
| EIA-930 | `EIA930_BALANCE_2026_Jul_Dec.csv`, API için ücretsiz anahtar | `Demand (MW)`, `Net Generation (MW)`, `Total Interchange (MW)`. 65 sütun, fiyat yok |
| FERC EQR | PUDL `core_ferceqr__transactions`, 2013Q3'ten beri | `Transaction Quantity`, `Price`, `Rate Units`, `Standardized Price`, adlı satıcı. FERC sunucuları test ağından kapalıydı |
| EIA ICE hub | eia.gov/electricity/wholesale | Güneydoğu ve New York yok. Sayfada ERCOT North yazar ama 2022-2026 dosyalarında satırı yoktur, dosyalar yedi ürün taşır |
:::

::: dikkat
**Tuzak listesi, hepsi 2026-12-28.**

- **Saat etiketi.** ISO-NE 2026-11-01'de 25 saat yazar. `.H.INTERNAL_HUB`, `02`'de \$37.10, `02X`'te \$39.49 aldı. `int(hour)` kullanma. İlkbaharda bir saat eksiktir. NYISO'da `Time Zone` sütunu EDT veya EST yazar, yoksa tekrarlanan saat lokasyon başına çıkarılır.
- **Preliminary ve final şeması farklıdır.** Sütun adları ve sayısı değişir. Birleştirirken eşle.
- **"Yok"un birkaç türü var.** Yanıt yola bağlıdır. `/static-transform/csv/histRpts/...`, henüz çıkmamış teklif ya da final fiyat dosyası için 200 ve 31 baytlık "No data exists for this period." döner. Doğrudan `/histRpts/...` yolu 404 ve HTML döner. `loadzonencpc` başlık ve "0 lines" döner. `daasstrikeprices` ve `hourlysystemdemand`, `end` yazılmazsa 500 döner. Yalnız durum koduna bakma.
- **Dosya imzası değişir.** ISO-NE adlarında sondaki boşluklar vardır, örnek `HC.VERNONHL13.8    `. `gridstatus`, `Location`'ın `Location ID`'den daha benzersiz göründüğünü yazar, 2026-10-01 dosyasında ise ikisi bire bir eşleşir. Transfer limit dosyasında yeni arayüz yeni sütun demektir.
- **Yavaş okuma.** Teklif dosyaları ilk erişimde üretiliyor olabilir. 2026-11-01'de bazıları 25-40 saniyede zaman aşımına uğradı, 2026-12-28'de birkaç saniyede geldi. Yeniden dene ve zaman aşımını uzun tut.
- **NYISO dosya kuralları.** MIS'te yalnız son on gün kadarı düz CSV'dir (2026-12-28'deki P-2A listesi), eskisi aylık zip'tedir. Yeni sunucuda her günün ayrı CSV'si vardır. Günlük RT dosyası son aralığa kadar 5 dakikalık RTD, sonrasında 15 dakikalık RTC satırı taşır, ikisini aynı seri sanma. MWH etiketli bazı sütunlar aslında MW'tır. Yeni sunucuda eski rapor liste sayfasının (P-7) karşılığı yoktur, yayım zamanını `Last-Modified` başlığından alırsın.
- **EIA-930.** Aynı yerel gece yarısının UTC saati alana göre değişir: yazın SOCO ve TVA için 05:00, DUK ve FPL için 04:00. Ham değer yanlış olabilir: 2026-11-23'te 20:00'de biten saatte TVA'nın net üretimi 538,146 MW yazar.
- **Web tablosu tarifeyi yenmez.** ISO-NE FCM sayfası 2026-27 için hâlâ \$9,337 gösterir. Market Rule 1 III.13.7.2.5 ise 2026-09-01'den itibaren \$3,500/MWh der.
- **Maske mutlak değildir.** Kalıcı kimlik, ayırt edici `Economic Maximum` ve adlı NCPC kredisi bir varlığı açığa çıkarabilir. Bu bir çıkarımdır, denenmedi. Yapmadan önce kullanım şartlarını oku.
:::
