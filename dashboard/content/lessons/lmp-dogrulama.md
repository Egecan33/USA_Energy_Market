---
id: lmp-dogrulama
track: veriye-dokunma
title: "Bir LMP dosyasını kendin doğrula"
minutes: 25
status: taslak
as_of: 2026-11-01
labs: []
sources:
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§4.3 (ex-post uzlaştırma); §5.1.1, denklem 5-1 ile 5-11; §9.1.5.1 (saatlik ortalama); PDF s. 25 (EPT kapılar, EST dosyalar)"
    date: "2025-09-30"
  - title: "MISO BPM-005 Market Settlements, r29 ve MS-OP-029 r59"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "§2, §2.20.5 (S7, S14, S55, S105); RT_ASSET_EN_HR ve RT_LMP_EN, PDF s. 190, 193; RES_LP_VOL, D.1, D.25; FTR, C.1"
    date: "2026-07-01"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.5(a), III.2.5(b), III.3.2.1.1"
    date: "2026-11-01"
  - title: "PJM Manual 28: Operating Agreement Accounting"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A, §1A.1, PDF s. 18 (yük, saatlik MWh); §3.9, §12.1 (sayaç düzeltmesi)"
  - title: "PJM Manual 6: Financial Transmission Rights, Rev. 35"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§6.1, §8.3"
    date: "2026-09-24"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Reference Bus), §17.1.1 (LBMP), §4.5.2-3 (RTD aralığı)"
    date: "2026-09-16"
  - title: "NYISO eğitim sunumu, LBMP (arama özeti üzerinden, ikincil kaynak)"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "LBMP = Energy + Loss - Congestion"
  - title: "SPP Integrated Marketplace Protocols 120"
    url: "https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip"
    section: "§4.5.3.1"
    date: "2026-10-16"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.1"
  - title: "FERC Order 825, 81 FR 42882"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma ve dağıtım aralığının eşlenmesi"
    date: "2016-06-30"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-788-CD, NP6-787-CD, NP6-905-CD, NP6-86-CD"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 27 (15 dakikalık uzlaştırma)"
    date: "2026-06"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "Section 11 (yük ağırlıklı referans, ikincil kaynak)"
  - title: "Grid Status, LMP Dataset Overviews"
    url: "https://docs.gridstatus.io/data-guides/lmp-dataset-overviews.md"
    section: "NYISO işareti, ERCOT tıkanıklık vekili, operatör bazında veri setleri"
  - title: "Grid Status OpenAPI"
    url: "https://api.gridstatus.io/openapi.json"
    section: "/block-pricing/{iso}, /constraints/.../shift-factors"
  - title: "gridstatus, açık kaynak istemci kodu (nyiso.py)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/nyiso.py"
    section: "Congestion işaret çevirme"
  - title: "gridstatus, açık kaynak istemci kodu (miso.py)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/miso.py"
    section: "Energy türetme, EST"
  - title: "gridstatus, açık kaynak istemci kodu (pjm.py)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/pjm.py"
    section: "row_is_current, doğrulanmamış feed, arşiv sınırı"
  - title: "gridstatus, açık kaynak istemci kodu (ercot.py)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/ercot.py"
    section: "Düzeltme raporları, tekrar eden saat"
  - title: "gridstatus CHANGELOG"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/CHANGELOG.md"
    section: "2026 saat dilimi ve CappedLMP kayıtları"
  - title: "MISO public API, GetRealTimeFiveMinExPost"
    url: "https://public-api.misoenergy.org/api/MarketPricing/GetRealTimeFiveMinExPost/Current"
    section: "2026-11-01 13:20 EST, SIGE düğümleri"
    date: "2026-11-01"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-11-02"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261102.csv"
    section: "28,968 satır, .H.INTERNAL_HUB HE18"
    date: "2026-11-01"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-11-01"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261101.csv"
    section: "30,175 satır, 25 saat, 02X"
    date: "2026-11-01"
  - title: "ISO-NE beş dakikalık LMP dosyası, 2026-10-15 HE18"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-prelim/lmp_5min_20261015_17-18.csv"
    section: "Location ID 4000, 12 aralık"
    date: "2026-11-01"
  - title: "ISO-NE real-time saatlik final LMP dosyası, 2026-10-15"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261015.csv"
    section: "HE18"
    date: "2026-11-01"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "2,628 düğüm, INDIANA.HUB HE 18"
    date: "2026-11-01"
  - title: "MISO day-ahead ex-ante LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_exante_lmp.csv"
    section: "INDIANA.HUB HE 18"
    date: "2026-11-01"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB ve EAI.WSTMMP.ARR, HE 18"
    date: "2026-11-01"
quiz:
  - q: "MISO dosyasında aynı saatten üç düğüm var. X: LMP 52.10, MCC -3.20, MLC 0.85. Y: LMP 61.40, MCC 6.00, MLC 0.95. Z: LMP 58.00, MCC 2.00, MLC 0.55. Bu satırlar için ne dersin?"
    choices: ["Üçü de tutarlı, çünkü her satırda LMP pozitif", "X ve Y aynı enerji fiyatını veriyor, Z 1.00 sapıyor, yani Z başka bir saatten ya da sürümden gelmiş olabilir", "Y sapıyor, çünkü MCC değeri en büyük olan satır odur", "Z'nin hatası yoktur, çünkü MISO dosyasında MEC satırı bulunmaz"]
    answer: 1
    why: "Enerji bileşeni LMP - MCC - MLC ile çıkar: X 54.45, Y 54.45, Z 55.45. MISO'da aynı aralıkta her düğüm aynı MEC'i vermelidir. 2,628 düğümlük gerçek dosyada HE18 için tek değer çıkar. Fark 1.00 olduğu için bu yuvarlama değildir. Yuvarlama en çok 0.02 oynatır."
  - q: "Aynı saatte iki düğüm var. Sink: LMP 78, MCC 30, MLC -2. Source: LMP 58, MCC 5, MLC 3. Source'tan sink'e 10 MW'lık bir FTR o saat ne öder?"
    choices: ["200 dolar, çünkü LMP farkı 20", "250 dolar, çünkü tıkanıklık farkı 25", "50 dolar, çünkü kayıp farkı 5", "780 dolar, çünkü sink fiyatı 78"]
    answer: 1
    why: "FTR yalnız day-ahead congestion farkını öder: 10 × (30 - 5) = 250. LMP farkı 20'dir, çünkü kayıp farkı -5 de LMP farkının içindedir: 25 - 5 = 20. PJM Manual 6, FTR'ın kayıpları hedge etmediğini açıkça söyler. Bu nedenle bir FTR hesabını LMP sütunuyla doğrulamak 50 dolar yanılır. ERCOT'ta CRR (orada FTR'ın adı) tam Settlement Point Price farkıyla öder, bu ikincil kaynaktan gelir."
  - q: "MISO'da bir saatin ilk altı aralığı 30, son beş aralığı 90 $/MWh. Yedinci aralık eksik ve ağırlığı son başarılı aralığa gidiyor. Saatlik fiyat kaç olur?"
    choices: ["55.00", "57.27", "60.00", "62.73"]
    answer: 0
    why: "BPM-002 §9.1.5.1 eksik aralığın ağırlığını son ya da sonraki başarılı aralığa verir. Son başarılı aralık 30 olduğu için (7 × 30 + 5 × 90) / 12 = 55.00 olur. Eksik aralığı atıp 11 değerin ortalamasını almak 57.27 verir ve yanlıştır. 60.00, ağırlık sonraki aralığa gitseydi çıkardı."
  - q: "PJM'de bir ünite saatin on aralığında 0 MW, son iki aralığında 120 MW üretiyor. Fiyat on aralıkta 40, iki aralıkta 400 $/MWh. Saatlik dosyadan hesap 20 MWh × 100 = 2,000 dolar veriyor. Beş dakikalık gerçek ödeme kaçtır ve aradaki fark nedir?"
    choices: ["2,000 dolar, fark yok", "8,000 dolar, fark 6,000 dolar ve MW ile fiyatın kovaryansına eşit", "24,000 dolar, fark 22,000 dolar", "4,000 dolar, fark 2,000 dolar"]
    answer: 1
    why: "Ödeme = 2 × 120 × 400 / 12 = 8,000 dolar. Fark 6,000 dolar kovaryansa eşittir: Pay5dk - Paysaatlik = cov(q, fiyat). Düz yük için kovaryans sıfırdır, bu yüzden 100 MW düz yük iki yolla da 10,000 dolar öder. Saatlik dosya yükü doğrular, üreticiyi doğrulamaz."
  - q: "2026-11-01 yaz saatinden çıkış günüdür. MISO'nun HE 2 sütunu ISO-NE'nin hangi saat etiketiyle aynı dakikaları kapsar?"
    choices: ["01", "02", "02X", "03"]
    answer: 2
    why: "MISO bütün yıl EST yazar: HE 2 = 01:00-02:00 EST = 06:00-07:00 UTC. ISO-NE yerel saati yazar. 02 etiketi 01:00-02:00 EDT'dir, yani 05:00-06:00 UTC. Tekrar eden saat 02X olur ve 01:00-02:00 EST'ye denk gelir. Sütunu int(hour) ile çevirirsen 02X satırı hata verir ya da 02 ile karışır."
---

Bir LMP (locational marginal price, düğümsel marjinal fiyat) dosyası, ABD elektrik piyasasında neredeyse her hesabın başladığı yerdir. Fatura kontrolü, FTR (financial transmission right, tıkanıklık farkına yazılan finansal hak) değerlemesi ve DART (day-ahead minus real-time) analizi bu satırlara dayanır. Ama aynı aralık için birden çok sayı vardır: ex-ante, ex-post, preliminary, final ve corrected. Her ISO (bağımsız sistem işletmecisi) saati, işareti ve sütunları kendi biçiminde yazar. ISO'nun optimizasyonunu yeniden çözemezsin, çünkü shift factor değerleri bu dosyalarda yok. Yine de dosya kendini ele verir. İçinde özdeşlikler taşır: bileşenler toplama eşit olmalı, enerji bileşeni düğümler arasında aynı çıkmalı, 12 beş dakikanın ortalaması saatlik fiyatı vermeli. Bu ders sekiz testi sırayla kurar ve 2026-11-01 tarihli gerçek dosyalarda sayıyla çalıştırır.

## Nasıl çalışır

Bir test "bu fiyat doğru mu" diye sormaz. O soruya dışarıdan cevap veremezsin. Test şunu sorar: bu dosya, kendi tanımının gerektirdiği eşitlikleri tutuyor mu? Tutmuyorsa sorun çoğunlukla ISO'da değil, senin okuma biçimindedir: yanlış sütun, yanlış sürüm, yanlış saat.

**Test 1, kapsam ve saat.** Satır sayısı lokasyon ile saat sayısının çarpımı olmalı. Saat etiketi UTC'ye çevrilmeli. Eksik gün, çift satır ve kaymış saat burada yakalanır.

**Test 2, özdeşlik.** LMP, bileşenlerinin toplamıdır. Her satırda farkı al. Sıfırdan uzak bir fark, sütunların karıştığını gösterir.

**Test 3, tek enerji.** Enerji bileşeni aynı aralıkta her düğümde aynıdır. Bileşen dosyada yoksa LMP'den türet. İkinci bir değer çıkarsa iki farklı saat ya da sürüm birbirine karışmıştır. SPP bunun istisnasıdır, çünkü orada enerji bileşeni dengeleme alanına göre ayrılır.

**Test 4, fark.** İki düğümün, yani sink (çekiş noktası) ile source (veriş noktası) düğümünün LMP farkında enerji düşer. Geriye tıkanıklık farkı ile kayıp farkı kalır. Referans değişse bile bu fark değişmez. FTR ödemesi bu farkın yalnız tıkanıklık parçasına yazılır.

**Test 5, işaret.** Tıkanıklık sütununun işaretini varsayma, sına. Test 3 bunu yapar: yanlış işaret, düğümler arasında farklı enerji değerleri üretir.

**Test 6, dual.** Modelin çözümünü biliyorsan LMP'yi dual değerlerden yeniden kurarsın. Bu testi bir oyuncak modelde tam yaparsın. Gerçek dosyada yarım yaparsın, çünkü shadow price yayımlanır ama shift factor bu derste okunan dosyalarda yoktur.

**Test 7, zaman toplamı.** Saatlik real-time fiyat, beş dakikalık fiyatların zaman ağırlıklı ortalamasıdır. Ama kimin hangi fiyatla ödediği ayrı sorudur. Saatlik dosya yükü doğrular, üreticiyi doğrulamaz.

**Test 8, sürüm.** Aynı aralığın iki dosyası farklı sayı verebilir ve ikisi de doğrudur. Hangi sayının para hareket ettirdiğini bilmeden iki kaynağı karşılaştırma. Sayaç düzeltmesi statement (uzlaştırma hesap özeti) tutarını değiştirir, fiyat dosyasında görünmez.

## Hesap

::: formul
$$N_{beklenen}=L\times H,\qquad t^{UTC}_{start}=d+(h-1)\ \text{h}+5\ \text{h}\ \ (\text{MISO})$$

$$\varepsilon_{i,t}=LMP_{i,t}-\big(E_t+MCC_{i,t}+MLC_{i,t}\big),\qquad \lvert\varepsilon_{i,t}\rvert\le 4\times 0.005=0.02$$

$$\widehat{E}_{i,t}=LMP_{i,t}-MCC_{i,t}-MLC_{i,t},\qquad \max_i\widehat{E}_{i,t}-\min_i\widehat{E}_{i,t}\approx 0$$

$$LMP_{d}-LMP_{r}=(MCC_{d}-MCC_{r})+(MLC_{d}-MLC_{r}),\qquad TA_h=q\,\big(C^{DA}_{d,h}-C^{DA}_{r,h}\big)$$

$$LMP_i=\lambda-\sum_k S_{i,k}\,\mu_k+MLC_i,\qquad \mu=\frac{MCC_i-MCC_j}{S_j-S_i}\ \ (\text{tek bağlı kısıt})$$

$$\lambda^{(w)}=\sum_j w_j\,LMP_j,\qquad CR=\sum_i LMP_i\,d_i-\sum_i LMP_i\,g_i=\sum_k\mu_k F_k$$

$$LMP^{RT}_{hour}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y}$$

$$\text{Pay}^{5\min}=\frac{1}{12}\sum_{i=1}^{12}q_i\lambda_i,\qquad \text{Pay}^{\text{hourly}}=\bar q\,\bar\lambda,\qquad \text{Pay}^{5\min}-\text{Pay}^{\text{hourly}}=\operatorname{cov}(q,\lambda)$$

$$\text{Incremental}_v=\text{Amount}_v-\text{Amount}_{v-1}$$
:::

$0.02$ sınırı kural değildir, yuvarlamanın üst sınırıdır. Dört sayının her biri iki ondalığa yuvarlanmışsa her biri en çok $0.005$ oynar. Dört ondalıklı SPP dosyasında sınır $0.0002$ olur. CR eşitliği kayıpsız durumda ve hat tam limitindeyken geçerlidir.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $L$, $H$ | Lokasyon sayısı, gündeki saat sayısı (23, 24 ya da 25) | adet | Canlı dosya sayımı |
| $d$, $h$ | Tarih ve MISO hour ending değeri | tarih, saat | MISO dosya başlığı "Eastern Standard Time (EST)", BPM-002 PDF s. 25 |
| $LMP_{i,t}$ | Düğüm $i$, aralık $t$ fiyatı | \$/MWh | BPM-002 denklem 5-1; ISO-NE III.2.5(a); NYISO MST §17.1.1 |
| $E_t$, $\lambda$ | Enerji bileşeni. MISO ve SPP'de MEC, PJM'de System Energy Price, NYISO'da $\lambda_R$ | \$/MWh | BPM-002 denklem 5-1, 5-2, 5-9 |
| $MCC_{i,t}$ | Tıkanıklık bileşeni (marginal congestion component) | \$/MWh | BPM-002 denklem 5-7; SPP Protocols §4.5.3.1 |
| $MLC_{i,t}$ | Kayıp bileşeni (marginal loss component) | \$/MWh | BPM-002 denklem 5-5, 5-6; NYISO MST §17.1.1 |
| $\varepsilon_{i,t}$ | Özdeşlik kalanı | \$/MWh | Test tanımı |
| $\widehat{E}_{i,t}$ | Satırdan türetilen enerji bileşeni | \$/MWh | gridstatus `miso.py`: `df["Energy"] = df["LMP"] - df["Loss"] - df["Congestion"]` |
| $TA_h$ | Bir saatlik FTR target allocation (hedef ödeme) | \$ | PJM M06 §8.3 |
| $q$ | FTR büyüklüğü | MW | PJM M06 §8.3 |
| $C^{DA}_{d,h}$, $C^{DA}_{r,h}$ | Sink ve source düğümünde day-ahead tıkanıklık fiyatı | \$/MWh | PJM M06 §8.3 |
| $S_{i,k}$ | Shift factor: düğüm $i$'ye verilen 1 MW'ın kısıt $k$ üzerindeki akışı | MW/MW | BPM-002 denklem 5-7 |
| $\mu_k$ | Kısıt $k$'nin shadow price değeri | \$/MWh | BPM-002 denklem 5-7 |
| $w_j$ | Referans ağırlığı, toplamı 1 | birimsiz | BPM-002 denklem 5-9 |
| $CR$ | Tıkanıklık geliri (congestion revenue), bir aralık için | \$/h | Türetme, kayıpsız durum |
| $d_i$, $g_i$, $F_k$ | Yük, üretim, bağlı kısıtın limiti | MW | Model girdisi ve çıktısı |
| $\tau_y$ | Aralık $y$'nin uzunluğu | dakika | BPM-002 §9.1.5.1 |
| $q_i$, $\lambda_i$ | Aralık $i$'deki MW ve fiyat. $\bar q$, $\bar\lambda$ bunların ortalamasıdır | MW, \$/MWh | Order 825'in uzlaştırma mantığı, türetme |
| $\text{Amount}_v$ | Statement sürümü $v$'deki tutar | \$ | MISO BPM-005 §2 |

Testler piyasaya göre değişir. PJM ve NYISO satırları canlı denenmedi, çünkü PJM API'si anahtarsız 403 döndü ve NYISO sunucusuna 2026-11-01'de erişilemedi.

| Piyasa | Test 2 ve 3 | Test 7 | Saat |
|---|---|---|---|
| ISO-NE | Dört sütun da dosyada. 1,207 lokasyonda her saat tek enerji bileşeni | "integrated", III.2.5(b). 5 dakikalık etiket aralık başıdır: 17:00 ile 17:55 | Yerel saat, tekrar eden saat `02X` |
| MISO | MEC satırı yok, $\widehat{E}$ ile türetilir | Zaman ağırlıklı. Eksik aralığın ağırlığı son ya da sonraki başarılı aralığa gider. 5 dakikalık etiket aralık sonudur: 00:05 ile 01:00 | Bütün yıl EST, kapılar ise EPT |
| PJM | `total_lmp` = system energy + congestion + marginal loss. Referans yük ağırlıklıdır, sabit bir yer değildir (ikincil kaynak) | Üretici 5 dakika. Yük saatlik MWh'i beş dakikalara düz yayar | UTC alanı `datetime_beginning_utc` |
| SPP | Dört sütun da dosyada. MEC, Balancing Authority Area (dengeleme alanı) bazındadır, test 3'ü alan içinde yap | Üretici ve yük 5 dakika | `GMTInterval` |
| NYISO | Yayımlanan congestion ters işaretlidir: LBMP = energy + loss - posted congestion | RTD (Real-Time Dispatch) aralığı. Tutar $S_i/3600$ ile saniyeye göre hesaplanır, bu yüzden 12 ile bölme varsayımı tutmayabilir | `Time Zone` sütunu |
| ERCOT | LMP raporunda bileşen alanı yok, test 2 ve 3 yapılamaz | 15 dakikalık uzlaştırma. Formül Nodal Protocols'tadır ve bu kaynak okunamadı, bu yüzden burada test yazılmadı | `DSTFlag`, 2026-09-01'den beri `RepeatedHourFlag` |
| CAISO | LMP = MCE + MCC + MCL + MGHG, yani dört parça: enerji, tıkanıklık, kayıp ve sera gazı. Canlı satırda denenmedi | Kaynaklarda doğrulanmadı | `INTERVALSTARTTIME_GMT` |

NYISO'nun ters işareti tarifede değil, yayımlanan sütundadır. Tarife $\gamma_i=\lambda_R+\gamma_{Li}+\gamma_{Ci}$ yazar. İşaret bilgisi ikincil kaynaklardan gelir: bir eğitim sunumu ve gridstatus kodu. Canlı satır denenmedi, o yüzden örnekteki testi kendi dosyanda çalıştır.

**Aggregator hesapları.** Grid Status gibi bir aggregator (veriyi toplayıp tek biçime çeviren servis) bazı sütunları kendi hesaplar. Bu sütunlar operatör sayısı değildir.

| Sütun | Hesap | Sonuç |
|---|---|---|
| NYISO `Congestion` | `df["Congestion"] *= -1`, ardından Energy = LMP - Loss - Congestion | Ham dosya ile birleştirirken bu çevirmeyi geri al |
| MISO `Energy` | LMP - Loss - Congestion | Türetilmiş, ama operatörün MEC'iyle aynı tanım |
| PJM doğrulanmamış 5 dakika `system_energy_price_rt` | `total_lmp_rt` - `congestion_price_rt` - `marginal_loss_price_rt` | Feed'de enerji sütunu yok, test 3 bu feed'de türetilmiş sayıyı sınar |
| ERCOT congestion | Lokasyon fiyatı - hub fiyatı, kayıp yok sayılır | Vekildir. Düğüm 35, hub 30 ise +5 görünür, operatör bileşeni değildir |
| ERCOT `CappedLMP` | 2026-08-27'den beri capped ve uncapped değer birlikte gelir (NPRR1290, NPRR1323) | İkisi yalnız fiyat Value of Lost Load'u aşacaksa ayrılır |
| Block pricing | Blok için zaman ağırlıklı ortalama, `MTD` ve DART veri seti kimlikleri | Test 7 mantığının gün ve ay ölçeği |
| Shift factor | `linear_estimated_shift_factors` tablosundan ortalama, en büyük, en küçük ya da medyan | Grid Status tahminidir, test 6'da operatör değeri gibi kullanma |

Veri çekmenin de sayısı vardır. CAISO'da bir yıl 31 günlük pencerelerle 12 istektir, 5 saniye beklemeyle aktarımdan önce en az 60 saniye sürer. EIA'de 8,760 satır, sayfa başına 5,000 satırla 2 sayfadır. PJM'de 5 dakikalık veride 186 günden, saatlik veride 731 günden eski tarihlerde lokasyon filtresi sunucuda çalışmaz, önce bütün veri iner.

## Örnek

::: ornek
**Fiyat satırları gerçektir ve 2026-11-01'de indirilen dosyalardan gelir. ISO-NE ve MISO CSV dosyaları 2026-11-02'de yeniden indirildi ve aynı sayıları verdi. SIGE satırları canlı bir aralıktır, SPP sayıları test ortamındandır, ikisi yeniden sınanmadı. "Temsilî" ya da "varsayımsal" yazan miktarlar ve satırlar örnektir.**

**Adım 1, kapsam (test 1).** ISO-NE day-ahead dosyasında 1,207 lokasyon var:

| Dosya | Saat | Beklenen | Dosyadaki |
|---|---:|---:|---:|
| `WW_DALMP_ISO_20261102.csv` | 24 | $1{,}207\times 24=28{,}968$ | 28,968 |
| `WW_DALMP_ISO_20261101.csv` | 25 | $1{,}207\times 25=30{,}175$ | 30,175 |

İkinci dosyadaki 1,207 fazla satır çift kayıt değildir. O gün saatler geri alındı ve dosyada `01, 02, 02X, 03` etiketleri var. Hub fiyatları 40.33, 37.10, 39.49 ve 39.33'tür. MISO'da iki dosya da 24 sütundur, çünkü MISO EST yazar. MISO'nun 2,628 düğümü, düğüm başına `LMP`, `MCC`, `MLC` satırıyla $2{,}628\times 3=7{,}884$ satır eder. Saatlerin geri alındığı günde (fall-back) 5 dakikalık aralık sayısı 288 yerine 300, 15 dakikalık aralık sayısı 96 yerine 100 olur.

**Adım 2, saati çevir (test 1).** MISO HE 18, 2026-07-15: başlangıç $17+5=22{:}00$ UTC, bitiş 23:00 UTC. Bu 18:00-19:00 EDT'dir, yani yazın MISO HE 18 ile ISO-NE HE 19 aynı saattir. MISO HE 2, 2026-11-01: 06:00-07:00 UTC, yani 01:00-02:00 EST. ISO-NE'de bu saatin etiketi `02X`'tir.

**Adım 3, özdeşlik (test 2).** ISO-NE, `.H.INTERNAL_HUB`, HE18:

| Dosya | Enerji | Tıkanıklık | Kayıp | Toplam | LMP | $\varepsilon$ |
|---|---:|---:|---:|---:|---:|---:|
| DA 2026-11-02 | 67.85 | 0.01 | 0.62 | 68.48 | 68.48 | 0.00 |
| DA 2026-10-30 | 39.97 | 0.01 | 0.37 | 40.35 | 40.35 | 0.00 |

28,968 satırın tamamında en büyük kalan $1.3\times10^{-14}$ çıktı. Bu kayan nokta gürültüsüdür, bu yüzden `==` kullanma, eşikle karşılaştır. SPP'nin yayımladığı örnek dosya da aynı testi geçer, ama 2026-01-30 tarihli bu dosya test ortamından gelir: $26.9317+0.2877+22.5090=49.7284$. 215,928 bara satırında kalan hiçbir yerde 0.0001'e ulaşmaz.

**Adım 4, tek enerji (test 3).** MISO dosyasında MEC satırı yok, türetiyoruz:

| Dosya, aralık | Düğüm | LMP | MCC | MLC | $\widehat{E}$ |
|---|---|---:|---:|---:|---:|
| DA ex-post 10-30, HE18 | `INDIANA.HUB` | 77.34 | 6.47 | 1.14 | 69.73 |
| DA ex-post 10-30, HE18 | `EAI.WSTMMP.ARR` | 109.48 | 42.40 | -2.65 | 69.73 |
| DA ex-post 11-01, HE18 | `INDIANA.HUB` | 68.36 | 5.72 | 1.90 | 60.74 |
| RT 11-01, 13:20 EST | `SIGE.CIN` | 27.50 | 0.00 | 0.61 | 26.89 |
| RT 11-01, 13:20 EST | `SIGE.DUFF` | 27.37 | 0.00 | 0.48 | 26.89 |
| RT 11-01, 13:20 EST | `SIGE.FOWLR` | 26.89 | 0.00 | 0.00 | 26.89 |

İki düğüm \$32.14 ayrı olsa da enerji bileşeni aynıdır. 11-01 dosyasının 2,628 düğümü HE18 için tek değer verir: 60.74. 10-30 dosyası da tek değer verir: 69.73. SPP'de aynı test iki küme verir. Örnek dosyada doğu 26.9317 ya da 26.9318, batı 23.4504 ya da 23.4505'tir, aradaki fark yaklaşık 3.48 \$/MWh'dir. Dördüncü ondalıktaki oynama yuvarlamadır.

**Adım 5, fark ve FTR (test 4).** 10-30 HE18, source `INDIANA.HUB`, sink `EAI.WSTMMP.ARR`:

- LMP farkı: $109.48-77.34=32.14$.
- Tıkanıklık farkı: $42.40-6.47=35.93$.
- Kayıp farkı: $-2.65-1.14=-3.79$.
- Toplam: $35.93-3.79=32.14$. Enerji farkı 0.00. Test geçti.

Temsilî 100 MW'lık bir FTR o saat $100\times35.93=$ \$3,593 öder. Aynı pozisyonu LMP sütunuyla hesaplarsan \$3,214 bulursun. Aradaki \$379 kayıp parçasıdır ve FTR kaybı hedge etmez. Bu kural PJM M06 §6.1'de yazılıdır. MISO da DA MCC farkıyla öder.

**Adım 6, işaret (test 5, temsilî satırlar).** NYISO biçiminde iki bölge:

| Bölge | LBMP | Losses | Posted congestion | Doğru: LBMP - loss + posted | Yanlış: LBMP - loss - posted |
|---|---:|---:|---:|---:|---:|
| A | 48.80 | -1.20 | -10.00 | 40.00 | 60.00 |
| B | 33.50 | 0.50 | 7.00 | 40.00 | 26.00 |

Doğru işaret iki bölgede 40.00 verir. Yanlış işaret 60.00 ve 26.00 verir. Tek satır işareti kanıtlamaz, iki satır kanıtlar. Ham satır LBMP 40.00, Loss 1.00, Congestion -5.00 ise Grid Status bunu Congestion +5.00, Energy 34.00 olarak gösterir.

**Adım 7, dual (test 6, temsilî model).** Eşit reaktanslı üçgen. A ünitesi bara 1'de \$20, 500 MW. B ünitesi bara 2'de \$40, 300 MW. Yük bara 2'de 100 MW, bara 3'te 300 MW. 1-3 hattının limiti 200 MW. Referans bara 3 iken shift factor değerleri 2/3, 1/3, 0'dır. Kod iki ayrı problem çözer, bara dengesi dualleri ile ISO biçimi, ve aynı sonucu verir: $g=(300,100)$, $\mu=60$, $\lambda=60$.

$$LMP_1=60-\tfrac23(60)=20,\qquad LMP_2=60-\tfrac13(60)=40,\qquad LMP_3=60-0=60$$

| Referans | Enerji | MCC 1 | MCC 2 | MCC 3 | LMP | MCC 3 - MCC 1 |
|---|---:|---:|---:|---:|---|---:|
| Bara 3 | 60 | -40 | -20 | 0 | 20, 40, 60 | 40 |
| Bara 1 | 20 | 0 | 20 | 40 | 20, 40, 60 | 40 |
| Yük ağırlıklı (0, 0.25, 0.75) | 55 | -35 | -15 | 5 | 20, 40, 60 | 40 |

Üç kontrol uygula:

- Fark referanstan bağımsız mı? Son sütun üç satırda da 40.
- $\mu$ geri çıkıyor mu? $\mu=(MCC_2-MCC_1)/(S_1-S_2)=20/(1/3)=60$.
- Para tutuyor mu? Yük \$22,000 öder, üreticiler \$10,000 alır. Fark \$12,000, yani $\mu F=60\times200$.

Son kontrolün FTR yüzü şudur. 900 MW yüklü bir üçgende (bara 1 \$20, bara 2 \$40, yük bara 3'te, 1-3 limiti 500 MW) FTR seti 600 MW 1→3 ve 300 MW 2→3'tür. Hedef ödeme \$30,000'dir, rant da \$30,000'dir. Limit 400 MW'a inerse LMP'ler yine 20, 40, 60 kalır, ama rant $60\times400=$ \$24,000 olur. Fonlama oranı $24{,}000/30{,}000=0.8$'dir. Fiyat dosyası doğru olabilir, FTR yine de eksik ödenebilir.

**Adım 8, saatlik fiyat (test 7).** ISO-NE hub, 2026-10-15, HE18. Dosya `lmp_5min_20261015_17-18.csv`, etiketler 17:00 ile 17:55:

74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78

Toplam 1,034.03. Her aralık 5 dakika olduğu için zaman ağırlıklı ortalama basit ortalamaya iner: $1{,}034.03/12=86.1692$. Yayımlanan saatlik final 86.17. Fark 0.0008, yani yuvarlama. 1,207 lokasyonun ortalama farkı 0.004'tür ve %99.9'u bir cent içindedir. En büyük fark 0.74'tür. Beş dakikalık dosya prelim, saatlik dosya final olduğu için bu birkaç fark düzeltme olabilir. Tek tek izlenmedi.

**Adım 9, eksik aralık (test 7, varsayımsal).** Aynı saatte dokuzuncu aralık (101.92) eksik olsaydı:

| Yöntem | Hesap | Sonuç | Tam saate göre fark |
|---|---|---:|---:|
| MISO, ağırlık son başarılı aralığa (95.40) | Dokuzuncu yerine 95.40 yaz, 12'ye böl | 85.6258 | -0.5433 |
| MISO, ağırlık sonraki aralığa (104.73) | Dokuzuncu yerine 104.73 yaz, 12'ye böl | 86.4033 | +0.2342 |
| Yanlış: kalan 11 değerin ortalaması | Eksik satırı at | 84.7373 | -1.4319 |

BPM-002 §9.1.5.1 iki seçeneği de yazar. Hangisinin seçileceğini bu metinden çıkaramazsın. Pandas'ın `mean()` çağrısı üçüncü satırı sessizce üretir.

**Adım 10, kim hangi fiyatı öder (test 7).** Aynı 12 fiyat. Temsilî üretici ilk altı aralıkta 0 MW, son altı aralıkta 100 MW verir, toplam 50 MWh.

- Beş dakikalık ödeme: $\tfrac{1}{12}\sum q_i\lambda_i=$ \$4,847.00. Bu 96.94 \$/MWh demektir.
- Saatlik dosyadan hesap: $50\times86.1692=$ \$4,308.46.
- Fark \$538.54 ve $\operatorname{cov}(q,\lambda)=538.54$ ile aynıdır.

100 MW düz yük için iki yol da \$8,616.92 verir, çünkü MW sabitken kovaryans sıfırdır. Saatlik fiyat PJM ve MISO'da yükün ödediği fiyattır. Üretici için yalnız referanstır.

**Adım 11, sürüm (test 8).** MISO day-ahead `INDIANA.HUB`, 2026-11-01 HE18: ex-ante 68.27, ex-post 68.36, fark 0.09. Bütün düğüm-saatlerde ortalama mutlak fark 0.045, en büyüğü 2.53 ve değerlerin %63.4'ü farklıdır. İki dosya iki ayrı fiyatlama yöntemidir, hata değildir. Para ex-post ile hareket eder: "Cleared Day-Ahead Demand Bids are settled using the Day Ahead Ex Post LMPs" (MISO). Adım 4 ve 5 bu yüzden ex-post dosyasını kullanır.

Tutar da değişir. Fiyat \$40.00 sabitken temsilî bir MISO üreticisi:

| Statement | Sayaç MWh | Tutar | Artış |
|---|---:|---:|---:|
| S7 | 96.0 | \$3,840.00 | \$3,840.00 |
| S14 | 96.0 | \$3,840.00 | \$0.00 |
| S55 | 99.0 | \$3,960.00 | \$120.00 |
| S105 | 98.5 | \$3,940.00 | -\$20.00 |

Artışların toplamı son tutara eşit olmalı: $3{,}840+0+120-20=3{,}940$. Fiyat dosyası bu tabloyu göstermez. PJM sayaç düzeltmesi saatin LMP'sini de kullanmaz, aylık ağırlıklı ortalamayı kullanır: temsilî olarak tie +12 MWh × \$41.20, üretim -4 MWh × \$38.75, toplam \$339.40.

**Adım 12, kod.** Bu betik gerçekten çalıştırıldı:

```python
import csv, io, statistics as st, urllib.request

def rows(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    text = urllib.request.urlopen(req, timeout=90).read().decode(errors="ignore")
    return [r for r in csv.reader(io.StringIO(text)) if r and r[0] == "D"]

B = "https://www.iso-ne.com/static-transform/csv/histRpts/"
# Test 2 ve 3: özdeşlik ve tek enerji bileşeni
da = rows(B + "da-lmp/WW_DALMP_ISO_20261102.csv")
resid = max(abs(float(r[6]) - float(r[7]) - float(r[8]) - float(r[9])) for r in da)
energy = {}
for r in da:
    energy.setdefault(r[2], set()).add(r[7])
print(len(da), "satir", round(resid, 4), "kalan", {len(v) for v in energy.values()}, "enerji/saat")

# Test 7: 12 beş dakikanın ortalaması saatlik fiyatı veriyor mu
hourly = {r[3]: float(r[6]) for r in rows(B + "rt-lmp/lmp_rt_final_20261015.csv") if r[2] == "18"}
five = {}
for r in rows(B + "5min-rt-prelim/lmp_5min_20261015_17-18.csv"):
    five.setdefault(r[1], []).append(float(r[6]))
gaps = [abs(st.mean(v) - hourly[k]) for k, v in five.items() if k in hourly and len(v) == 12]
print(len(gaps), "lokasyon, ortalama fark", round(st.mean(gaps), 4), "1 cent icinde", round(sum(g <= 0.0101 for g in gaps) / len(gaps), 3))
print("hub", round(st.mean(five["4000"]), 4), hourly["4000"], len(five["4000"]))
```

```text
28968 satir 0.0 kalan {1} enerji/saat
1207 lokasyon, ortalama fark 0.004 1 cent icinde 0.999
hub 86.1692 86.17 12
```
:::

::: dikkat
**HTTP 200 veri demek değildir.** ISO-NE `lmp_rt_final_20261030.csv` için 200 döndü, gövdesi "No data exists for this period." idi. CAISO OASIS veri yoksa CSV yerine XML ZIP döndürür. MISO'da henüz yayımlanmamış final dosyası 404 `BlobNotFound` verir. 2026-11-01'de 10-30 final dosyası yoktu, prelim vardı. MISO'nun prelim dosyası final gelince kaybolabilir, 10-27 prelim dosyası böyle gitti.

**Şema dosyaya göre değişir.** ISO-NE `lmp_5min` dosyasında sütunlar `Location ID, Local Time, Energy Component, Congestion Component, Loss Component, LMP` sırasındadır. `lmp_rt_final` dosyası day-ahead sırasını izler, `lmp_rt_prelim` ise `Date, Hour Ending, Location, LMP, Energy, Congestion, Loss` yazar. `r[6]` her dosyada aynı alan değildir. Her dosyanın ilk `H` satırını oku.

**5 dakikalık etiket yönü piyasaya bağlıdır.** MISO'da etiket aralık sonudur. 00:05 ile 01:00 etiketlerinin ortalaması 2,628 düğümde HE1'i 0.005 içinde verdi. 00:00 ile 00:55 etiketleri \$17.58'e kadar kaçırdı. ISO-NE'de 17:00 ile 17:55 etiketleri HE18'dir. Test 7 kayık saati tek başına yakalar.

**Negatif fiyat hata değildir.** MISO 2026-11-01 ex-post dosyasında 193 negatif düğüm-saat var, en düşüğü -22.09. Filtreleme.

**Saatlik fiyatı kimin ödediği piyasaya bağlıdır.** PJM yükü "Revenue Data ... equal to the hourly submitted MWh value" kuralıyla düz yayılır, MISO yükü `RT_LMP_EN` ile saatlik öder. SPP ve NYISO yükü aralık bazında uzlaştırır. ISO-NE'de 5 dakikalık sayaç veren Load Asset aralık bazındadır, saatlik sayaçlı olan düz yayılır. "Hourly price sadece referans" cümlesi üretici için doğrudur, yük için yanlıştır.

**ERCOT'ta LMP, settlement price değildir.** `NP6-788-CD` her SCED (security-constrained economic dispatch, ISO'nun beş dakikalık dağıtım çözümü) çalışmasının LMP'sidir. Uzlaştırma sayısı `NP6-905-CD` Settlement Point Price'tır. 2025-12-05'te RTC+B canlıya geçti: enerji ve rezerv birlikte optimize edilir, kıtlık fiyatı ekleyen ORDC adder da kalktı. Bu yüzden tarihin iki yanındaki seriler aynı yapıda değildir.
:::

## Veride nerede görürsün

::: veri
Hangi test hangi dosyada çalışır:

| Sistem | Rapor veya feed | Alan | Testler |
|---|---|---|---|
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_rt_prelim_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_HH-HH.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component`, `Hour Ending`, `Location ID`. `Report generated` satırı üretim zamanını verir | 1, 2, 3, 4, 7 |
| MISO Market Reports | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_da_exante_lmp.csv`, `YYYYMMDD_rt_lmp_prelim.csv`, `YYYYMMDD_rt_lmp_final.csv` | `Node`, `Type`, `Value` (`LMP`, `MCC`, `MLC`), `HE 1` ile `HE 24` | 1, 3, 4, 8 |
| MISO public API | `GetRealTimeFiveMinExPost` | `CPNODE`, LMP, `MLC`, `MCC`, aralık etiketi EST | 3, 7 |
| MISO, kısıtlar | `YYYYMMDD_da_bc.xls` | Bağlı kısıtlar | 6 |
| PJM Data Miner 2 (API anahtarı gerekir) | `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps`, `rt_unverified_fivemin_lmps` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da`, `row_is_current`, `datetime_beginning_utc`; real-time için `_rt` | 2, 3, 4, 7, 8 |
| SPP portalı | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv`, bara bazında `RTBM-LMP-B-*` | `LMP`, `MLC`, `MCC`, `MEC`, `GMTInterval` | 2, 3 (alan içinde), 4 |
| NYISO MIS | `damlbmp`, `realtime` CSV | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)`, `Time Zone`. Fiyat yalnız referans, bölge, dış arayüz ve üretici noktalarında | 2, 3, 5 |
| ERCOT Public API (anahtar gerekir) | `NP6-788-CD`, `NP6-787-CD`, `NP6-905-CD`, kısıtlar `NP6-86-CD`, düzeltmeler NP4-197-M | `SCEDTimestamp`, `LMP`, `settlementPoint`, `settlementPointPrice`, `shadowPrice`, `SPP Original`, `SPP Corrected` | 1, 6 (yarım), 8 |
| CAISO OASIS | `PRC_LMP`, `PRC_RTPD_LMP`, `PRC_INTVL_LMP`, düzeltmeler `PRC_CORR_GRP` | `LMP_TYPE`: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG`; `INTERVALSTARTTIME_GMT` | 1, 8 |
| Grid Status | `/datasets/{id}/audit`, `isone_lmp_real_time_5_min_prelim`, `_final`, `miso_lmp_real_time_5_min_ex_ante`, `_ex_post_prelim`, `_ex_post_final` | `number_of_datapoints`, benzersiz zaman, alt seri ve yayım sayıları | 1, 8 |

PJM, NYISO ve CAISO alan adları gridstatus kodundan gelir. Bu üç sistemin canlı satırı açılmadı. PJM satırları yerinde sürümlenir, `row_is_current=true` kullanmazsan çift sayarsın. Doğrulanmamış feed bu filtreyi desteklemez.

Bir tek sayı istiyorsan önce `.H.INTERNAL_HUB` ya da `INDIANA.HUB` satırını elle bul ve bu dersteki satırlarla karşılaştır. Elindeki kod bu satırları üretemiyorsa geri kalan çıktıya güvenme.
:::
