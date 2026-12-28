---
id: gridstatus
track: veriye-dokunma
title: "gridstatus: operatörleri tek istemciyle okumak"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "gridstatus README"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/README.md"
    section: "Kapsam, erişim, tarih yorumu, açık ve barındırılan ürün farkı"
    date: "2026-11-01"
  - title: "gridstatus CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md"
    section: "v0.37.0 (get_lmp, save_to), PJM 13,018 düğüm düzeltmesi, ERCOT Capped sütunları, MISO sertifikası"
    date: "2026-10-22"
  - title: "gridstatus PyPI sayfası, sürüm listesi"
    url: "https://pypi.org/project/gridstatus/"
    section: "Son sürüm 0.37.0, 2026-12-28'de okundu"
    date: "2026-10-23"
  - title: "gridstatus kaynak kodu: decorators.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/decorators.py"
    section: "support_date_range, varsayılan error=\"ignore\", date_range_maker"
  - title: "gridstatus kaynak kodu: nyiso.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/nyiso.py"
    section: "Congestion işaret çevirimi, Energy türetimi, aralık etiketi haritası"
  - title: "gridstatus kaynak kodu: miso.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso.py"
    section: "Energy = LMP - Loss - Congestion, sabit EST"
  - title: "gridstatus kaynak kodu: pjm.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py"
    section: "rt_unverified_fivemin_lmps enerji türetimi, row_is_current, arşiv tarihi"
  - title: "gridstatus kaynak kodu: caiso.py"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "MCE, MCC, MCL, MGHG eşlemesi, sleep=5, 31 günlük pencere"
  - title: "gridstatus .env.template"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/.env.template"
    section: "Operatör başına kimlik değişkenleri, ERCOT coğrafi kısıt notu"
  - title: "Grid Status API OpenAPI spesifikasyonu, sürüm 1.3.0"
    url: "https://api.gridstatus.io/openapi.json"
    section: "/v1/datasets/{dataset_id}/query parametreleri, /datasets/{id}/audit, block-pricing, shift-factors"
    date: "2026-12-28"
  - title: "Grid Status: MCP Server"
    url: "https://docs.gridstatus.io/developers/ai-agents/mcp-server.md"
    section: "Adres, oturum açma, araç listesi"
    date: "2026-12-28"
  - title: "gridstatusio README ve gs_client.py"
    url: "https://github.com/gridstatus/gridstatusio/blob/409698c85c5726239532c350b66a8f868b4c5dde/gridstatusio/gs_client.py"
    section: "get_dataset, üst veri alanları, max_retries=5, sayfalama"
  - title: "Grid Status: LMP Dataset Overviews"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "NYISO işareti, ERCOT tıkanıklık vekili, veri kümesi adları"
  - title: "Grid Status: Handling Time"
    url: "https://docs.gridstatus.io/developers/concepts/handling-time.md"
    section: "Varsayılan UTC, end_time hariç, saatsiz tarih UTC sayılır"
  - title: "Grid Status: Publish Time"
    url: "https://docs.gridstatus.io/developers/concepts/publish-time.md"
    section: "publish_time parametresinin biçimleri"
  - title: "Grid Status: Rate Limits"
    url: "https://docs.gridstatus.io/grid-status-api/rate-limits.md"
    section: "Basic ve Standard sınıfları"
  - title: "Grid Status: Data Exporter"
    url: "https://docs.gridstatus.io/data/data-exporter.md"
    section: "Dışa aktarım sınırları: 50,000 ve 10M satır"
  - title: "Grid Status fiyat sayfası JavaScript parçası"
    url: "https://www.gridstatus.io/_mkt-assets/PricingPage-DVvwf1Gi.js"
    section: "Free, Professional ve Enterprise sınırları. 2026-11-01'de okundu, 2026-12-28'de 404"
    date: "2026-11-01"
  - title: "Grid Status Terms of Use"
    url: "https://www.gridstatus.io/legal/terms_of_use.pdf"
    section: "§1.1.1, §1.2, §4.1, §4.2, §4.4"
    date: "2026-04-02"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "50,000 satır sınırı, anahtar, üye olmayan başvurusu"
  - title: "PJM Data Miner 2 Historic Data Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-historic-data-guide.pdf"
    section: "Arşiv eşikleri 186 ve 731 gün, arşiv filtreleri, sınırı aşan sorgu hatası"
  - title: "PJM Bus Model"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-bus-model-updates/lmp-bus-model.xlsx"
    section: "14,098 bara: 11,793 LOAD, 2,153 GEN, 152 EHV"
    date: "2026-09-16"
  - title: "PJM Data Miner 2 sayfası"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2"
    section: "Dakikada 600 bağlantı üye, 6 bağlantı üye olmayan"
  - title: "NYISO Market Administration and Control Area Services Tariff (MST)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Marcy referans barası), §17.1.1 (LBMP bileşenleri)"
    date: "2026-12-07"
  - title: "EIA: NYISO 5 dakikalık bölge fiyatları, 2025 1. çeyrek"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q1.csv"
    section: "11 bölge için LMP, Congestion ve Loss sütunları"
    date: "2025-06-24"
  - title: "EIA: NYISO 5 dakikalık bölge fiyatları, 2025 2. çeyrek"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_rt_5min_zones_2025Q2.csv"
    section: "Aynı sütunlar, 2025-06-23'e kadar"
  - title: "MISO Real-Time Five Minute Ex-Post LMP, açık API"
    url: "https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current"
    section: "INTERVAL, CPNODE, LMP, MLC, MCC; aralık 2026-12-28 07:00 EST"
    date: "2026-12-28"
  - title: "EIA Open Data API belgesi"
    url: "https://www.eia.gov/opendata/documentation.php"
    section: "Çağrı başına 5,000 satır, api_key"
  - title: "PUDL Data Access"
    url: "https://docs.catalyst.coop/pudl/en/nightly/data_access.html"
    section: "Kapsanan kaynaklar, Parquet, DuckDB, anonim S3"
quiz:
  - q: "Ham NYISO satırı: LBMP 52.00, Marginal Cost Losses 1.50, Marginal Cost Congestion -4.00 dolar/MWh. LMP = Energy + Congestion + Loss kimliğini koruyan normalize Energy kaçtır?"
    choices: ["46.50", "50.50", "54.50", "48.50"]
    answer: 0
    why: "Yayımlanan işaret ters olduğu için Congestion önce +4.00 olur. Energy = 52.00 - 1.50 - 4.00 = 46.50. 54.50, işareti çevirmeden çıkarmanın sonucudur: 4.00 dolarlık tıkanıklık enerjiye eklenmiş olur. Ters işaret, bu derste kullanılan EIA dosyasındaki tıkanıklıklı 37,327 aralığın hepsinde tutar."
  - q: "Free planda 100 düğümün 5 dakikalık serisini çekiyorsun. 500,000 satırlık aylık kota kaç günlük veriye yeter?"
    choices: ["5.8 gün", "17.4 gün", "30 gün", "208 gün"]
    answer: 1
    why: "Günlük satır 100 x 288 = 28,800. 500,000 / 28,800 = 17.4 gün. 30 günlük tam ay 864,000 satır ister, yani kotayı yüzde 72.8 aşar. Sınıra çarpan şey düğüm sayısı ile aralık uzunluğunun çarpımıdır. İstek sayısı değildir."
  - q: "Barındırılan API'de ERCOT için start=\"2026-11-01\", end=\"2026-11-02\" gönderiyorsun. Saatsiz tarihler UTC sayılır, bitiş hariçtir. Hangi Central pencereyi alırsın?"
    choices: ["1 Kasım 00:00 ile 2 Kasım 00:00 arası, 25 saat", "31 Ekim 19:00 CDT ile 1 Kasım 18:00 CST arası, 24 saat", "1 Kasım 05:00 ile 2 Kasım 06:00 arası, 25 saat", "31 Ekim 18:00 CDT ile 1 Kasım 19:00 CST arası, 26 saat"]
    answer: 1
    why: "00:00 UTC, 1 Kasım'da 19:00 CDT önceki akşamdır. 2 Kasım 00:00 UTC ise saat geri alındığı için 18:00 CST'dir. Pencere 24 saattir. Piyasa gününün son 6 saatini kaçırır, önceki günden 5 saat alır. Doğru pencere 05:00Z ile 06:00Z arasıdır ve 25 saattir."
  - q: "PJM'de 200 gün öncesinin tek bir pnode'una ait 5 dakikalık veriye ihtiyacın var. Sorun nedir?"
    choices: ["186 günden eski veri silinmiştir", "Veri arşivdedir, arşiv sorgusu pnode ile süzülemez, bu yüzden tür içindeki bütün satırlar iner", "Üye olmayan hesap arşive giremez", "Bu veri yalnız saatlik olarak kalır"]
    answer: 1
    why: "rt_fivemin_hrl_lmps 186 günde arşive geçer. Arşiv sorgusu yalnız tarih, tür, row_is_current ve version_nbr ile süzer. İstemci filtrelemeyi indirdikten sonra yapar. Bus modelindeki 14,098 bara ile bir gün 4,060,224 satırdır, üye olmayan hızıyla 82 çağrı ve 13.7 dakika. Sen o günden yalnız 288 satır istiyorsun."
  - q: "Central saatte üç günlük bir aralık istedin: 31 Ekim, 1 Kasım, 2 Kasım 2026. Tek hub, 5 dakikalık. Hata görmedin ama 576 satır geldi. En olası açıklama hangisidir?"
    choices: ["Tam sonuç zaten 576 satırdır", "Hub o üç gün boyunca fiyat üretmemiştir", "Tarih aralığı bir parçada başarısız olmuş, varsayılan error=\"ignore\" hatayı yazıp devam etmiştir: tam bir gün eksiktir", "Saat geri alındığı için 300 satır çift sayılmıştır"]
    answer: 2
    why: "Beklenen satır 288 + 300 + 288 = 876. Eksik 300 satır tam olarak 25 saatlik 1 Kasım'a denk gelir. support_date_range aralığı parçalara böler, varsayılan error=\"ignore\" başarısız parçayı atlar. 0.37.0 ile kurulan deneme tam olarak 576 satır verir. Bu yüzden sonucu beklenen satır sayısıyla karşılaştır, satır varlığını başarı sayma."
---

`gridstatus`, ABD şebeke operatörlerinin kamuya açık verisini Python'dan tek pakette okuyan açık kaynak bir istemcidir. ABD'de tek bir piyasa veri platformu yoktur. Yedi ISO/RTO (Independent System Operator ve Regional Transmission Organization, toptan piyasayı ve iletimi işleten bağımsız kuruluşlar) ile federal istatistik kurumu EIA (Energy Information Administration) ayrı sunucu, ayrı kimlik doğrulama ve ayrı saat kuralı kullanır. `gridstatus` bu farkları operatör sınıflarının arkasına koyar. Aynı şirketin barındırılan Grid Status API'si ise veriyi kendi arşivinde tek şemaya çevirir. Bu ikiliyi tanımak önemlidir, çünkü ABD piyasa analizinde pahalı hatalar çoğu zaman modelde değil, veri çekişinde doğar: ters işaretli congestion, sessizce düşen bir gün, yerel saat sanılan UTC, ay ortasında biten satır kotası. Ders bu dört hesabı sayıyla kurar.

## Nasıl çalışır

### İki ürün, bir şirket

| | `gridstatus` | Grid Status API ve `gridstatusio` |
|---|---|---|
| Durum, 2026-12-28 | 0.37.0, PyPI yüklemesi 2026-10-23 | `gridstatusio` 0.16.1, 2026-10-15. API spec 1.3.0 |
| Veri yolu | Makinenden doğrudan operatöre. Araya depolama girmez | Grid Status sunucusundaki arşivden |
| Erişim | Grid Status hesabı gerekmez. Anahtar operatöre göre değişir | Ücretsiz veya ücretli hesap, `x-api-key` başlığı |
| Çıktı | pandas DataFrame, saat dilimli sütunlar | REST ile JSON veya CSV. pandas, polars, düz Python. Toplu CSV, Snowflake |
| Geçmiş | Her operatörün saklama süresi | Veri kümesi başına `earliest_available_time_utc` |
| Normalizasyon | Bilerek sığ: "Minimally processed data" | Tutarlı sütun adı, zaman damgası ve DST işleme |
| Kod lisansı | BSD-3-Clause | BSD-3-Clause. Veri, kullanım şartlarına bağlıdır |

DST (daylight saving time), yaz saatidir. README, tutarlı sütun ve DST işlemeyi barındırılan ürünün avantajı olarak yazar. Şirketin sattığı katman budur.

### Her operatör ayrı bir entegrasyondur

Operatörler arasında ortak protokol yoktur. Açık JSON API'ler, abonelik anahtarlı ağ geçitleri, Azure B2C token akışı, HTTP Basic, ZIP indirme, dosya tarayıcıları, bir ArcGIS katmanı ve CSV arşivleri yan yana durur. Aşağıdaki sayılar 0.37.0 kodunun `ast` ile ayrıştırılmasından gelir. ABD tarafında 11 sınıf ve 462 `get_*` metodu vardır. Paketin toplamı 527'dir.

| Operatör | Sınıf, `get_*` | Ana host | Anahtar | `default_timezone` | Koddaki yavaşlatma |
|---|---|---|---|---|---|
| CAISO | `CAISO` 67 | `oasis.caiso.com/oasisapi` | Yok | US/Pacific | `sleep=5`, 3 deneme, pencere 1 veya 31 gün |
| ERCOT, dosya | `Ercot` 92 | `www.ercot.com/misapp`, `misdownload` | Yok | US/Central | Genel kural yok |
| ERCOT, API | `ErcotAPI` 35 | `api.ercot.com/api/public-reports` | Kullanıcı, parola, abonelik anahtarı | US/Central | `0.2` saniye. Token 3,600 saniye, sayfa 100,000 satır |
| PJM | `PJM` 66 | `api.pjm.com/api/v1` (Data Miner 2) | Var, yoksa `ValueError` | US/Eastern | 429 ve zaman aşımında üstel bekleme |
| MISO, açık | `MISO` 33 | `public-api.misoenergy.org/api` | Yok | EST, sabit | Genel kural yok |
| MISO, API | `MISOAPI` 39 | `apim.misoenergy.org/pricing/v1` | Abonelik anahtarı | EST | `1` saniye, 3 yeniden deneme |
| NYISO | `NYISO` 28 | `oasis-postings.prod.nysdi.com`, yakıt karışımı ve eski dosyalar için `mis.nyiso.com` | Yok | US/Eastern | Genel kural yok |
| ISO-NE, web | `ISONE` 15 | `www.iso-ne.com/transform/csv` | Yok, önce oturum çerezi | US/Eastern | Genel kural yok |
| ISO-NE, API | `ISONEAPI` 41 | `webservices.iso-ne.com/api/v1.1` | Kullanıcı, parola | US/Eastern | `5` saniye, 3 yeniden deneme. Ayar en çok 10 olabilir |
| SPP | `SPP` 39 | `portal.spp.org/file-browser-api`, `marketplace.spp.org` | Yok | US/Central | Genel kural yok |
| EIA | `EIA` 7 | `api.eia.gov/v2/` | Var | US/Central, Henry Hub için | `offset` ile 5,000 satırlık sayfa |

HTTP 429, "çok fazla istek" yanıtıdır. `ERCOT_API_USERNAME` gibi kimlikler ortam değişkeninden okunur.

### Normalizasyon neyi yapar, neyi yapmaz

- **Tarih.** Saatsiz bir tarih, operatörün yerel saatine çevrilir. Çıktıda genellikle `Interval Start`, `Interval End` ve varsa `Publish Time` bulunur.
- **Aralık etiketi.** NYISO için kodda açık bir harita vardır: gerçek zaman LMP `("end", 5)`, day-ahead `("start", 60)`. Hataların çoğu burada doğar. MISO'nun 5 dakikalık aralıkları, MISO aralığı bitişiyle etiketlediği için 0.37.0'a kadar 5 dakika geç görünmüştür. NYISO'nun gerçek zamanlı kısıt verisinde aynı kayma 0.37.0'da sürer. Onun düzeltmesi yalnız `main` dalındadır.
- **Tarih aralığı.** `support_date_range`, aralığı parçalara böler, her parça için metodu çağırır, sonuçları birleştirir.
- **Destek kontrolü.** `lmp_config`, her piyasa için `latest`, `today`, `historical` değerlerinden hangisinin çalıştığını bildirir. Çalışmayan için `NotSupported` yükseltir.
- **Piyasa adları.** Tek bir enum 15 değer taşır, örneğin `REAL_TIME_5_MIN_EX_POST_FINAL` ve `DAY_AHEAD_HOURLY_EX_POST`.
- **LMP sütunları.** `Location`, `Location Type`, `LMP`, `Energy`, `Congestion`, `Loss`. CAISO'da ek olarak `GHG`.

v0.37.0 (2026-10-22) birleşik `get_lmp` çağrısını altı operatörde kullanımdan kaldırma sürecine aldı. Yeni metotlar veri kümesi başınadır, yalnız `date`, `end` ve `verbose` alır ve tüm konumları döndürür. Aynı sürüm `save_to` seçeneğini ve ERCOT'taki `"latest"` desteğinin çoğunu kaldırdı. Yani "tek çağrı, her operatör" kalıbı yeni kodda geçerli değildir.

### Barındırılan çağrı

```python
client = GridStatusClient()            # GRIDSTATUS_API_KEY okur
client.list_datasets()
client.get_dataset_metadata("ercot_fuel_mix")
client.get_dataset("ercot_fuel_mix", start="2024-06-01", end="2024-06-02", limit=1000)
```

Bu çağrının REST karşılığı `GET /v1/datasets/{dataset_id}/query` isteğidir. Parametreler arasında `start_time`, `end_time`, `publish_time`, `filter_column`, `filter_value`, `columns`, `resample_frequency`, `timezone`, `limit`, `cursor`, `return_format` bulunur. Sayfalama `meta.hasNextPage` ve `meta.cursor` ile ilerler. İstemci 429, 500, 502, 503, 504, bağlantı hatası ve zaman aşımında yeniden dener, varsayılan 5 yeniden denemedir.

`gridstatusio` API'nin yalnız bir bölümünü sarar. Kısıtlar, kesintiler, shift factor (bir hattaki akışın bir düğümdeki enjeksiyona duyarlılığı) ve blok fiyatları yalnız REST ile gelir. `publish_time` parametresi bir tahminin o anda bilinen sürümünü getirir. Ayrıntısı "Run, sürüm ve saat tuzakları" dersindedir.

### Hesapta kullanacağın sınırlar

| Plan | Aylık satır | Aylık istek | Veri kümesi | Dışa aktarma başına satır |
|---|---:|---:|---|---:|
| Free | 500,000 | 250 | 50 popüler küme | 50,000 |
| Professional | 50,000,000 | Sınırsız | Sayfa sayı vermiyor | 10M |
| Enterprise | Özel | Özel | 550+ | 10M |

Plan kotaları 2026-11-01'de fiyat sayfasının kodundan okundu. 2026-12-28'de o dosya kalkmıştı ve sayfa test ağını reddetti. İki bilgi yeniden kontrol edilebildi: istemcinin değişiklik günlüğündeki 500,000 satır ve belgelerdeki dışa aktarma sınırları. Diğer kotalar Aralık için doğrulanmadı, bu yüzden çekişi planlamadan önce kendi kotana bak. Sayfada dolar fiyatı yoktu. Hız sınırları iki sınıftır: Basic saniyede 1, dakikada 30, saatte 600. Standard saniyede 6, dakikada 60, saatte 1,200. Belge hangi planın hangi sınıfa girdiğini söylemez. `/v1/api_usage` kendi limitlerini döndürür ve −1 sınırsız demektir.

### Çevredeki araçlar

- **CLI ve MCP.** İki paket de CLI kurmaz. Grid Status, `https://api.gridstatus.io/mcp` adresinde barındırılan bir MCP (Model Context Protocol, yapay zekâ ajanlarının dış araçlara bağlandığı standart) sunucusu işletir. Anahtar yerine hesabınla oturum açarsın. Veri kümesi sorgusu ve salt okunur SQL dahil 14 araç listeler ve yalnız planındaki veriye ulaşır. Yes Energy ve GridTracker da müşterilerine MCP erişimi sunar.
- **PUDL (Public Utility Data Liberation).** Catalyst Cooperative'in projesidir. EIA-860, EIA-923, EIA-930, EPA CEMS, FERC Form 1 ve 714 ile FERC EQR (Electric Quarterly Report, satıcıların sözleşme ve işlem bildirimi) verisini anahtarsız Parquet olarak verir. ISO LMP dosyası taşımaz. `gridstatus` çoğunlukla piyasa verisidir, PUDL dosyalama verisidir. EIA-930 ve EIA-923'te örtüşürler. Bu deponun `usgrid` istemcisi iki kaynağı da okur.
- **Diğerleri.** Open Grid Emissions saatlik emisyonu, 2005-2025 aralığında yayımlar. `pyiso` artık bakım görmüyor, son sürümü 2017 tarihli 0.4.0'dır. Bu dersin araştırması, birden çok ISO için bakımı süren başka açık istemci bulamadı. Bu, tek satıcı riskidir: kod BSD lisansıyla çatallanabilir, bakım emeği çatallanamaz.
- **Profesyonellerin ödediği şey.** Ücretli sağlayıcılar ücretsiz portallarda olmayanı satar: kendi sensör verisi (Yes Energy Live Power), sürümlenmiş geçmiş (Yes Energy DataSignals), tahmin (Amperon), tekliften faturaya iş akışı (Yes Energy PowerCore) ve referans fiyat (Argus, LevelTen, Modo). Ürün sayfalarında 2026-12-28'de liste fiyatı yoktu.

::: dikkat
**Hosted veri yeniden yayımlanamaz.** Grid Status [Terms of Use](https://www.gridstatus.io/legal/terms_of_use.pdf) (2026-04-02) dahili kullanım ve türetilmiş çıktı için lisans verir (§1.1.1). Rakip ürün geliştirmeyi yasaklar (§1.2), türetilmiş işin tersine çevrilemeyecek kadar farklı olmasını ister (§4.2) ve atıf ister (§4.4). Bu bir mühendislik okumasıdır, hukuki görüş değildir. Açık `gridstatus` bu şartlara girmez, ama o zaman her operatörün kendi şartı geçerlidir. PJM örneğin üye olmayanın yeniden yayımlamasını yasaklar.
:::

## Hesap

Bu ders dört hesap kullanır.

### 1. LMP bileşen kimliği

LMP (Locational Marginal Price), bir konumdaki bir sonraki megavatın fiyatıdır. Normalize tablo her piyasada aynı kimliği korumaya çalışır.

::: formul
$$LMP_{i,t} = E_{i,t} + C_{i,t} + L_{i,t} + G_{i,t}$$

$$E_{i,t} = LMP_{i,t} - L_{i,t} - C_{i,t}$$

$$C_{i,t} = -\,C^{ham}_{i,t} \quad \text{(NYISO)}$$

$$C^{vekil}_{i,t} = P_{i,t} - P_{hub,t} \quad \text{(ERCOT)}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $LMP_{i,t}$ | $i$ konumu, $t$ aralığı için fiyat | \$/MWh | Operatörün fiyat dosyası |
| $E_{i,t}$ | Enerji bileşeni, normalize `Energy` | \$/MWh | PJM, ISO-NE, SPP ve CAISO yayımlar. MISO ve NYISO'da `gridstatus` türetir |
| $C_{i,t}$ | Tıkanıklık bileşeni, normalize `Congestion` | \$/MWh | `nyiso.py`, `miso.py`, `pjm.py` |
| $L_{i,t}$ | Marjinal kayıp bileşeni, normalize `Loss` | \$/MWh | Aynı |
| $G_{i,t}$ | Sera gazı bileşeni. Yalnız CAISO'da, başka yerde 0 | \$/MWh | `caiso.py`, `MGHG` |
| $C^{ham}_{i,t}$ | NYISO dosyasındaki `Marginal Cost Congestion` | \$/MWh | NYISO MST §17.1.1, `nyiso.py` |
| $P_{i,t}$, $P_{hub,t}$ | ERCOT konum ve hub fiyatı. Farkları operatör verisi değil, Grid Status vekilidir | \$/MWh | LMP Dataset Overviews |

Piyasalar burada ayrılır:

| Piyasa | Ham alanlar | Kural |
|---|---|---|
| PJM | `total_lmp_*`, `system_energy_price_*`, `congestion_price_*`, `marginal_loss_price_*` | Bileşenler yayımlanır. `rt_unverified_fivemin_lmps` feed'inde enerji yoktur, ikinci formülle türetilir |
| MISO | `LMP`, `MLC`, `MCC` | Enerji yayımlanmaz, ikinci formülle türetilir |
| SPP | `LMP`, `MLC`, `MCC`, `MEC` | Enerji `MEC` sütunundadır |
| ISO-NE | `LMP`, `Energy Component`, `Congestion Component`, `Loss Component` | Bileşenler toplanır |
| NYISO | `LBMP`, `Marginal Cost Losses`, `Marginal Cost Congestion` | İşaret çevrilir, sonra enerji türetilir. Kod: `df["Congestion"] *= -1` |
| CAISO | `MCE`, `MCC`, `MCL`, `MGHG` | Dördüncü terim sıfır değildir |
| ERCOT | Bileşen yok | Tıkanıklık yalnız vekildir. Kılavuz "ERCOT ignores losses" yazar |

NYISO tarifesi (§17.1.1) tıkanıklık terimini toplar. Yayımlanan dosyada ise negatif değer daha yüksek LMP demektir. EIA'in NYISO 5 dakikalık bölge fiyatı kopyası bunu kanıtlar. Enerji 11 bölgenin hepsinde aynı olmalıdır, bu yüzden yalnız doğru işaret eşit değer verir. 2025-01-01 ile 2025-06-23 arasında bölgeler arası tıkanıklık farkı 37,327 aralıkta en az 5 centtir. Ters işaret bunların hepsinde 2 cent içinde aynı enerjiyi verir. Tarifenin işareti hiçbirinde vermez.

ERCOT'ta 2026-08-28'den beri (NPRR1290, NPRR1323) üç gerçek zaman raporu `Capped` fiyat sütununu sınırsız değerle yan yana taşır: system lambda, bara LMP'si ve rezerv fiyatları. Settlement point fiyatları adlarını korudu. İstemcinin değişiklik günlüğüne göre iki değer yalnız fiyat Value of Lost Load'u (karşılanmayan yükün değeri) aştığında ayrılır. Barındırılan iki alan da hesaplanmış değerdir ve operatöre ait değildir: `/block-pricing/{iso}` bloğun zaman ağırlıklı ortalamasını verir, `/constraints/.../shift-factors` ise `linear_estimated_shift_factors` tablosundan Grid Status tahminini okur.

::: dikkat
**Bileşenler operatörler arasında kıyaslanmaz.** PJM ve MISO'nun referansı yüke göre her aralıkta kayar. NYISO'nun referansı sabittir: Marcy 345 kV barası. Aynı sayı iki piyasada farklı şeydir. Temiz karşılaştırma, aynı aralıkta aynı piyasadaki iki düğümün LMP farkıdır. Ham NYISO dosyasını barındırılan veriyle birleştirirsen işaret çevrimini geri al.
:::

### 2. Satır bütçesi

::: formul
$$R = N \sum_{d=1}^{D} \frac{60\,H_d}{\Delta t}$$

$$T_Q = \frac{Q}{R_{gun}}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $R$ | Dönen satır | satır | Tanım |
| $N$ | Konum sayısı | konum | PJM: geçmiş bir day-ahead saati 13,018 düğüm, CHANGELOG |
| $D$ | Gün sayısı | gün | Sorgu |
| $H_d$ | Günün saat sayısı: 24, ilkbaharda 23, sonbaharda 25 | saat | Takvim |
| $\Delta t$ | Aralık uzunluğu | dakika | Veri kümesi: 5, 15 veya 60 |
| $Q$ | Aylık satır kotası | satır/ay | Fiyat sayfası kodu |
| $R_{gun}$ | Bir günün satırı | satır/gün | Formülden |
| $T_Q$ | Kotanın karşıladığı veri süresi | gün | Formülden |

### 3. Doğrudan çekiş süresi

::: formul
$$n = \left\lceil \frac{R}{p} \right\rceil$$

$$T_{hiz} = \frac{n}{r} \qquad T_{bekle} = n\,s$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $n$ | Çağrı sayısı | çağrı | Tavan fonksiyonu |
| $p$ | Çağrı başına satır | satır/çağrı | PJM 50,000. EIA 5,000. ERCOT API sayfası 100,000 |
| $r$ | İzinli çağrı hızı | çağrı/dakika | PJM: üye 600, üye olmayan 6 |
| $s$ | Çağrılar arası bekleme | saniye | CAISO `sleep=5` |
| $T$ | Aktarım hariç alt sınır süre | dakika veya saniye | Formülden |

PJM'de bir kural daha girer. `rt_fivemin_hrl_lmps` 186, `rt_hrl_lmps` ve `da_hrl_lmps` 731 günde arşive geçer. Arşiv sorgusu tek bir UTC takvim yılının içinde kalmalıdır, sıralanamaz ve yalnız tarih, tür, `row_is_current`, `version_nbr` ile süzülür. Sınırı aşan sorgu hata verir. Yani eski veride konum filtresi sunucuda çalışmaz, her şey önce iner.

### 4. Zaman penceresi ve eksiksizlik

::: formul
$$H_d = \frac{t^{UTC}_{d+1} - t^{UTC}_{d}}{3600}$$

$$t^{bas} = t^{etiket} - \Delta t \quad \text{(end-label)}$$

$$K = \frac{R_{gelen}}{R_{beklenen}}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $t^{UTC}_d$ | $d$ gününün yerel gece yarısının UTC karşılığı | saniye | Saat dilimi veritabanı |
| $t^{etiket}$ | Dosyadaki aralık etiketi | zaman | `nyiso.py` haritası, MISO düzeltmesi |
| $t^{bas}$ | Bitişle etiketlenen feed'de aralığın gerçek başlangıcı | zaman | Aynı |
| $R_{gelen}$, $R_{beklenen}$ | Dönen ve bölüm 2'ye göre olması gereken satır | satır | Formülden |
| $K$ | Eksiksizlik oranı, 1 olmalı | oran | Tanım |

İki farklı varsayım çakışır. `gridstatus` saatsiz tarihi operatörün yerel saati sayar. Barındırılan API saatsiz zamanı UTC sayar, çıktıyı varsayılan olarak UTC verir ve `end_time` değerini aralığa dahil etmez.

## Örnek

::: ornek
**Sayıların türü.** A bölümündeki MISO satırları 2026-12-28 07:00 EST canlı verisidir. NYISO satırları EIA dosyasından alınan gerçek fiyatlardır: 2025-01-01, Eastern 00:05 ile 00:10 arası. ERCOT satırı örnektir. B ve C, gerçek limitler ve gerçek düğüm sayılarıyla kurulmuş örneklerdir. D ve E'deki takvim gerçektir, 576 satırlık sonuç örnektir. Hesaplar Python ile çalıştırıldı.

**A. Bileşenleri yeniden kur.**

| Satır | Ham LMP | Loss | Ham Congestion | Normalize Congestion | Energy |
|---|---:|---:|---:|---:|---:|
| MISO `INDIANA.HUB` | 19.32 | 1.23 | 0.10 | 0.10 | **17.99** |
| MISO `ARKANSAS.HUB` | 17.61 | −0.44 | 0.06 | 0.06 | **17.99** |
| MISO `MINN.HUB` | 16.00 | −1.66 | −0.33 | −0.33 | **17.99** |
| NYISO West bölgesi | 36.65 | −3.10 | 0.00 | 0.00 | **39.75** |
| NYISO New York City bölgesi | 44.78 | 1.83 | −3.19 | +3.19 | **39.76** |

1. MISO'nun üç hub'ı aynı 17.99'u verir, o dosyadaki 2,660 düğümün hepsi de öyle. Tek bir sistem enerji fiyatından beklenen tam olarak budur. Hızlı bir veri sağlık testidir.
2. New York City satırında 39.76 + 3.19 + 1.83 = 44.78 eder, kimlik tutar. West bölgesiyle arasındaki bir centlik fark yuvarlamadır.
3. İşareti çevirmezsen 44.78 − 1.83 − (−3.19) = 46.14 bulursun. Enerji, LMP'den büyük ve West bölgesinden 6.39 dolar yüksek görünür.
4. ERCOT, örnek: düğüm \$35.00, hub \$30.00 ise vekil tıkanıklık +\$5.00'dır. Bu bir operatör rakamı değildir.

**B. Satır bütçesi.** PJM day-ahead için $N$ = 13,018. Düğüm sayısının 5 dakikalık veride de aynı kaldığı varsayımdır.

| Çekiş | Satır/gün | Free (500,000) yeter | Professional (50M) yeter |
|---|---:|---:|---:|
| Day-ahead, tüm düğümler: 13,018 × 24 | 312,432 | 1.6 gün | 160.0 gün |
| 5 dakikalık, tüm düğümler: 13,018 × 288 | 3,749,184 | 3.2 saat | 13.3 gün |
| Tek hub, 5 dakikalık, bir yıl: 288 × 365 = 105,120 satır/yıl | 288 | 4.8 hub-yılı | 476 hub-yılı |

1. Day-ahead tüm düğümler, 30 gün: 9,372,960 satır. Free kotanın 18.7 katı, Professional kotanın yüzde 18.7'si.
2. Day-ahead tüm düğümler, 365 gün: 114,037,680 satır. Professional kotanın 2.28 katı.
3. 5 dakikalık tüm düğümler, 365 gün: 1,368,452,160 satır. 27.4 aylık Professional kotası eder.
4. Sonuç: Free, hub çalışması içindir. Düğüm çalışması en az Professional ya da kaynağa gitmek ister.

**C. Doğrudan PJM, üye olmayan hesap.** 2026-09-16 tarihli Bus Model 14,098 bara listeler. Hız 6 × 50,000 = 300,000 satır/dakika.

1. Bir 5 dakikalık gün: 14,098 × 288 = 4,060,224 satır.
2. Çağrı: ⌈4,060,224 / 50,000⌉ = 82. Süre 82 / 6 = 13.7 dakika. Yalnız satırdan bakınca 13.5 dakika çıkar, ama çağrılar tam sayıdır. Üye hızında 0.14 dakikadır.
3. Şimdi tek bir pnode'un son 365 günü. İlk 186 gün canlıdır: 186 × 288 = 53,568 satır, 2 çağrı.
4. Kalan 179 gün arşivdedir, pnode ile süzülemez: 179 × 4,060,224 = 726,780,096 satır, 14,536 çağrı, **40.4 saat**. Bölgeler, hub'lar ve toplulaştırmalar bunun üstüne eklenir. `type` filtresi azaltır: 2,153 `GEN` barası için 6.2 saat, 11,793 `LOAD` barası için 33.8 saat.
5. O 179 günden gerçekten istediğin satır 51,552'dir. İndirdiğinin yüzde 0.007'si. Üye hızında aynı iş 0.4 saattir.
6. Aynı seri barındırılan API'de 105,120 satırdır, Free kotanın yüzde 21'i. Bu, `pjm_lmp_real_time_5_min` kümesinin planında ve geçmişinde o kadar geriye gitmesi koşuluyla geçerlidir. Bu ikisi anahtarla doğrulanmadı.

Küçük iki kontrol: CAISO'da bir yıl 31 günlük pencereyle ⌈365 / 31⌉ = 12 istektir, 5 saniye beklemeyle aktarım hariç en az 60 saniye sürer. EIA'de bir saatlik serinin yılı ⌈8,760 / 5,000⌉ = 2 sayfadır.

**D. 25 saatlik günde UTC tuzağı.** 2026-11-01'de ABD'de saat geri alındı. ERCOT günü Central saattedir.

| Adım | Başlangıç | Bitiş | Süre |
|---|---|---|---|
| İstenen piyasa günü, Central | 11-01 00:00 CDT | 11-02 00:00 CST | 25 saat |
| Aynı gün, UTC | 11-01 05:00Z | 11-02 06:00Z | 25 saat |
| `start="2026-11-01", end="2026-11-02"` yorumu | 11-01 00:00Z | 11-02 00:00Z | 24 saat |
| Bu yorumun Central karşılığı | 10-31 19:00 CDT | 11-01 18:00 CST | 24 saat |

1. Saatsiz çağrı piyasa gününün yalnız 19 saatini alır.
2. Son 6 saat eksiktir, önceki günden 5 saat gelir.
3. Doğru pencere 05:00Z ile 06:00Z arasıdır. 5 dakikalık veride 300, 15 dakikalıkta 100 aralık beklersin, 288 ve 96 değil. İlkbahar geçiş günü (2026-03-08) 5 dakikada 276 aralıktır.

MISO etiketi de ayrı bir tuzaktır. `07:00 EST` sabit dilimdir, 12:00 UTC'ye eşittir. Aralık'ta bu 06:00 Central'dır. Yazın 07:00 EST, 07:00 CDT'ye denk gelir. Etiket bitiş olduğu için aralığın başlangıcı 06:55 EST'tir.

**E. Eksiksizlik.** Tek hub, 5 dakikalık, Central. 31 Ekim, 1 Kasım, 2 Kasım 2026.

1. Beklenen: 288 + 300 + 288 = **876** satır.
2. Çağrı hata vermeden 576 satır döner. $K$ = 576 / 876 = yüzde 65.8.
3. Eksik 300 satır tam olarak 1 Kasım'a denk gelir. Varsayılan `error="ignore"` o parçanın hatasını yazıp devam etmiştir. 0.37.0'ın kendi decorator'ında o güne zorla hata verdirince aynı 576 satır çıkar.
4. Gerçek bir örnek: ISO-NE'nin 2026-10-15 tarihli ön saatlik gerçek zaman dosyası 24 saatin 23'ünü taşır, çünkü 14'te biten saat eksiktir. 0.37.0 ön dosyayı okur, bu yüzden $K$ yüzde 95.8'dir. Kesin dosya tamdır.
5. Çözüm: `error` parametresini varsayılanda bırakma ve her çekişi $R_{beklenen}$ ile karşılaştır. Hosted veride `/datasets/{id}/audit` piyasa günü başına `number_of_datapoints` verir.
:::

::: dikkat
**Kodun kendi tuzakları.** Tarih aralığında varsayılan `error="ignore"` hatayı yazıp devam eder. `.env.template` `ISONE_APIS_PASSWORD` yazar, kod `ISONE_API_PASSWORD` okur. `base.py` SPP için TLS'i tüm süreçte zayıflatır (`ALL:@SECLEVEL=1`), aynı süreçte başka hassas bağlantı açma. Kodda gömülü bir PJM anahtarı durur, onu kullanma, kendi anahtarını al. 0.37.0 sürümü MISO'nun anahtarlı ağ geçidine ulaşamaz: MISO 2026-10-22'de sertifika zincirini değiştirdi, düzeltme 2026-12-28 itibarıyla hâlâ yalnız `main` dalındadır. Yeni sürümü bekle veya `main` üzerinden kur.
:::

::: dikkat
**Emekli düğümler geçmişi siler.** `gridstatus` eskiden yalnız aktif PJM düğümleriyle birleştirme yapıyordu. Teslim tarihinden sonra emekli olan düğümün bütün geçmişi kayboluyordu. Düzeltmeden sonra bir geçmiş saat 11,681 yerine 13,018 düğüm döndürür: 1,337 düğüm, yani yüzde 10.3. Eski bir veri setin varsa bu sürümle yeniden kontrol et.
:::

## Veride nerede görürsün

::: veri
**Normalize LMP, açık istemci.** Sütunlar `Interval Start`, `Interval End`, `Location`, `Location Type`, `LMP`, `Energy`, `Congestion`, `Loss`, CAISO'da `GHG`.

**Hosted veri kümeleri.** `GET https://api.gridstatus.io/v1/datasets/{dataset_id}/query`. Örnek kimlikler: `pjm_lmp_real_time_5_min`, `nyiso_lmp_real_time_5_min`, `miso_lmp_real_time_5_min_ex_post_final`, `ercot_spp_real_time_15_min`, `caiso_lmp_real_time_5_min`, `spp_lmp_day_ahead_hourly`, `isone_lmp_real_time_5_min_final`.

**Veri kümesi üst verisi.** `get_dataset_metadata` şu alanları verir: `earliest_available_time_utc`, `latest_available_time_utc`, `publication_frequency`, `publish_time_column`, `time_index_column`, `primary_key_columns`, `number_of_rows_approximate`.

**Kota.** `/v1/api_usage`: `plan_name`, `limits.api_rows_returned_limit`, `limits.api_rows_per_response_limit`.

**Eksiksizlik.** `/datasets/{id}/audit`: `number_of_datapoints`, benzersiz zaman, alt seri ve yayım zamanı sayıları.

**Ham MISO satırı.** `https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current`: `INTERVAL`, `CPNODE`, `LMP`, `MLC`, `MCC`.

**Bu derste ne sınandı.** Metot sayıları, varsayılanlar ve tarih aralığı davranışı 0.37.0 paketinde okundu veya çalıştırıldı. Barındırılan istemci çağrıları belgelerden alındı, anahtarla çalıştırılmadı. Host'lar 2026-12-28'de anahtarsız yoklandı. Sonuçlar tek bir test ağına aittir, çıkış ülkesi doğrulanmadı:

| Hedef | Sonuç |
|---|---|
| `api.gridstatus.io/openapi.json` | 200 |
| `api.gridstatus.io/v1/datasets` ve `/mcp` | 401, ulaşılabilir, anahtar veya oturum ister |
| MISO açık API | 200, 2,660 düğüm |
| EIA API | 403 `API_KEY_MISSING`, ulaşılabilir |
| ISO-NE `/transform/csv/` | Doğrudan çağrıda 403. İstemci önce bir kamu sayfasını açıp oturum çerezi alır |
| `webservices.iso-ne.com` | 401, ulaşılabilir |
| PJM API, ERCOT web ve API | 403 |
| `oasis-postings.prod.nysdi.com` (NYISO) | 403 |
| SPP portal | Bağlantı yok |
| `oasis.caiso.com`, `mis.nyiso.com` | Yerel DNS çözmedi |

`gridstatus` `.env.template` dosyası "The ERCOT API is geo-restricted." der. Diğer retlerin coğrafi olup olmadığı bilinmiyor. ABD'deki bir ağdan sonuç farklıydı: `gridstatus` 0.37'yi çağıran `usgrid`, 2026-11-02'de ISO-NE, MISO, CAISO, NYISO, SPP ve ERCOT'tan day-ahead fiyat çekti ([test kaydı](https://github.com/Egecan33/USA_Energy_Market/blob/main/docs/usgrid.md)). Bir boru hattı tasarlamadan önce kendi çıkış noktandan aynı testi çalıştır.
:::
