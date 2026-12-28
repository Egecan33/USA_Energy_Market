---
id: pjm-miso-veri
track: veriye-dokunma
title: "PJM ve MISO'dan veri çekmek"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "PJM Data Miner 2 API Guide, v15, 2026-02-10"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "Anahtar başlığı, rowCount ve startRow, 50,000 satır ve 366 gün sınırı, row_is_current ve version_nbr, _ept ve _beginning_ alanları, feed alan listeleri, 2025-11-01 güvenlik notu"
  - title: "PJM Data Miner 2 Historic Data Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf"
    section: "§III arşiv eşikleri 731 ve 186 gün, §IV arşiv sorgusu kuralları; type süzgeci beş dakikalık feed'de yok"
  - title: "PJM Data Miner sayfası"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2"
    section: "Dakikada 600 ve 6 bağlantı, iç kullanım ve üyelik metni"
  - title: "PJM Data Availability"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-availability"
    section: "Kapalı veri listesi, teklifler için dört ay ve maskeleme, geçmiş veri sınırı"
  - title: "PJM Data Miner Terms of Use"
    url: "https://www.pjm.com/-/media/DotCom/etools/edatafeed/data-license-agreement-edata-feed-data-miner-2.pdf"
    section: "§1 yeniden yayım, §3 erişimin askıya alınması"
  - title: "PJM Data Miner Release Notes"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx"
    section: "18.05, 25.09, 25.11, 26.12 ve 26.12.1 sürümleri; 2026-12-28'de okundu"
  - title: "PJM Manual 11, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.10 ve §2.11 fiyat doğrulama ve yeniden hesap, §2.3 günlük takvim"
  - title: "PJM Operating Agreement, Schedule 1, ER26-3759-000, yürürlük 2026-12-01"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "§1.10.8(e) fiyat düzeltme süreleri, PDF s. 303-304"
  - title: "PJM Manual 33, Rev. 21, yürürlük 2026-04-22"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m33.pdf"
    section: "§2 üyelik ücretleri, §6.1 toplulaştırma testi"
  - title: "PJM LMP Model sayfası ve Bus Model dosyası"
    url: "https://www.pjm.com/markets-and-operations/energy/lmp-model-info.aspx"
    section: "Üç aylık model güncellemeleri. Bus Model, 2026-09-16, 14,098 bus; hub dosyası, 2026-12-16, 12 hub"
  - title: "MISO Market Reports sayfası"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "Rapor listesi, kaldırma planının durdurulması, düzeltme paketleri"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "2026-12-28'de yeniden okundu, HE1 hub satırları, 2,628 düğüm, başlıkta EST notu"
  - title: "MISO real-time data API duyurusu"
    url: "https://www.misoenergy.org/markets-and-operations/rtdataapis/"
    section: "2025-12-12'den beri yalnız JSON, dakikada bir erişim ricası"
  - title: "MISO Public API, GetRealTimeFiveMinExPost"
    url: "https://public-api.misoenergy.org/"
    section: "Rolling ve Previous çağrıları, 2026-12-28; 20261227_rt_lmp_prelim.csv ile karşılaştırma"
  - title: "MISO Data Exchange FAQ, KA-01489"
    url: "https://help.misoenergy.org/knowledgebase/article/KA-01489/en-us"
    section: "Kotalar, günlük yenileme, ABD dışı erişim, bakım, raporla API farkı"
  - title: "MISO Data Exchange User Guide"
    url: "https://cdn.misoenergy.org/MISO%20Data%20Exchange%20User%20Guide674561.pdf"
    section: "Hesap, abonelik, Open API dosyaları"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1 (LMP bileşenleri, ex-ante ve ex-post), §9.1 (fiyat doğrulama, eksik aralık), §9.1.5.1 (saatlik ortalama)"
  - title: "MISO BPM-010 Network and Commercial Models, r22, yürürlük 2026-03-31"
    url: "https://cdn.misoenergy.org/BPM-010%20Network%20and%20Commerical%20Models49557.zip"
    section: "EPNode ve CPNode tanımları, üç aylık model takvimi"
  - title: "MISO Day-Ahead Cleared Offers Readers Guide"
    url: "https://docs.misoenergy.org/marketreports/Day-Ahead%20Cleared%20Offers_Day-Ahead%20Cleared%20Offers%20Readers%20Guide.pdf"
    section: "Sürüm 3.4, 2017-09-19: maskeli birim kodu, sürüm harfi, üç ay"
  - title: "MISO Legal and Privacy"
    url: "https://www.misoenergy.org/meet-miso/legal-and-privacy/"
    section: "Site içeriğinin yeniden yayımı"
  - title: "gridstatus istemci kodu ve CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/fc02dee6f6d1ea5b3caa5ad3530610c225077513/CHANGELOG.md"
    section: "pjm.py, miso.py, miso_api.py, 0.37.0 sonrası sertifika düzeltmesi; main, commit fc02dee; ikincil kaynak"
quiz:
  - q: "Üye olmayan bir kullanıcı PJM'in 14,098 barasının bir haftalık saatlik fiyatını çekecek. Her satır bir bara-saat. Çağrı başına üst sınır 50,000 satır, dakikada 6 bağlantı. Bu çekim en az kaç çağrı ve kaç dakika sürer?"
    choices: ["47 çağrı, 7.83 dakika", "48 çağrı, 8.00 dakika", "8 çağrı, 48 dakika"]
    answer: 1
    why: "Satır sayısı 14,098 × 168 = 2,368,464. 50,000'e bölünce 47.37 çıkar ve yukarı yuvarlanır, çünkü son sayfa da bir çağrıdır: 48 çağrı. 48 / 6 = 8.00 dakika. Yuvarlamayı atlayan 47 sayfa son satırları kaçırır. Bu tahmin Bus Model satır sayısına dayanır, ölçülmüş bir besleme boyutu değildir."
  - q: "MISO `GetRealTimeFiveMinExPost` bir aralığı 13:00 EST etiketiyle veriyor. Bu aralık saatlik MISO dosyasında hangi sütuna girer ve kaç UTC'de başlar?"
    choices: ["HE13, 17:55 UTC", "HE14, 18:00 UTC", "HE13, 18:00 UTC"]
    answer: 0
    why: "Etiket aralığın sonudur. Aralık 12:55 EST'de başlar, 13:00 EST'de biter. EST sabit UTC-5 olduğu için başlangıç 17:55 UTC'dir. HE de saat sonunu gösterir, ⌈780/60⌉ = 13. Etiketi başlangıç sanan kişi 18:00 UTC ve HE14 bulur ve bütün seriyi bir aralık kaydırır."
  - q: "MISO'da 12:05-12:50 arasındaki 10 aralığın LMP'si 30, 12:55 aralığı 90, 13:00 aralığı 150 dolar/MWh olacaktı. 13:00 aralığı eksik kalıyor ve kalanlar doğrulanmış. Yayımlanan saatlik fiyat kaçtır?"
    choices: ["35.45", "40.00", "45.00"]
    answer: 1
    why: "BPM-002 §9.1.5.1 saatin son aralığı eksikse ağırlığını önceki aralığa verir: 12:55 on dakika sayılır. (10 × 30 × 5 + 90 × 10) / 60 = 40.00. 35.45 eksik aralığı atıp 11 değerin ortalamasını alır. 45.00 eksik aralık hiç eksik olmasaydı çıkacak değerdir."
  - q: "MISO ex-ante dosyasında 2026-10-30 HE18 için ILLINOIS.HUB satırları LMP 71.18, MCC 4.61, MLC -3.11 veriyor. Enerji bileşeni kaçtır?"
    choices: ["63.46", "71.18", "69.68"]
    answer: 2
    why: "Dosyada enerji satırı yoktur. MEC = LMP - MCC - MLC = 71.18 - 4.61 + 3.11 = 69.68. MLC negatif olduğu için çıkarınca artı olur. 63.46 işaret hatasıdır. INDIANA.HUB ve MICHIGAN.HUB aynı saatte aynı 69.68'i verir, doğru hesabın sınaması da budur."
  - q: "2026-11-01 sabahı bir analist MISO'da bir rakibin bugünkü üretim planını görmek istiyor. Elindeki kamusal veri hakkında hangisi doğru?"
    choices: ["`_da_co.zip` ertesi gün maskesiz yayımlanır", "Data Exchange anahtarıyla birim bazında çıkış alınır", "Birim planı yayımlanmaz, en yeni teklif dosyası 2026-08-03 piyasa gününe aittir ve maskelidir"]
    answer: 2
    why: "2026-11-01 eksi 90 gün 2026-08-03 eder. Canlı test bunu doğruladı: o dosya 2026-11-01'de çıktı, sonraki gün 404 verdi. Kod rastgeledir, birim adı, tipi ve sahibi yoktur. Data Exchange aynı raporların API yüzüdür, gizli veri açmaz. İsimli pozisyon olarak yalnız FTR sonuçları ve isimli uplift kaydı vardır."
---

PJM ve MISO fiyatlarının çoğu ücretsizdir, ama iki operatör veriyi aynı biçimde vermez. PJM tek bir veri deposu işletir: Data Miner, anahtarlı bir REST API ile açılır. MISO üç kanal işletir: anahtarsız statik dosyalar, anahtarsız canlı JSON ve anahtarlı Data Exchange. Fiyat kendisi aynı kimliğe dayanır, LMP (locational marginal price, bir düğümün marjinal fiyatı) enerji, tıkanıklık ve kayıp bileşenlerine ayrılır. Sorun fiyatın etrafındadır. Aynı saat üç ayrı etiket taşır, aynı fiyatın birkaç sürümü vardır, bir API sınırı dört milyon satırlık bir günü dakikalara yayar. Baz spread, FTR geri hesabı ya da uzlaştırma kontrolü bu katmanın üstünde durur. Bir saatlik kayma ya da çift sayılan bir sürüm sonucu sessizce bozar.

## Nasıl çalışır

Bu derste birkaç kısaltma sürekli geçer. DA day-ahead, RT real-time demektir. D işletme günüdür, D-1 önceki gün, M+1 izleyen aydır. EPT, ABD Doğu saatinin yerel halidir (yazın EDT, kışın EST). EST sabit UTC-5'tir. HE hour ending, yani saat sonudur. BPM, MISO'nun Business Practices Manual kılavuzudur.

### PJM: tek depo, anahtarlı API

2026-02-10 tarihli API Guide 112 Data Miner beslemesini (feed) belgeler, 26.12 ve 26.12.1 sürümleri Aralık 2026'da altı besleme daha ekledi: LMP, yan hizmet fiyatları, yük, tahmin, yakıta göre üretim, toplu kesintiler, kısıtlar, uplift, maskeli teklifler, FTR teklifleri. Tarayıcı arayüzü açıktır. API için ücretsiz anahtar ve PJM araç hesabı gerekir. Üye olmayan kullanıcı `accountmanager@pjm.com` adresine iç kullanımı teyit eden bir e-posta yazar. "Data Miner 2" adı 2020'de "Data Miner" oldu, ama arayüz adresi hâlâ `dataminer2.pjm.com`'dur.

Her besleme `/<feed>` ve `/<feed>/metadata` yollarıyla açılır. Çıktı JSON, XML ya da `format=csv` olur. Anahtar başlıkta gider:

```text
GET https://api.pjm.com/api/v1/da_hrl_lmps?rowCount=50000&startRow=1&row_is_current=true&format=csv
Ocp-Apim-Subscription-Key: <anahtarın>
```

Bu istek biçimi API Guide'dan ve gridstatus kodundan gelir. Tarih filtresini ve besleme başına en eski tarihi metadata yolundan oku. Geçerli bir anahtarla burada test edilmedi.

Data Miner dışında üç açık kaynak daha var. Data Viewer (2026-11-01'de okundu) misafir görünümüyle son 4 ile 72 saati gösterir, IT SCED tahmin fiyatı da dahildir, ama resmi fatura değeri için kullanılmaz. RPM (kapasite müzayedesi), FTR (finansal iletim hakkı) ve LMP Model sayfaları açık XLSX dosyaları verir. Bağımsız piyasa izleyicisi Monitoring Analytics, gizli veriden toplu sonuçlar yayımlar. Toplam tıkanıklık maliyeti gibi katılımcı verisi isteyen toplamlar onun raporlarından okunur.

### MISO: üç kanal

**Market Reports**, `docs.misoenergy.org/marketreports/<ad>` altındaki statik dosyalardır. 2026-11-01'deki katalog sorgusu 235 rapor adı verdi. Hesap gerekmez, dizin listesi yoktur. Dosya adını sen kurarsın:

```text
https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv
```

Günlük dosyalar 2023-01-01'de başlar. Daha eskisi aylık ZIP'lerdedir: `YYYYMM_da_lmp_csv.zip` 2005-04'ten 2015-02'ye, `YYYYMM_da_expost_lmp_csv.zip` 2015-02'den 2022-12'ye, `YYYYMM_rt_lmp_final_csv.zip` 2005-04'ten 2022-12'ye gider. Tek bir günlük DA dosyası 1.2 MB, haftalık 5 dakikalık `_5MIN_LMP.zip` yaklaşık 45 MB'tır.

**Public API**, `public-api.misoenergy.org` adresinde 38 uçlu anahtarsız JSON'dur. Eski "real-time data broker" 2025-12-12'de bitti, adresi artık `no data` döner. Fiyat tarafında yalnız bugün ve en fazla dünü tutar, yani tarih aracı değildir. MISO dakikada birden sık erişmemeni ister. Sayılar metin olarak gelir, sütun sırası uca göre değişir.

**Data Exchange**, Pricing ve Load, Generation and Interchange API'lerini sunar. Ücretsizdir, MISO site hesabı ve API başına abonelik ister. Kota dakikada 100, günde 24,000 çağrıdır. Dakika sınırını aşınca 429, günlük kotayı aşınca `Retry-After` ile 403 döner. Veri günde bir yenilenir: DA yaklaşık 18:45 GMT, RT yaklaşık 08:45 GMT. Yani canlı kanal değildir. İki haftada bir çarşamba 15:30 EDT'de yaklaşık 30 dakika bakım vardır ve 500 hatası verir. MISO'nun FAQ'ı ABD dışından erişimi yalnız IP beyaz listesiyle tanır.

| Sistem | Erişim | Maliyet | Durum, 2026-12-28 testi |
|---|---|---|---|
| PJM Data Miner arayüzü | Açık | Ücretsiz | Kabuk sayfa yanıt verdi |
| PJM Data Miner API | Anahtar ve hesap | Ücretsiz | Anahtarsız 403, yanıt güvenlik cihazından. 2026-11-02'de ABD'deki bir ağdan 401 geldi, yani yalnız anahtar eksikti |
| PJM Data Viewer | Misafir | Ücretsiz | Zaman aşımı; 2026-11-01'de açılmıştı |
| PJM RPM, FTR, LMP Model dosyaları | Açık | Ücretsiz | Açıldı |
| PJM Markets Gateway, FTR Center, Capacity Exchange | Katılımcı | Üyelik | Test edilmedi |
| MISO Market Reports | Açık | Ücretsiz | Açıldı |
| MISO Public API | Açık | Ücretsiz | Açıldı |
| MISO Data Exchange | Hesap, abonelik, ABD ya da beyaz liste IP | Ücretsiz | 403. MISO'nun FAQ'ı bunu onaylı bölgenin dışındaki IP ile açıklar |

Testler çıkış ülkesi kontrol edilmemiş tek bir ağdan, anahtarsız yapıldı. Başka bir adresten davranış farklı olabilir.

### Bir fiyatın yaşam döngüsü

Gerçek zaman fiyatı tek bir sayı değildir. Birkaç aşamadan geçer ve her aşama ayrı yerde durur.

| Aşama | PJM | MISO |
|---|---|---|
| Teslime yakın sinyal, uzlaşmaya girmez | `five_min_itsced_lmps`, iki saatlik IT SCED bakışı | Ex-ante: `GetExAnteLmp`, `_5min_exante_lmp.xlsx` |
| İlk ödeme fiyatı | `rt_unverified_fivemin_lmps`, 5 dakikada bir | Ex-post: `GetRealTimeFiveMinExPost`. Günlük doğrulamaya kadar geçicidir |
| Doğrulanmış | `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | Prelim: `_rt_lmp_prelim.csv`. BPM D+1 12:00 EST der, canlıda D+1 11:19 UTC'de geldi |
| Nihai | `rt_fivemin_mnt_lmps`, `rt_da_monthly_lmps`. M+1, 4. iş günü 10:00, son teyit 2018 | Final: `_rt_lmp_final.csv`. Beşinci iş günü 17:00 EST'ye kadar, canlıda beş örnekte D+2 ile D+4 arası |
| Sonradan düzeltme | Satır sürümü, `version_nbr` | Adlı paketler, örneğin `July 15 2026 Pricing Correction` |

MISO'da ex-ante ile ex-post yalnız zaman farkı değildir, iki ayrı fiyatlama yöntemidir. Ex-ante SCED'den gelir, ex-post SCED-Pricing'den (ELMP) gelir. Uzlaşma yalnız ex-post'u kullanır. 2026-11-01 DA dosyalarında 63,072 düğüm-saatin 39,963'ü yarım sentten fazla ayrıştı, en büyük fark \$2.53 oldu.

Day-ahead tarafında iki operatör de sonucu 13:30 EPT'ye yayımlar. PJM kapısı 11:00, MISO kapısı 10:30 EPT'dir. MISO ex-post dosyası 13:30 ile 16:30 EPT arasında gelir, canlı damga 14:04 EDT oldu.

Bir PJM fiyatı neden sonradan değişir? Manual 11 §2.10-2.11 yeniden hesap sebeplerini sayar: veri girişi hatası, program hatası, kayıt hatası. LPC, PJM'in 5 dakikalık fiyat hesabıdır. Bir iletim kısıtı dört LPC aralığından kısa gecikmeyle girildiyse fiyat değişmez, dört ve üzeriyse yeniden hesaplanır. PJM'in bir süresi de vardır: düzeltilmiş sonuç D'den sonraki 10. takvim günü 17:00'ye kadar yayımlanmazsa ilk sonuç kesinleşir (OA Schedule 1 §1.10.8(e)). MISO'da bir saatte en fazla 11 aralık başarısız olursa ağırlıkları komşulara geçer. Bütün saat başarısızsa ve saat kısıtsız, kıtlık fiyatsızsa ex-post yerine ex-ante gelir. Kısıtlıysa fiyat en iyi kaynaklardan yeniden kurulur.

### Kimlikler

| Konu | PJM | MISO |
|---|---|---|
| En alt seviye | Bara, tam sayı `pnode_id` | EPNode, örneğin `L CIN 08OBRIEN LD` |
| Uzlaşma seviyesi | Aynı pnode ve aggregate'ler | CPNode, örneğin `ALTE.1ROCKGEN`, en çok 14 karakter |
| Sayı | 2026-09-16 tarihli Bus Model'de 14,098 bara, 12 hub | 2026-12-28'de 2,660 CPNode: 1,745 Gennode, 443 Loadzone, 426 Hub, 46 Interface. 1 Aralık modelinden önce 2,628 idi |
| Tip alanı | `pnode_type`, `pnode_subtype` | `Type` sütunu. `.AZ` ARR (auction revenue right) zone'ları içindir |
| Model güncellemesi | Üç ayda bir. 2026: Mar 11, Haz 10, Eyl 16, Ara 16 | Üç ayda bir: Mar 1, Haz 1, Eyl 1, Ara 1 |
| Değişim kaydı | `pnode`: `effective_date`, `termination_date` (aktifse 9999-12-31) | `aggregated-pnode?date=`, `Dead_Node_Report` |

PJM düğüm koordinatı vermez. Konum verisini Critical Energy Infrastructure Information sayar, şebeke şekil dosyası da yayımlamaz. İki piyasada da düğümden santrale haritayı isimleri EIA verileriyle eşleyerek kurarsın.

### Açık olan, gecikmeli açılan, kapalı olan

| Veri | PJM | MISO |
|---|---|---|
| Enerji teklifleri | `energy_market_offers`, dört ay, maskeli | `_da_co.zip`, `_rt_co.zip`, 90 gün, yalnız temizlenen teklifler, rastgele birim kodu |
| Talep ve sanal teklifler | `hrl_da_demand_bids`, `hrl_da_incs_decs`, fiyat noktasına toplu, kimliksiz | `_bids_cb.zip`, 90 gün, teklif seviyesinde, maskeli katılımcı kodu |
| FTR sonuçları | **İsimli**. 2026/27 yıllık 1. tur: 117,990 satır, 244 katılımcı | **İsimli**. Kasım 2026 müzayedesi, kasım dönemi: 121,159 satır, 147 katılımcı |
| Uplift | `gen_specific_uplift_credit`, aylık, bir ay gecikmeli, `generator` alanlı | `_Total_Uplift_by_Resource.xlsx`, isimli CPNode. 2026-12-01 dosyası Eylül 2026'yı kapsar |
| Kapasite | Taahhütler gizli, toplu arz eğrileri açık | ZRC (MISO kapasite kredisi) teklifleri bir ay sonra, isimsiz |
| Birim çıkışı, nodal yük | Kapalı | Hiçbir raporda görünmedi |
| Birim kesintisi | Yalnız toplu | Yalnız toplu |
| Teslimden önce birim planı | Yok | Yok |

Uplift, piyasa gelirinin karşılamadığı maliyeti telafi eden ödemedir. Bu tabloda iki sürpriz var. Rakibin bugünkü planını göremezsin, ama FTR pozisyonunu isimle görürsün. Üretimi kapalı bir santralin uplift kaydı isimle açık olabilir. MISO'nun maskesi sabittir: kılavuz birim kodunu her birime özgü, tutarlı bir numara diye tanımlar ve 2026-09-28 dosyasındaki 1,515 kodun hepsi 2026-09-29 dosyasında da vardır. Baştaki harf rastgeleleştirme sürümünü gösterir, yani maske bir gün sıfırlanabilir. PJM'in maskesinin zamanda sabit olup olmadığı belirsizdir.

PJM'in toplu yayımı M33 §6.1'deki testten geçer: üçten fazla katılımcının verisi ve en az iletim zonu kadar bir alan gerekir. Yakıt karışımı için her yakıtta en az üç kaynak ister.

### Lisans

Fiyat ücretsiz olsa da yeniden yayım serbest değildir. PJM Terms of Use §1 üye olmayanların yeniden yayımını açıkça yasaklar. Data Miner sayfası "internal use only" der, §1 ise "commercial purposes" der, metinler tam örtüşmez. En güvenli okuma şudur: üyelik olmadan dağıtım yok. Associate Membership yılda \$2,500, Full Membership \$5,000'dır (M33 Rev. 21, 2026-04-22). İhlal erişimin askıya alınmasıyla sonuçlanır. MISO'nun site koşulları içeriğin yeniden yayımını yasaklar ve piyasa verisi için ayrı bir istisna yazmaz. Bunlar hukuk görüşü değildir.

## Hesap

Bu dersin hesabı fiyatı üretmez, fiyatı doğru okur. Beş hesap var: çekim bütçesi, saat etiketi, 5 dakikadan saate geçiş, enerji bileşeni ve yayım tarihi.

### Çekim bütçesi

::: formul
$$R = L \times I \times D$$

$$C=\left\lceil\frac{R}{r_{max}}\right\rceil,\qquad T=\frac{C}{c}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $R$ | Çekilecek satır sayısı | Satır | Tanım |
| $L$ | Konum sayısı. PJM baraları için 14,098 | Konum | PJM Bus Model, Eylül 2026 |
| $I$ | Gündeki aralık. 5 dakikada 288, saatlikte 24. Geri alınan günde 300 ve 25 | Aralık/gün | Tanım |
| $D$ | Gün sayısı | Gün | Tanım |
| $r_{max}$ | Çağrı başına üst sınır, 50,000 | Satır/çağrı | PJM API Guide |
| $C$ | Çağrı sayısı. Son sayfa da çağrıdır, bu yüzden yukarı yuvarlanır | Çağrı | Tanım |
| $c$ | Hız sınırı. Üye 600, üye olmayan 6 | Bağlantı/dk | PJM Data Miner sayfası |
| $T$ | Yanıt süresi hariç alt sınır | Dakika | Tanım |

$L$ bir tahmindir. 14,098 Bus Model satır sayısıdır, besleme satırı değil. Beslemede hub ve zone gibi aggregate'ler de vardır. `gridstatus` notlarına göre geçmiş bir saat 13,018 düğüm döndürür. Gerçek sayıyı `totalRows` ile doğrula.

MISO'da bütçe başka bir şekle girer. Market Reports için çağrı sayısı dosya sayısıdır, yani gün başına bir istek. Data Exchange'te iki sınır birlikte işler: dakikada 100 çağrıyla 24,000'lik günlük kota $24{,}000/100=240$ dakikada biter. Sayfa boyutu MISO tarafından sabittir, değeri kaynaklarda yoktur.

### Saat etiketi

::: formul
MISO dosyasında $d$ günü, $h$ saat sonu için, yılın her günü:

$$t^{UTC}_{bas}=d+(h-1)\,\text{saat}+5\,\text{saat},\qquad t^{UTC}_{son}=t^{UTC}_{bas}+1\,\text{saat}$$

MISO Public API'de bir aralığın etiketi $\ell$ ise:

$$h=\left\lceil\frac{\ell}{60}\right\rceil,\qquad t^{EST}_{bas}=\ell-5\,\text{dakika}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $d$ | Dosyadaki piyasa günü, EST gece yarısında başlar | Tarih | MISO dosya başlığı |
| $h$ | Hour ending, saat sonu. HE1 = 00:00-01:00 EST | 1-24 | MISO dosya başlığı |
| 5 saat | EST ile UTC farkı. Yaz saatinde değişmez | Saat | MISO dosya başlığı, canlı test |
| $\ell$ | Gece yarısından beri dakika olarak aralık sonu. Aralık 5 ile 1440 arasıdır, 00:00 etiketi önceki günün 1440'ıdır | Dakika | Canlı test, BPM-002 §9.1.5.1 |

Etiketin aralık sonu olduğunu iki kanıt gösterir. Birincisi 2026-12-28'de yinelenen canlı testtir: 17:05-18:00 etiketlerinin ortalaması 2,660 düğümün hepsinde `20261227_rt_lmp_prelim.csv` HE18 değerini 0.005 içinde verdi. 17:00-17:55 etiketleri \$15.87'ye kadar ıskaladı. İkincisi BPM-002 §9.1.5.1'dir: bir saatin aralıklarını 1205'ten 1300'e kadar sayar.

| Konu | PJM | MISO dosyaları | MISO Public API |
|---|---|---|---|
| Zaman işareti | `datetime_beginning_utc`, aralık başı | `HE 1`-`HE 24`, saat sonu | `INTERVAL`, aralık sonu |
| Saat dilimi | UTC alanı var, `_ept` alanları yaz saatini izler | Yıl boyu EST | Yıl boyu EST |
| Geri alınan gün | 25 saat | 24 sütun | EST'de 24 saat |
| Birleştirme anahtarı | `datetime_beginning_utc` | Yukarıdaki formül | Yukarıdaki formül |

MISO'da day-ahead kapıları EPT'dir, dosya saatleri EST'dir. Aynı piyasada iki saat dili yan yana durur.

### 5 dakikadan saate

::: formul
$$LMP^{RT}_{h}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y},\qquad \sum_{y}\tau_y=60$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $LMP_y$ | $y$ aralığının 5 dakikalık ex-post LMP'si | \$/MWh | MISO BPM-002 r27 §9.1.5.1 |
| $\tau_y$ | Aralığın ağırlığı, normalde 5 | Dakika | Aynı |
| $LMP^{RT}_{h}$ | Saatlik gerçek zaman fiyatı | \$/MWh | Aynı. Dosyada saat sütunu |

Eksik aralık kuralı BPM-002 §9.1.5.1'dedir:

- **Ortadaki aralık eksikse** iki komşu ağırlığı bölüşür. 1225 eksikse 1220 ve 1230 her biri 7.5 dakika sayılır.
- **Yan yana iki aralık eksikse** iki kenar komşu bölüşür. 1225 ve 1230 eksikse 1220 ve 1235 her biri 10 dakika sayılır.
- **Saatin başı eksikse** ağırlık sonrakine geçer. 1205 eksikse 1210 on dakika sayılır.
- **Saatin sonu eksikse** ağırlık öncekine geçer. 1300 eksikse 1255 on dakika sayılır.

Ağırlık saatin dışına çıkmaz ve toplam 60 dakika kalır. Bu kural MISO'nundur. PJM'de 12 temiz aralıkta hesap aynı basit ortalamaya iner. Başarısız aralıkta M11 §2.10 fiyatı başka veriden ya da komşu aralıktan yeniden hesaplar, bir ağırlık kuralı vermez.

### Enerji bileşeni

::: formul
$$MEC_i = LMP_i - MCC_i - MLC_i$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $MEC_i$ | Marginal Energy Component, sistemin enerji fiyatı | \$/MWh | MISO BPM-002 §5.1 |
| $MCC_i$ | Marginal Congestion Component, tıkanıklık | \$/MWh | Aynı |
| $MLC_i$ | Marginal Loss Component, kayıp | \$/MWh | Aynı |

| Konu | PJM | MISO |
|---|---|---|
| Enerji bileşeni | Yayımlanır: `system_energy_price_da`, `system_energy_price_rt` | Dosyalarda ve açık JSON'da yok, çıkarmayla bulunur. Anahtarlı Data Exchange `mec` alanı taşır (istemci kodu) |
| Tıkanıklık | `congestion_price_da`, `_rt` | `Value = MCC` satırı |
| Kayıp | `marginal_loss_price_da`, `_rt` | `Value = MLC` satırı |
| Toplam | `total_lmp_da`, `_rt` | `Value = LMP` satırı |
| İstisna | `rt_unverified_fivemin_lmps` ve `five_min_itsced_lmps` enerji sütunu taşımaz, çıkarmayla bulunur | Yok |

MISO'da bir saatte $MEC$ her düğümde aynıdır. Bu, çekilen dosya için ucuz bir doğruluk testidir.

### Yayım tarihi ve arşiv sınırı

::: formul
$$D^{yayim}_{MISO}=D+90\ \text{gün}\qquad D^{yayim}_{PJM}\approx D+4\ \text{ay}$$

$$D^{arsiv}=D^{bugun}-N$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $D$ | Teklifin piyasa günü | Tarih | MISO dosya adı |
| $D^{yayim}_{MISO}$ | Teklif dosyasının çıkış günü. 06:19-07:19 UTC arası | Tarih | Canlı `Last-Modified`, sekiz ölçüm |
| $D^{yayim}_{PJM}$ | PJM teklif yayımı. Kaynak "four month delay" der, gün sayısı vermez | Tarih | PJM Data Availability |
| $N$ | Arşiv eşiği. `da_hrl_lmps`, `rt_hrl_lmps` 731, `rt_fivemin_hrl_lmps` 186 | Gün | PJM Historic Data Guide |

Arşiv sadece eski veri değildir, başka bir sorgu türüdür. Arşiv sorgusu tek bir UTC takvim yılında kalır, sıralama yapamaz, yalnız tarih, tip, `row_is_current` ve `version_nbr` ile süzer. Beş dakikalık besleme tip filtresini hiç kabul etmez. Yani tek bir pnode'un eski geçmişini doğrudan alamazsın. Sınırı aşan sorgu hata verir. Tarih aralığı da 366 günü aşamaz (API Guide).

## Örnek

::: ornek
**Adım 1 gerçek MISO satırlarını kullanır. Adım 2 ve 6 tarih hesabıdır. Adım 3 ve 5'teki fiyatlar örnektir. Adım 4 Bus Model sayısıyla yapılan bir tahmindir.**

**Adım 1. Enerji bileşenini çıkar.** Kaynak `20261101_da_expost_lmp.csv`, HE1.

| Hub | LMP | MCC | MLC | Türetilen MEC |
|---|---:|---:|---:|---:|
| INDIANA.HUB | 33.41 | 4.72 | 1.51 | 27.18 |
| ILLINOIS.HUB | 28.77 | 1.70 | -0.11 | 27.18 |
| MINN.HUB | 19.65 | -5.70 | -1.83 | 27.18 |
| ARKANSAS.HUB | 14.85 | -11.53 | -0.80 | 27.18 |

$MEC$ dört hubda da 27.18'dir, dosyada her saat 2,628 düğümün hepsinde aynıydı. Indiana ile Arkansas arasındaki baz $33.41-14.85=18.56$ dolardır. Bunun $4.72-(-11.53)=16.25$ doları tıkanıklık, $1.51-(-0.80)=2.31$ doları kayıptır.

**Adım 2. Saati hizala.** Aynı saatin üç etiketi, EST'de 12:00-13:00:

| Etiket | 2026-01-15 | 2026-07-15 |
|---|---|---|
| MISO dosyası | HE13 | HE13 |
| MISO Public API | 12:05-13:00 | 12:05-13:00 |
| UTC başlangıç, PJM `datetime_beginning_utc` | 17:00 | 17:00 |
| PJM EPT saat başı | 12:00 EST | 13:00 EDT |

Geri alınan gün daha serttir. 2026-11-01'de HE1, 05:00-06:00 UTC'dir ve yerel saatte 01:00 EDT ile başlar. HE2, 06:00-07:00 UTC'dir ve yerel saatte 01:00 EST ile başlar. Duvar saati 01:00-02:00'yi iki kez gösterir, MISO dosyası iki ayrı sütun yazar.

**Adım 3. Saatlik fiyatı kur.** Örnek bir CPNode, HE13 (12:05-13:00 etiketleri). Hemen önceki 12:00 etiketi 30.10 dolardır ve HE12'ye aittir.

| Etiket | LMP | Etiket | LMP |
|---|---:|---|---:|
| 12:05 | 31.20 | 12:35 | 34.05 |
| 12:10 | 30.85 | 12:40 | 33.60 |
| 12:15 | 32.40 | 12:45 | 35.90 |
| 12:20 | 33.10 | 12:50 | 41.30 |
| 12:25 | 44.20 | 12:55 | 52.75 |
| 12:30 | 36.20 | 13:00 | 64.90 |

Toplam 470.45, temiz saatlik fiyat $470.45/12=39.2042$ dolardır.

| Durum | Ağırlık | Fiyat | Fark |
|---|---|---:|---:|
| Temiz saat | Hepsi 5 dakika | 39.2042 | |
| Etiketi aralık başı sanma (12:00-12:55) | 13:00 dışarıda, 12:00 içeride | 36.3042 | -2.9000 |
| 12:25 eksik, kural | 12:20 ve 12:30 7.5 dakika | 38.4083 | -0.7958 |
| 12:25 eksik, 11 değerin ortalaması (yanlış) | Yok | 38.7500 | -0.4542 |
| 12:25 ve 12:30 eksik, kural | 12:20 ve 12:35 10 dakika | 38.1000 | -1.1042 |
| 13:00 eksik, kural | 12:55 10 dakika | 38.1917 | -1.0125 |
| 13:00 eksik, 11 değerin ortalaması (yanlış) | Yok | 36.8682 | -2.3360 |

Etiket hatası en büyük hatadır, çünkü saatin sonundaki sıçramayı başka saate atar. Fark tam $(30.10-64.90)/12=-2.90$ dolardır.

**Adım 4. Çekim bütçesini çıkar.** PJM, $L=14{,}098$, $r_{max}=50{,}000$.

| Çekim | $R$ | $C$ | Üye olmayan, 6/dk | Üye, 600/dk |
|---|---:|---:|---:|---:|
| Tek bara, 1 gün, 5 dakika | 288 | 1 | 0.17 dk | 0.1 sn |
| Tüm baralar, 1 gün, saatlik | 338,352 | 7 | 1.17 dk | 0.7 sn |
| Tüm baralar, 1 gün, 5 dakika | 4,060,224 | 82 | 13.67 dk | 8.2 sn |
| Geri alınan gün, 5 dakika | 4,229,400 | 85 | 14.17 dk | 8.5 sn |
| Tüm baralar, 1 yıl, saatlik | 123,498,480 | 2,470 | 6.86 saat | 4.12 dk |
| Arşivde 31 gün, 5 dakika | 125,866,944 | 2,518 | 6.99 saat | 4.20 dk |

Üçüncü satırda yuvarlamasız hesap $4{,}060{,}224/300{,}000=13.53$ dakikadır. Sayfalar tam sayı olduğu için 13.67 dakika olur.

Son satır arşiv kuralının bedelidir. 186 günden eski 5 dakikalık veride bir pnode'u süzemezsin. 31 günün tek pnode'u için de bütün tarihi çeker, sonra kendi tarafında süzersin. Tip filtresi burada işe yaramaz, çünkü bu besleme onu kabul etmez. Arşiv dışında aynı pnode'un 31 günü 8,928 satırdır, yani tek çağrı.

MISO'da aynı işler dosya sayısıdır. 2023-01-01 ile 2026-10-31 arasındaki günlük DA dosyaları 1,400 adettir. Dosya başına 1.2 MB ile yaklaşık 1.68 GB eder. Beklenen satır sayısı da kontroldür. 2026-11-01 dosyasında 2,628 düğüm ve 3 değer `Value` satırı olarak 7,884 satır verir; o günkü `Rolling` çağrısının 404,712 satırı 154 aralığa bölününce tam 2,628 çıkar. 2026-12-28'de aynı kontrol 239,400 / 90 = 2,660 verdi, yani yeni düğüm sayısını.

**Adım 5. Sürüm filtresi.** Örnek bir PJM saatinde 12 aralık 40.00 dolardır. Bir aralık ilk sürümde 100.00 yazılmış, sonra 40.00'a düzeltilmiştir. `row_is_current` süzülmezse 13 satır gelir.

| Yöntem | Hesap | Sonuç |
|---|---|---:|
| Doğru, `row_is_current=true` | 12 satırın ortalaması | 40.00 |
| Yanlış, bütün satırların ortalaması | $580/13$ | 44.62 |
| Yanlış, toplam bölü 12 | $580/12$ | 48.33 |

Satır sayısı kontrolü bu hatayı yakalar. Bir saatte 12'den fazla satır görürsen dur.

**Adım 6. Tarih sınırlarını bul.** Tarih 2026-11-01.

| Soru | Hesap | Sonuç |
|---|---|---|
| En yeni MISO teklif dosyası | 2026-11-01 eksi 90 gün | 2026-08-03. Canlı testte `20260803_da_co.zip` 200, `20260804_da_co.zip` 404 döndü |
| En yeni PJM teklifi | 2026-11-01 eksi dört ay | Yaklaşık 2026-07-01. Tam gün kuralı kaynakta yok |
| PJM saatlik arşiv sınırı | 2026-11-01 eksi 731 gün | Yaklaşık 2024-10-31 |
| PJM 5 dakikalık arşiv sınırı | 2026-11-01 eksi 186 gün | Yaklaşık 2026-04-29 |

Arşiv sınırları yaklaşıktır, çünkü eşiğin hangi saatte uygulandığı metinde yok. Sınırı aşan sorgu hata verdiği için sorguyu sınırın iki yanında böl. MISO kuralı 2026-12-28'de yeniden sınandı ve tuttu: `20260929_da_co.zip` 200, `20260930_da_co.zip` 404 döndü.
:::

## Veride nerede görürsün

::: veri
| Ne arıyorsun | PJM Data Miner | MISO |
|---|---|---|
| DA LMP | `da_hrl_lmps`: `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` | `YYYYMMDD_da_expost_lmp.csv`: `Node`, `Type`, `Value`, `HE 1`-`HE 24` |
| RT canlı, 5 dakika | `rt_unverified_fivemin_lmps` | `GetRealTimeFiveMinExPost/Current`, `INTERVAL` |
| RT doğrulanmış | `rt_fivemin_hrl_lmps`, `rt_hrl_lmps`, `_rt` alanları | `YYYYMMDD_5MIN_LMP.zip` (haftalık), `YYYYMMDD_rt_lmp_final.csv` |
| RT uzlaşma doğrulaması | `rt_fivemin_mnt_lmps`, `rt_da_monthly_lmps` | Düzeltme paketleri, Market Reports sayfası |
| Düğüm ve hub tanımı | `pnode`, `agg_definitions` (`bus_pnode_factor`) | `aggregated-pnode?date=`, `Dead_Node_Report_YYYYMMDD.xls` |
| Kısıt | `da_marginal_value`, `rt_marginal_value`, `da_transconstraints` | `_da_bc.xls`, `_rt_bc.xls`, `YYYY_da_bc_HIST.csv`, `/api/BindingConstraints/RealTime` |
| Yük ve tahmin | `hrl_load_metered`, `load_frcstd_7_day`, `very_short_load_frcst` | `_df_al.xls`, `_rf_al.xls`, `/api/RealTimeTotalLoad` |
| Yakıt karışımı | `gen_by_fuel` | `/api/FuelMix`, `_sr_gfm.xlsx`, `_rt_mf.xlsx` |
| Teklif | `energy_market_offers`: `unit_code`, 10 MW-fiyat çifti, `no_load_cost`, `cold_start_cost` | `_da_co.zip`: `Unit Code`, 10 fiyat-MW çifti, temizlenen MW |
| Sanal teklif | `hrl_da_incs_decs`, `day_inc_dec_utc` | `_bids_cb.zip`: `Market Participant Code`, `MW`, `LMP`, tip F, P, D, I |
| Uplift | `gen_specific_uplift_credit`: `generator`, `pnode_id` | `_Total_Uplift_by_Resource.xlsx` |

PJM alan adları API Guide'dan ve gridstatus kodundan gelir. PJM API burada anahtarla çalıştırılmadı, canlı satır görülmedi. MISO dosyaları 2026-11-01'de ve yeniden 2026-12-28'de açılıp okundu.
:::

::: dikkat
**Dosya adındaki tarih aynı şeyi demez.** `20261030_da_expost_lmp.csv` piyasa günü 10/30'dur. `20261030_da_bc.xls` piyasa günü 10/31'i, `20261030_rt_pbc.csv` piyasa günü 10/29'u yazar. Yük, yakıt ve kısıt dosyalarında ad yayım tarihidir. Tarihi dosyanın içinden oku.

**MISO prelim dosyası kaybolur.** 2026-12-28'de yalnız beş `rt_lmp_prelim` dosyası vardı: 12/23 ile 12/27 arası. 12/22 prelim dosyası final gelince gitti. Revizyon ölçeceksen günlük kaydet. Fark raporla API arasında da çıkabilir: MISO raporları tek seferlik görüntü sayar, API değerini "correct" olarak tanımlar.

**PJM eski sorguyu eski sonuçla yanıtlayabilir.** gridstatus'a göre Data Miner daha önce gördüğü sorguyu o anki sonuç kümesiyle yanıtlayabilir. Sorun Eylül 2026 model güncellemesinden sonra görüldü. İstemci bu yüzden açık `startRow` kullanır ve her sayfada `totalRows` kontrol eder. Sayfalarda `totalRows` değişirse çekimi baştan yap. Bu bilgi ikincildir.

**EPT ile süzme.** gridstatus'a göre Data Miner tekrarlanan saatteki bir EPT değerini standart saat okur. 1:00 EDT isteği 1:00 EST saatini döndürdü. UTC ile süz.

**Silinen düğümler.** Aktif düğüm listesiyle iç birleştirme yaparsan emekli düğümün bütün geçmişi düşer. gridstatus bu hatayla bir saatte 13,018 yerine 11,681 düğüm döndürüyordu. Birleştirmeyi tarih penceresiyle yap.

**Saatlik MISO dosyası üretici gelirini vermez.** Yük saatlik fiyatla, üretici 5 dakikalık fiyatla uzlaşır. Üretici gelirini `_5MIN_LMP.zip`'ten kur.

**`.xls` ve başlık satırları.** MISO'nun bazı raporları eski ikili `.xls`'tir ve başlıktan önce başlık metni satırları taşır. Okuyucu kılavuzlarının bir kısmı 2013-2018 tarihlidir.
:::

::: dikkat
**Son ve beklenen değişiklikler, 2026-12-28 itibarıyla.**

- **PJM, 2026-12-01.** Regulation Redesign Phase 2 yürürlüğe girdi. RegUp ve RegDn artık ayrı üründür. Aynı gün canlıya geçen Data Miner 26.12 dört yeni besleme ekledi, yan hizmet LMP beslemelerinde birleşik etiketleri kaldırdı. Eski adı okuyan kod kırılır. Sürüm 25.09 zaten `reg_prices` sütunlarını yeniden adlandırdı. Sürüm 26.12.1 (2026-12-21) saatlik net yükü ve tahminini ekledi.
- **MISO rapor planı, belirsiz.** MISO fiyat ve yük raporlarını kaldırma planını durdurdu, ama FAQ hâlâ "will eventually discontinue" der. İki metin de tarihsizdir. Yalnız `docs.misoenergy.org` üstüne kurulan bir boru hattı bir gün kaynağını kaybedebilir.
- **gridstatus 0.37.0 (2026-10-23).** PyPI sürümü MISO'nun anahtarlı ağ geçidine bağlanamaz, çünkü sertifika demeti eskidir. Düzeltme yalnız `main` dalındadır. PJM için `PJM_API_KEY` ister. Kodda PJM sitesinden alınmış gömülü bir anahtar vardır, onu kullanma.
- **Sürümsüz değişim.** PJM 2025-11-19'da `day_gen_capacity` verisini 2012'den yeniden yükledi, bu beslemede `version_nbr` yok. Yani geçmiş sürüm izi bırakmadan değişebilir. Çektiğin dosyayı çekim tarihi, `Last-Modified` ve varsa `version_nbr` ile sakla.
:::
