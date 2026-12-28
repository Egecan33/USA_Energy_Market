---
id: hub-bolge-fiyati
track: fiyat
title: "Hub, bölge ve saatlik fiyat"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.2 denklem 5-12 (hub), §5.1.3 denklem 5-13 (load zone), §9.1.5.1 (saatlik ortalama, PDF s. 321); zip içinde ana metin redline olarak var"
  - title: "MISO MS-OP-029 Market Settlements 5 Minute Calculation Guide, r61, yürürlük 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "RT_ASSET_EN_HR ve RT_LMP_EN, PDF s. 190, 193; RES_LP_VOL ve RT_LMP_EN_INT, PDF s. 350-351"
  - title: "ISO-NE Market Rule 1, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.5(b), III.2.7(a) ve (j), III.2.8, III.3.2.1.1"
  - title: "PJM Manual 28 Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1, PDF s. 15-18 (yük saatlik MWh ile uzlaşır), §3.7 (Residual Metered Load ağırlıkları), §3.8"
  - title: "PJM LMP Hub Definitions, güncelleme 2026-12-16"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx"
    section: "12 hub, bara faktörleri"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "agg_definitions, bus_pnode_factor"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "4.1.2.1.6 (yük dağılımı), 4.5.3.1 (LMP ve BAA başına MEC), 4.5.4.1 (hub), 4.5.4.2 (load APNode)"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-17"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.1"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§17.1.5 (11 zone ve LBMP), §4.5.2 ve §4.5.3 (RTD aralığı)"
  - title: "SPP Markets+ Protocols, MPEC onayı 2025-01-31"
    url: "https://www.spp.org/Documents/73199/MarketsPlus%20Protocols%20-%20Combined%20-%20MPEC%20Approved%20as%20of%2020250131.pdf"
    section: "4.5.5.1"
  - title: "SPP Markets+ sayfası"
    url: "https://www.spp.org/western-services/marketsplus/"
    section: "Ekim 2027 başlangıç hedefi"
  - title: "BPA EIM 101 Workshop, 2018-09-13"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 95-96, FMM ve RTD uzlaştırması, ikincil kaynak"
  - title: "FERC Order 825, 81 FR 42882, 2016-06-30"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma ve dispatch aralığının hizalanması"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT, 2026-06"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 27, 29, 30, 143, 165, 168"
  - title: "16 TAC §25.501, Wholesale Market Design for ERCOT"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-501"
    section: "(e) kaynak ve yük dengesizliğinin uzlaştırılması, (f) düğüm fiyatı, (g) hub, (h) load zone"
  - title: "ERCOT Nodal Protocols, Section 6: Adjustment Period and Real-Time Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "§6.6.1.1, s. 6-139 (15 dakikalık fiyat); §6.6.3.1(4), bölüm s. 6-167'den başlar (üretici sayaç fiyatı); §6.6.3.2, s. 6-182 (yük, RTSPPEW). Sayfalar dosyanın içindekiler listesindendir; 2026-12-28'de okundu"
    date: "2026-12-01"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-905-CD, NP6-788-CD, NP4-190-CD"
  - title: "ERCOT API release notes"
    url: "https://developer.ercot.com/applications/pubapi/relnotes/"
    section: "2025-R11, 2025-12-05, RTC+B üretime geçişi"
  - title: "ERCOT EWS, RT 15-Minute Price Adders"
    url: "https://developer.ercot.com/applications/ews/Market%20Information%20Messages/RT%2015-Minute%20Price%20Adders/"
    section: "RT15MinPriceAdders alanları"
  - title: "ERCOT API Known Limitations"
    url: "https://developer.ercot.com/applications/pubapi/known-limits/"
    section: "ABD dışından erişim kısıtı"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-11-02"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261102.csv"
    section: "2026-12-28'de okundu, .H.INTERNAL_HUB HE18"
  - title: "ISO-NE 5 dakikalık LMP dosyası, 2026-10-15 HE18"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-prelim/lmp_5min_20261015_17-18.csv"
    section: "2026-12-28'de okundu, prelim seri"
  - title: "ISO-NE saatlik gerçek zaman LMP dosyası, 2026-10-15"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/rt-lmp/lmp_rt_final_20261015.csv"
    section: "2026-12-28'de okundu, final seri"
  - title: "ISO-NE 5 dakikalık LMP dosyası, 2026-10-29 HE17-HE20"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/5min-rt-final/lmp_5min_20261029_16-20.csv"
    section: "2026-12-28'de okundu, final seri; saatlik karşılığı rt-lmp/lmp_rt_final_20261029.csv"
  - title: "SPP Markets Public Data Guide and Samples v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Hub_Definitions.csv, DA-LMP-B ve DA-LMP-SL 2026-01-30 örnek dosyaları"
  - title: "ISO-NE Vermont nodal yük ağırlıkları, 2026-09"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/nodalload/nodalloadweights_4003_202609.csv"
    section: "2026-12-28'de okundu, saatlik ve tam MW"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "2026-12-28'de okundu, başlık saatleri EST verir"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
  - title: "gridstatus istemci kodu"
    url: "https://github.com/gridstatus/gridstatus"
    section: "pjm.py, nyiso.py, spp.py, caiso/caiso.py alan adları, ikincil kaynak"
quiz:
  - q: "Bir SPP hub'ında üç düğümün LMP'si 40, 38 ve 25 $/MWh. Tanım dosyasındaki ham ağırlıklar 5, 3 ve 2. Hub fiyatı kaç $/MWh olur?"
    choices: ["34.33", "36.40", "364.00"]
    answer: 1
    why: "Ham ağırlıkların toplamı 1 değil, 10. Önce çarpımları topla: 200 + 114 + 50 = 364. Sonra ağırlık toplamına böl: 364 / 10 = 36.40. 364.00 normalizasyonu atlar. 34.33 basit ortalamadır ve yalnız eşit ağırlıklı bir hub'da doğrudur, ISO-NE gibi. Ağırlık dosyası olmadan hub fiyatı yeniden kurulamaz."
  - q: "Bir yük saatin ilk 4 aralığında 80 MW, sonraki 8 aralığında 130 MW çekiyor. Pahalı aralıklar son 8 aralık. Saatin basit ortalama fiyatı 86.1692 $/MWh. Day-ahead pozisyonu yok. Yük PJM'de mi, NYISO'da mı daha çok öder?"
    choices: ["İkisi aynı öder, çünkü saatlik ortalama aynıdır", "PJM'de daha çok öder, çünkü PJM 5 dakikalık fiyat kullanır", "PJM'de 9,765.84 dolar, NYISO'da 10,093.62 dolar öder"]
    answer: 2
    why: "PJM yükü saatlik MWh ile uzlaştırır ve bu MWh 12 aralığa düz dağılır. Sonuç, saatlik MWh çarpı basit ortalamadır. NYISO yükü RTD aralığında uzlaştırır, yani her aralığın MW'ı kendi fiyatıyla çarpılır. Aradaki 327.78 dolar, tüketim ile fiyatın kovaryansıdır."
  - q: "MISO load zone'unda iki bara var, LMP'leri 40 ve 20 $/MWh. Yedi gün önceki yükten gelen ağırlıklar 0.5 ve 0.5. Bugün yük 0.8 ve 0.2 dağılıyor. Zone'dan 100 MWh alan tedarikçi için hangisi doğru?"
    choices: ["3,600 dolar öder, çünkü zone fiyatı bugünün yüküyle hesaplanır", "Zone'da ağırlık olmadığı için 100 MWh çarpı 40 dolar öder", "3,000 dolar öder, oysa bugünün dağılımıyla bara bazında maliyet 3,600 dolar olurdu"]
    answer: 2
    why: "MISO'da ağırlık seti gün boyu sabittir ve yedi gün önceki 24 saatlik State Estimator ortalamasından gelir. Yayımlanan fiyat 0.5 × 40 + 0.5 × 20 = 30 dolardır. Bugünkü yük ağırlığı 36 dolar verirdi, ama zone fiyatı bunu görmez."
  - q: "MISO'da bir saatin 12 aralıklık ortalaması 80 $/MWh olacak. Saatin ortasında fiyatı 90 olan bir aralık eksik kalıyor. Önceki aralığın fiyatı 60, sonrakinin 84. Saatlik fiyat kaç olur?"
    choices: ["78.50", "77.50", "79.09"]
    answer: 0
    why: "Eksik 5 dakikayı iki komşu paylaşır, her biri 7.5 dakika sayılır. 90 yerine (60 + 84) / 2 = 72 geçer, değişim (72 - 90) / 12 = -1.50 olur. Saatlik fiyat 78.50'dir. 77.50, 5 dakikanın tamamını önceki aralığa verir, bu yalnız saatin son aralığı eksikse olur. 79.09 kalan 11 aralığın ortalamasıdır ve saatten 5 dakika düşürür."
  - q: "ERCOT'un RTC+B sonrası 15 dakikalık gerçek zaman fiyatı için hangi cümleyi kaynaklar destekliyor?"
    choices: ["ORDC adder 2025-12-05'te bitti, ASDC'ler onun yerini aldı, RDPA ise SCED fiyatlarının süre ağırlıklı ortalaması içinde kaldı", "ORDC adder aynen sürüyor, 15 dakikalık denklem değişmedi", "Her aralık için 5 dakikalık LMP ödenir, Order 825 ERCOT'u da bağlar"]
    answer: 0
    why: "Nodal Protocols §6.6.1.1, LMP ile enerji RDPA'sının toplamını 15 dakika boyunca saniyeyle ortalar. Taban -$251'dir, ORDC terimi yoktur. IMM raporu ve ERCOT'un adder mesajı aynı yapıyı gösterir. Order 825'in Federal Register metninde ERCOT adı geçmez, IMM de uzlaştırma aralığını 15 dakika verir."
---

Hub, load zone ve saatlik gerçek zaman fiyatı, düğüm fiyatlarından türeyen üç ortalamadır. Temel fiyat LMP'dir (locational marginal price): şebekedeki bir noktaya bir sonraki megavatı ulaştırmanın maliyeti. ISO-NE'nin 2026-11-02 day-ahead dosyasında 1,207 lokasyon, MISO'nun 2026-11-01 dosyasında 2,628 düğüm var. Bu kadar fiyata kontrat yazılmaz, her fatura ayrı düğümden kesilmez. Bu yüzden ABD'nin organize piyasaları fiyatları mekânda ve zamanda ortalar. Ortalamalar raporlama ayrıntısı değildir. Üretici kendi düğümünün LMP'sini alır, ikili kontrat hub'da yazılır, perakende tedarikçi zone fiyatı öder. Bu fiyatlar arasındaki her fark doğrudan dolardır. Ders üç hesabı formülüyle kurar ve iki soruyu ISO ISO yanıtlar: ağırlık nereden gelir, kim hangi fiyatla uzlaşır. ISO ve RTO, bölgesel piyasayı ve şebekeyi işleten bağımsız kurumlardır.

## Nasıl çalışır

Üç hesabın da özü ağırlıklı ortalamadır. Fark, ağırlığın nereden geldiğindedir.

### Hub: mekânda sabit ağırlık

Hub, seçilmiş düğümlerin ağırlıklı ortalamasıdır. Hub için ayrı bir piyasa takası yoktur. Fiyat, düğüm LMP'lerinden hesaplanır. İkili kontratlar, vadeli işlemler ve virtual teklifler (fiziksel varlık olmadan verilen finansal day-ahead teklifleri) hub'ı referans alır. Üretici hub'da değil, kendi düğümünde uzlaşır. Bu yüzden hub'dan satış yapan üretici iki fiyat arasında kalır. Geliri düğümden gelir, kontratı hub'a bağlıdır. Aradaki farka basis (baz) denir. Ayrıntısı "Hub'dan düğüme baz riski" dersindedir.

Ağırlık hesabın girdisidir. MISO çoğu hub'da ağırlığı önceden belirler ve sabit tutar. ISO-NE hub'ı düğümlerin aritmetik ortalamasını alır. Hub fiyatını ağırlık dosyası olmadan yeniden kuramazsın. Ağırlıklar zamanla değişir, bu yüzden veri deposunda sürümlü saklanmalıdır.

### Load zone: mekânda yük ağırlığı

Load zone, perakende tedarikçilerin ve düğüm bazında uzlaşmayan yüklerin fiyatıdır. Tedarikçi, genel adıyla LSE (load-serving entity), yükünü bir aggregate üzerinde taşır. PJM'de uzlaştırma bu yükü aggregate tanımına göre tek tek baralara dağıtır. Düğüm yükü ne kadar büyükse fiyattaki payı o kadar büyüktür.

Load zone ayrı takas edilen bir fiyat bölgesi değildir. Zone fiyatı da düğüm fiyatlarından hesaplanır. Ağırlığın tarihi önemlidir. MISO'nun ağırlığı gün boyunca sabittir ve yedi gün önceki yükten gelir. PJM'inki her saat değişir. ISO-NE gerçek zamanda State Estimator'ın (ölçümlerden şebeke durumunu kestiren sistem) yük dağılımını kullanır.

### Saatlik fiyat: zamanda süre ağırlığı

Gerçek zaman (real-time) fiyatı 5 dakikada bir çıkar. Saatlik fiyat bu 12 değerin süreyle ağırlıklı ortalamasıdır. Day-ahead fiyatı ise PJM, MISO, SPP, NYISO ve ISO-NE'de zaten saatliktir.

FERC'in Order 825'i (2016) RTO ve ISO'lara gerçek zaman enerjisini dispatch ettikleri aralıkta uzlaştırma zorunluluğu getirdi. Gerekçesi şuydu: saatlik ortalama, pahalı dakikada tepki veren üreticinin değerini gizliyordu. Bu yüzden üretici bugün aralık bazında uzlaşır. Yük tarafı ise piyasaya göre değişir. PJM ve MISO'da yük fiilen saatlik ortalamayı öder, SPP ve NYISO'da aralık aralık uzlaşır. Yani saatlik fiyat PJM ve MISO'da yükün gerçek fiyatıdır, üreticinin geliri değildir. Hesap bölümündeki tablo bunu ISO ISO gösterir.

### ERCOT: doğrulanan yapı

ERCOT'ta üç kat var. SCED (security-constrained economic dispatch, güvenlik kısıtlı ekonomik dispatch) normalde 5 dakikada bir çalışır ve LMP üretir. Settlement Point Price ise 15 dakikalık uzlaştırma aralığında çıkar. Rapor açıklaması "produced from SCED LMPs every 15 minutes" der. Fiyat Resource Node, Load Zone ve Trading Hub için yayımlanır. İncelenen ISO'lar arasında uzlaştırma aralığı dispatch aralığından uzun olan tek piyasa ERCOT'tur. Yine de o 15 dakikada trade ile sayaçtaki üretim farklı fiyat alır, aşağıda gösteriliyor.

Gerçek zaman co-optimization (RTC+B) 2025-12-05'te devreye girdi. Bu tarihten önce rezerv azalınca enerji ve rezerv fiyatına ORDC (operating reserve demand curve) adder ekleniyordu. Şimdi rezerv talep eğrileri (ASDC, ancillary service demand curve) bu adder'ın yerini alıyor. ORDC son yılında küçüktü: IMM'e (Independent Market Monitor) göre 2025'te 57 saat aktifti ve ortalama enerji fiyatına etkisi \$0.02/MWh'ın altında kaldı.

Reliability Deployment Price Adder (RDPA) kaldı. Operatörün piyasa dışı işlemlerinin fiyatı bastırma etkisini düzeltir. Artık enerji ve her yan hizmet ürünü için ayrı üretilir. Yan hizmet RDPA'sı iki koşu arasındaki MCPC (market clearing price for capacity) farkıdır: biri gerçek koşullarla, biri güvenilirlik işlemleri hiç yokmuş gibi çalışır. ERCOT'un 15 dakikalık adder mesajında ORDC alanı yok.

Ana çizgiyi Teksas kuralı koyar. 16 TAC §25.501'e göre ERCOT kaynağın dengesizliğini kendi düğüm LMP'siyle, yükün dengesizliğini zone fiyatıyla uzlaştırır. Zone fiyatı, zone içindeki düğüm fiyatlarını toplulaştırır. Hub fiyatı, hub düğümlerinin her uzlaştırma aralığı için hesaplanan ortalamasıdır. Kural ağırlık vermez.

Denklem Nodal Protocols'ün 6.6 bölümündedir (2026-12-01 metni). Bir Resource Node'da 15 dakikalık fiyat, LMP artı enerji RDPA'sının SCED aralıkları üzerinde saniyeyle alınan ortalamasıdır ve -\$251/MWh'in altına inmez (§6.6.1.1). Program ve trade'ler bu fiyatla uzlaşır. Sayaçtaki üretim ise aynı aralıkları base point × saniye ile ağırlıklandıran bir sayaç fiyatı alır; base point (SCED'in istediği MW) en az 0.001 MW sayılır (§6.6.3.1(4)). Fiyatları \$25, \$40 ve \$310 olan üç eşit aralık, sıfır adder ve 0, 36, 84 MW'lık base point'ler al. 10 MWh'lik trade 10 × \$125.00 = \$1,250.00 eder. Sayaçtaki aynı 10 MWh 10 × \$228.9983 = \$2,289.98 alır. Sayaçtaki yük enerji ağırlıklı bir Load Zone fiyatı öder, `RTSPPEW` (§6.6.3.2). Formüller ve örneğin tamamı [Beş dakika, on beş dakika ve WEIM katmanları](#ders-uzlasma-araligi) dersindedir. ERCOT'un hub ve Load Zone içindeki baraları nasıl ağırlıklandırdığı bu ders için okunmadı.

## Hesap

### Hub fiyatı

::: formul
$$LMP_{Hub}=\sum_{i=1}^{I}W_i\,LMP_i,\qquad \sum_{i=1}^{I}W_i=1$$

Bileşenler aynı ağırlıkla geçer:

$$MCC_{Hub}=\sum_{i=1}^{I}W_i\,MCC_i,\qquad MLC_{Hub}=\sum_{i=1}^{I}W_i\,MLC_i$$

Ağırlık toplamı 1 ise tek MEC hub'da aynen kalır:

$$LMP_{Hub}=\sum_{i}W_i\,(MEC+MLC_i+MCC_i)=MEC+MLC_{Hub}+MCC_{Hub}$$

Ham ağırlık yayımlanıyorsa, SPP'nin tanım dosyasındaki gibi, önce normalize et:

$$P_{Hub}=\frac{\sum_{i}w_i\,LMP_i}{\sum_{i}w_i}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $LMP_{Hub}$ | Hub fiyatı | \$/MWh | MISO BPM-002 r27 §5.1.2, denklem 5-12 |
| $LMP_i$ | $i$ düğümünün LMP'si | \$/MWh | Aynı |
| $W_i$ | $i$ düğümünün ağırlığı | Boyutsuz | MISO'da önceden belirli ve sabit. SPP Protocols 121 §4.5.4.1: toplam 1.0 olmalı |
| $w_i$ | Dosyadaki ham ağırlık | Boyutsuz | SPP `Hub_Definitions.csv` |
| $MCC_i$ | Tıkanıklık bileşeni (marginal congestion component) | \$/MWh | Hub'a aynı ağırlıkla geçer |
| $MLC_i$ | Kayıp bileşeni (marginal loss component) | \$/MWh | Hub'a aynı ağırlıkla geçer |
| $MEC$ | Enerji bileşeni (marginal energy component) | \$/MWh | Ağırlık toplamı 1 olduğu için hub'da değişmez |

| Piyasa | Ağırlık | Kanıt |
|---|---|---|
| MISO | Çoğu hub'da sabit. ARR (auction revenue right) hub'ları load zone tarzı ağırlık kullanır | BPM-002 r27 §5.1.2 |
| ISO-NE | Eşit ağırlık. Düğüm seçme ölçütleri III.2.8(a)'dadır | MR1 III.2.8(b) |
| SPP | Sabit. Yayımlanan dosyada ham ağırlıkların toplamı 1 etmez | Protocols 121 §4.5.4.1, `Hub_Definitions.csv` |
| PJM | PJM'in yenileyerek yayımladığı dosyadaki bara faktörleri. 2026-12-16 dosyasında 12 hub var, `AEP GEN HUB` 25 bara içerir. Büyük hub'larda yuvarlanmış faktörlerin toplamı 0.9997 ile 1.0002 arasındadır, bu yüzden normalize et | LMP Hub Definitions |
| NYISO | Tarife metninde hub yok. Uzlaştırma 11 iç zone üzerindendir | MST §17.1.5 |
| ERCOT | Hub düğümlerinin her uzlaştırma aralığındaki ortalaması, bara ağırlıkları okunmadı | 16 TAC §25.501(g) |
| CAISO | `TH_SP15_GEN-APND` gibi trading hub'lar var, kural okunmadı | gridstatus kodu, ikincil kaynak |

İki Batı ayrıntısı var. CAISO'nun OASIS verisinde dördüncü bir bileşen bulunur, `MGHG` (seragazı). Beklenen toplam LMP = MCE + MCC + MCL + MGHG, ama veride test edilemedi. SPP'nin Batı için kurduğu Markets+ ise aynı hub formülünü sabit ağırlıkla yazar (Protocols 4.5.5.1). Markets+ henüz çalışmıyor: 2026-12-28 itibarıyla başlangıç hedefi Ekim 2027'dir, bu yüzden formül yürürlükteki bir piyasanın verisiyle sınanamaz.

SPP'de MEC tek değildir, BAA (balancing authority area) başına ayrı çıkar. SPP'nin 2026-01-30 tarihli örnek day-ahead dosyasında Doğu 26.93, Batı 23.45 \$/MWh idi. Bu yüzden "MEC hub'da değişmez" cümlesi aynı BAA içindeki düğümler için geçerlidir.

### Load zone fiyatı

::: formul
$$LMP_{Zone,j}=\sum_{i=1}^{I}W_i\,LMP_i,\qquad W_i=\frac{D_i}{\sum_{i}D_i}$$

NYISO aynı hesabı bileşen bileşen yazar:

$$\gamma_{Z_j}=\lambda_R+\gamma_{L,Z_j}+\gamma_{C,Z_j},\qquad \gamma_{L,Z_j}=\sum_i W_i\,\gamma_{Li},\qquad \gamma_{C,Z_j}=\sum_i W_i\,\gamma_{Ci}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $LMP_{Zone,j}$ | $j$ zone'unun fiyatı | \$/MWh | MISO BPM-002 r27 §5.1.3, denklem 5-13 |
| $D_i$ | $i$ barasındaki yük | MW | Aynı |
| $W_i$ | Barayı zone toplamına oranlayan ağırlık | Boyutsuz | Aynı |
| $\gamma_{Z_j}$ | NYISO zone LBMP'si (location-based marginal price) | \$/MWh | NYISO MST §17.1.5 |
| $\lambda_R$ | Referans baradaki sistem marjinal fiyatı | \$/MWh | Aynı |
| $\gamma_{L,Z_j}$, $\gamma_{C,Z_j}$ | Zone kayıp ve tıkanıklık bileşenleri | \$/MWh | Aynı. Tarife tıkanıklık toplamını $\gamma_{Li}$ ile basmış. Kendi metni her bileşenin yük baraları üzerinde ortalandığını söyler, yani bu bir dizgi hatasıdır |

| Piyasa | Ağırlık nereden gelir | Kanıt |
|---|---|---|
| MISO | 24 saate tek ağırlık seti. Yedi gün önceki 24 saatlik State Estimator ortalaması. Model güncellemesinden sonraki ilk yedi günde ağırlık ayrıca türetilebilir | BPM-002 r27 §5.1.3 |
| ISO-NE | Day-ahead: geçmiş yük örüntüleri. Gerçek zaman: State Estimator yük dağılımı. Ağırlıklar sonraki ayın 20'si civarında yayımlanır | MR1 III.2.7(a), (j) |
| NYISO | Zone içinde yük ağırlıklı, 11 zone | MST §17.1.5 |
| PJM | Gerçek zamanlı yükün varsayılanı olan Residual Metered Load: her baranın, bölgenin kalan yükündeki saatlik payı. Day-ahead varsayılan olarak bir hafta önceki aynı saatin nihai real-time faktörlerini kullanır | M28 §3.7 |
| SPP | Load APNode, ağırlıkla ortalanan düğüm grubudur. Day-ahead: bir referans günün State Estimator yükü, varsayılan bir hafta önceki aynı gün. Gerçek zaman: en son State Estimator çözümü | Protocols 121 §4.1.2.1.6, §4.5.4.2 |
| ERCOT | Zone içindeki düğüm fiyatlarının toplulaştırılması, bara ağırlıkları okunmadı. Sayaçtaki yük enerji ağırlıklı `RTSPPEW`'yi öder | 16 TAC §25.501(h); Protocols §6.6.3.2 |

### Saatlik gerçek zaman fiyatı

::: formul
$$LMP^{RT}_{hour}=\frac{\sum_{y}\tau_y\,LMP_y}{\sum_{y}\tau_y}$$

12 temiz aralıkta bu formül basit ortalamadır. Yükün ödediği tutar ise uzlaştırma kuralına bağlıdır. Tek saat için, $1/12$ saat aralık süresidir:

$$Pay^{hour}=\Bigl(\frac{1}{12}\sum_{y=1}^{12}q_y\Bigr)\Bigl(\frac{1}{12}\sum_{y=1}^{12}LMP_y\Bigr),\qquad Pay^{5min}=\frac{1}{12}\sum_{y=1}^{12}q_y\,LMP_y$$

İki tutarın farkı tam olarak miktar ile fiyatın kitle kovaryansıdır:

$$Pay^{5min}-Pay^{hour}=\frac{1}{12}\sum_{y=1}^{12}(q_y-\bar q)(LMP_y-\overline{LMP})=\operatorname{cov}(q,LMP)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $LMP_y$ | $y$ aralığının 5 dakikalık ex-post LMP'si | \$/MWh | MISO BPM-002 r27 §9.1.5.1 |
| $\tau_y$ | Aralığın ağırlığı olan süre | Dakika | Aynı. Eksik aralığın 5 dakikasını iki komşu paylaşır, her biri 7.5 dakika sayılır. Saatin kenarında 5 dakikanın tamamını saat içindeki tek komşu alır |
| $q_y$ | Aralıktaki güç | MW | FERC Order 825 |
| $\bar q$, $\overline{LMP}$ | 12 aralığın basit ortalamaları | MW, \$/MWh | Tanım |
| $Pay$ | Saatin gerçek zaman tutarı. Day-ahead pozisyonu yok sayılmıştır | \$ | Aynı |
| $\operatorname{cov}$ | 12 aralık üzerinde kitle kovaryansı | \$ | Cebirsel özdeşlik |

Düz yükte $q_y=\bar q$ olur ve kovaryans sıfırdır. Bu yüzden düz yük için iki yöntem aynı tutarı verir. Şekilli yükte ve fiyat sıçramasına tepki veren üreticide fark büyür.

| Piyasa | Üretici | Gerçek zamanda yük | Kaynak |
|---|---|---|---|
| PJM | 5 dakika. Saatlik sayaç telemetri ya da state estimator ile şekillenir. İkisi %20'den ve 10 MWh'ten fazla ayrışırsa saat düz dağılır | Saatlik MWh, 5 dakikalık fiyatlara düz dağılır. Sonuç saatlik basit ortalamadır | M28 §1A.1. 5 dakikalık kurallar Rev. 79 (2018-04-01) ile girdi |
| MISO | 5 dakika, `RT_LMP_EN_INT`, hacim `RES_LP_VOL` | Saatlik hacim çarpı saatlik `RT_LMP_EN` | MS-OP-029 r61, PDF s. 190, 193 |
| SPP | 5 dakika. Sıra: 5 dakikalık sayaç, profillenmiş saatlik sayaç, state estimator | Aynı 5 dakikalık miktar | Settlements Guide 3.1 §2.7.1 |
| NYISO | RTD aralığı. Süre $S_i/3600$ ile saniyeden girer, standart dışı aralık da böyle çözülür | Load Zone bazında RTD aralığı | MST §4.5.2-3 |
| ISO-NE | 5 dakika. Saatlik sayaç telemetri ile şekillenir. İkisi %20'den ve 10 MW'tan fazla ayrışırsa saat düz dağılır | 5 dakikalık sayacı olan Load Asset'te 5 dakika. Saatlik sayaçlıda düz dağılım | MR1 III.3.2.1.1 |
| ERCOT | 15 dakika. Sayaç fiyatı base point × saniye ile ağırlıklı | 15 dakika, sayaçtaki MWh enerji ağırlıklı Load Zone fiyatı `RTSPPEW` ile | Protocols §6.6.3.1(4), §6.6.3.2; IMM 2025, PDF s. 27 |
| CAISO | BPA'nın 2018 EIM anlatımına göre FMM (15 dakika) ve RTD (5 dakika). Tarife okunmadı | Doğrulanmadı | BPA 2018, ikincil kaynak |

Order 825, FERC'e bağlı RTO ve ISO'lara uzlaştırma ile dispatch aralığını hizalatır. Federal Register metninde ERCOT adı geçmez. ERCOT'u Teksas regülatörü PUCT denetler.

::: dikkat
**Saatlik fiyatı "sadece raporlama" sayma, üreticinin geliri de sayma.** PJM ve MISO'da yük bu ortalamayla öder. Üretici ise 5 dakikalık fiyatla kazanır. MISO'nun `rt_lmp_final` dosyası HE1-HE24 sütunlarıdır (HE, hour ending, saat bitişi), üretici gelirini bu dosyadan kuramazsın.

**Zone fiyatını portföy ortalaması sanma.** Zone fiyatı mekânda ağırlıklıdır. Faturadaki yük ağırlıklı ortalama ayrıca zaman boyunca her aralığın MW'ıyla ağırlıklanır. Örnekte bu iki hesabın dolar farkı var.
:::

::: dikkat
**Yukarıdaki saatlik formülü ERCOT için kullanma.** O formül MISO'nundur. ERCOT 15 dakika üzerinden ortalar, her SCED aralığını saniyesiyle ağırlıklandırır, enerji RDPA'sını ortalamanın içine ekler ve -\$251'de durur. Üreticinin sayaçtaki enerjisi base point ağırlığı kullanır. Hub ve Load Zone fiyatı ayrıca bara ağırlığı ister, ders onu vermez.

**ERCOT fiyat serisinde 2025-12-05'e dikkat et.** Bu tarihten önce kıtlık değerinin bir kısmı ORDC adder'ındaydı. O günden beri ASDC'lerle co-optimize dispatch'in içinden gelir. Bu tarihi aşan bir LMP serisi iki tarafta aynı şeyi ölçmez.
:::

## Örnek

::: ornek
**Sayıların türü.** A ve B bölümleri örnektir. C bölümünde fiyatlar gerçek, miktarlar örnektir. Gerçek satırlar 2026-12-28'de yeniden okundu. Hesaplar Python ile çalıştırıldı.

**A. Dört düğüm, bir hub, bir zone (örnek).** Tek saat. MEC \$30.00.

| Düğüm | MEC | MLC | MCC | LMP |
|---|---:|---:|---:|---:|
| N1 | 30.00 | 0.40 | 5.00 | 35.40 |
| N2 | 30.00 | -0.25 | 2.00 | 31.75 |
| N3 | 30.00 | 0.10 | -1.50 | 28.60 |
| N4 | 30.00 | -0.60 | -3.00 | 26.40 |

1. MISO tipi sabit ağırlıklar 0.40, 0.30, 0.20, 0.10 olsun. Terimler 14.16 + 9.525 + 5.72 + 2.64 eder. Hub fiyatı **\$32.045**.
2. Bileşen sağlaması: hub MCC 2.000, hub MLC 0.045. Toplam 30.00 + 0.045 + 2.000 = 32.045. Tutuyor.
3. ISO-NE tipi aritmetik ortalama: **\$30.5375**. Aynı düğümler, ağırlık farkı yüzünden \$1.5075 fark.
4. Baralardaki yük 120, 300, 60, 20 MW olsun, toplam 500 MW. Ağırlıklar 0.24, 0.60, 0.12, 0.04. Terimler 8.496 + 19.05 + 3.432 + 1.056 eder. Zone fiyatı **\$32.034**.
5. Bileşen sağlaması: zone MLC -0.066, zone MCC 2.100. Toplam 30.00 - 0.066 + 2.100 = 32.034. Tutuyor.
6. N4'teki üretici hub'a göre 26.40 - 32.045 = **-\$5.645/MWh** basis taşır. Düğümde 100 MWh \$2,640.00 kazanır, hub fiyatı \$3,204.50 eder. Fark -\$564.50.
7. NYISO tipi işaret: tarifede $\gamma_C$ = +2.100 iken yayımlanan sütun -2.100 görünür. LBMP = enerji + kayıp - yayımlanan = 30.00 - 0.066 + 2.100 = 32.034.

**B. Yedi gün önceki ağırlık (örnek).** A4'teki yük, bir hafta önceki 24 saatlik ortalama olsun. Bugün yük 200, 220, 60, 20 MW, toplam yine 500 MW.

1. MISO kuralı eski ağırlığı kullanır. Yayımlanan zone fiyatı **\$32.034** kalır, 500 MWh için \$16,017.00 eder.
2. Bugünün ağırlıkları 0.40, 0.44, 0.12, 0.04 olurdu. Bu ağırlıkla fiyat \$32.618, bara bazında maliyet \$16,309.00 çıkar.
3. Fark \$0.584/MWh, saatte \$292.00. Yük pahalı N1 barasına kaydı, zone fiyatı bunu görmedi.

**C. On iki gerçek fiyat, ISO-NE hub, HE18, 2026-10-15.** 74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78.

1. Toplam 1,034.03, bölü 12 eşittir **\$86.1692**. Yayımlanan nihai saatlik değer \$86.17. Fark \$0.0008. Aralıklar \$62.56 ile \$104.73 arasında gidiyor. Saatlik değer bu aralığı gizliyor.
2. Eksik aralık, MISO kuralıyla (aynı fiyatlara uygulandı, ISO-NE kuralı değildir). 5. aralık (\$90.14) gelmesin. 4. ve 6. aralıklar (\$64.44 ve \$96.24) 7.5'er dakika sayılır, saatlik fiyat **\$85.3525** olur, yani -\$0.8167. Onun yerine 1. aralık (\$74.84) eksikse 2. aralık (\$64.17) 10 dakika sayılır ve fiyat **\$85.2800** olur, yani -\$0.8892. Toplam süre iki durumda da 60 dakikadır.
3. Düz yük (örnek miktar). 100 MW iki yöntemde de \$8,616.92 öder.
4. Şekilli yük (örnek miktar). İlk 4 aralıkta 80 MW, sonraki 8 aralıkta 130 MW, toplam 113.3333 MWh. Day-ahead pozisyonu yok. PJM ve MISO tipi: 113.3333 × 86.1692 = **\$9,765.84**. SPP ve NYISO tipi, aralık aralık: **\$10,093.62**. Fark \$327.78, kovaryansa eşit. Yükün etkin fiyatı \$86.1692 yerine \$89.0613 olur.
5. Üretici (örnek miktar). 5-11. aralıklarda 60 MW, toplam 35 MWh. 5 dakikalık ödeme **\$3,421.20**, yani \$97.7486/MWh. Saatlik fiyatla ödense \$3,015.92 olurdu. Fark \$405.28, yine kovaryansa eşit.
:::

Yayımlanmış sayılar hesabı doğruluyor:

| Veri | Hesap | Yayımlanan |
|---|---:|---:|
| ISO-NE `.H.INTERNAL_HUB`, day-ahead HE18, 2026-11-02, bileşen toplamı | 67.85 + 0.01 + 0.62 = 68.48 | 68.48 |
| ISO-NE hub, 32 düğümün ortalaması, day-ahead HE08, 2026-10-01 | 45.5562 | 45.56 |
| Aynısı, day-ahead HE18 | 56.5681 | 56.57 |
| Aynısı, real-time HE08 | 39.2175 | 39.22 |
| Aynısı, real-time HE18 | 32.6222 | 32.62 |
| SPP örnek dosyası, `SPPSOUTH_HUB`, day-ahead, 2026-01-30 saat bitişi 01:00 | 15,191.1545 / 460.000 = 33.0242 | 33.0242 |
| SPP `SPPNORTH_HUB`, aynı saat | 10,935.7691 / 449.000 = 24.3558 | 24.3558 |
| SPP `WRHUB24`, aynı saat | 2,261.8192 / 100.000 = 22.6182 | 22.6182 |
| SPP `WAUW.NTWK`, aynı saat | 3,372.4136 / 142.773 = 23.6208 | 23.6208 |
| SPP `KCPL_GMOC_HUB`, aynı saat | 169,782.5140 / 6,979.686 = 24.3252 | 24.3261 |
| SPP `WAUE.NTWK`, aynı saat | 20,396.3324 / 805.565 = 25.3193 | 25.3317 |

Son iki SPP satırı tutmuyor. Fark -0.0009 ve -0.0124. Sebep saatlik değişen ağırlık ya da fiyatlamada kullanılandan farklı bir tanım dosyası olabilir. Bu çözülmedi. SPP satırları üretim verisi değil, örnek dosyadır.

MISO'da MEC satır olarak yayımlanmaz, `LMP - MCC - MLC` ile bulunur. Bu yüzden `INDIANA.HUB`'ın HE18 satırındaki 68.36 - 5.72 - 1.90 = 60.74 tek başına sağlama değildir. Asıl sınama şudur: 2026-11-01 day-ahead HE18'de 2,628 düğümün hepsi aynı MEC'i, \$60.74'ü verdi. MISO verisini okuyan kod aynı saatte birden fazla MEC buluyorsa birleştirme adımı yanlıştır.

Saatlik ortalama ISO-NE'de yayımlanan değere bir sent yakınında oturur. 2026-10-15 HE18 için 1,207 lokasyonda ortalama fark \$0.004, lokasyonların %99.9'u bir sent içinde kaldı. Bu testte 5 dakikalık dosya prelim, saatlik dosya final seridir. Bir lokasyon bir sentten fazla, \$0.74 saptı, sebebi izlenmedi. ISO-NE metni "integrated" der ve adımı tek tek yazmaz. Hub için 2026-10-29, iki dosya da final seriden:

| Saat | 12 aralığın ortalaması | Yayımlanan | Fark | 5 dakikalık aralık |
|---|---:|---:|---:|---|
| HE17 | 36.5483 | 36.54 | +0.0083 | 28.66 - 55.74 |
| HE18 | 57.4042 | 57.41 | -0.0058 | 50.84 - 74.19 |
| HE19 | 60.5567 | 60.56 | -0.0033 | 40.29 - 74.19 |
| HE20 | 43.7208 | 43.72 | +0.0008 | 38.16 - 54.20 |

HE17 ilk bakışta yanlış görünür: 36.5483 yuvarlanınca 36.55 olur. Sebebi veride görülüyor. ISO-NE her bileşeni ayrı ortalayıp yuvarlar, sonra toplar: 36.37 + 0.00 + 0.17 = 36.54. HE17'de bu sıra 1,207 lokasyonun 1,157'sinde yayımlanan fiyatı verir, ortalanmış LMP'yi yuvarlamak ise yalnız 210'unda. Bu, dosyalardan çıkan bir bulgudur, tarifede yazan bir kural değildir.

ISO-NE zone fiyatı dışarıdan tam kurulamıyor. Ağırlık dosyası saatlik ve tam MW'dır, gerçek hesap 5 dakikalıktır. Vermont, real-time, 2026-09-01:

| Saat | Düğüm | Yük, MW | Yeniden hesap | Yayımlanan | Basit ortalama |
|---|---:|---:|---:|---:|---:|
| HE01 | 40 | 485 | 58.702 | 58.75 | 58.734 |
| HE13 | 34 | 361 | 84.105 | 84.21 | 83.863 |
| HE18 | 38 | 554 | 38.767 | 38.81 | 38.724 |

Zone farkı küçük değildir. ISO-NE'nin sekiz zone'u 2026-11-02 HE18 day-ahead saatinde Maine'de \$65.62 ile NEMA-Boston'da \$69.09 arasında değişti. Fark \$3.47/MWh.

## Veride nerede görürsün

::: veri
| Sistem | Hub ve zone | 5 dakika ve saat | Alan |
|---|---|---|---|
| ISO-NE | `.H.INTERNAL_HUB`, `.Z.MAINE`, `.Z.NEMASSBOST`, `Location Type` | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_HH-HH.csv` | Saatlik: `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component`. 5 dakikalık: `Energy Component`, `Congestion Component`, `Loss Component`, `LMP`. `lmp_rt_prelim` şeması farklıdır |
| ISO-NE ağırlık | Zone yük ağırlıkları | `nodalloadweights_4003_202609.csv` (4003 Vermont) | Saatlik, tam MW |
| MISO | `Type = Hub` (`INDIANA.HUB`, `MINN.HUB`, `TEXAS.HUB`), `Type = Loadzone` | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_rt_lmp_final.csv` | `Node`, `Type`, `Value` (`LMP`, `MCC`, `MLC`), `HE 1` - `HE 24` |
| PJM | `lmp-hub-definitions.xlsx`, Data Miner 2 `agg_definitions` | `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps` | `bus_pnode_factor`, `total_lmp_da`, `congestion_price_da`, `marginal_loss_price_da` |
| SPP | `Hub_Definitions.csv` | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv` | `LMP`, `MEC`, `MCC`, `MLC` |
| NYISO | Zone dosyası `damlbmp` | `realtime` | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)` |
| ERCOT | `NP6-905-CD`, `/np6-905-cd/spp_node_zone_hub` | `NP6-788-CD`, her SCED. `NP4-190-CD`, day-ahead saatlik | `settlementPoint`, `settlementPointType`, `deliveryInterval`, `settlementPointPrice`, `DSTFlag` |
| ERCOT adder | EWS `RT15MinPriceAdders` | 15 dakika | `RTRDPA`, `RTRDPRU`, `RTRDPRD`, `RTRDPRRS`, `RTRDPECRS`, `RTRDPNS` |
| CAISO | `TH_SP15_GEN-APND` | OASIS `PRC_LMP`, `PRC_INTVL_LMP` | `MCE`, `MCC`, `MCL`, `MGHG` |

**Erişim, 2026-12-28.** ISO-NE CSV'leri, MISO açık dosyaları, PJM ve SPP belgeleri açıldı. PJM API 403 döndü, buradan `ercot.com`, `caiso.com` ve `nyiso.com`'a ulaşılamadı; ERCOT'un protokolleri aynı gün, sitenin kabul ettiği bir bağlantıdan okundu. ERCOT, ABD dışından erişimi kısıtladığını kendi belgesinde yazar. API'si abonelik anahtarı da ister. PJM, NYISO, CAISO ve ERCOT sütun adları API belgesinden ya da gridstatus kodundan gelir, canlı satırla test edilmedi. SPP'de yalnız örnek dosya okundu.
:::

::: dikkat
**NYISO işareti.** Tarife tıkanıklığı ekler, yayımlanan sütun ters işaretlidir: NYISO'nun LBMP eğitim sunumu LBMP = Energy + Loss - Congestion yazar (s. 8, 32). EIA'in bölge fiyatı kopyası bunu doğrular. Day-ahead'de congestion, Ocak 2024 ile Haziran 2025 arasında 9,312 saatte bölgeler arasında en az 5 cent ayrıldı ve hepsinde yalnız ters işaret her bölgeye aynı enerji fiyatını verdi. 2025'in 37,327 beş dakikalık gerçek zaman aralığında da sonuç aynıdır.

**Saat etiketi.** ISO-NE etiketi yerel Doğu saatidir. 2026-11-01'de dosya 25 saattir ve `02X` satırı içerir. Hub o gün `02` için \$37.10, `02X` için \$39.49 aldı. MISO dosyaları yıl boyu EST'dir: MISO HE18, 2026-07-15'te 22:00 UTC'de başlar, yani 18:00-19:00 EDT'dir. Yazın MISO HE18, PJM ve ISO-NE'nin HE19'una denk gelir. Saat sütununu tam sayıya çevirip birleştirme. PJM `datetime_beginning_utc`, SPP `GMTIntervalEnd`, CAISO `INTERVALSTARTTIME_GMT`, NYISO `Time Zone`, ERCOT `DSTFlag` taşır. SPP'nin sütunu aralığın sonunu, PJM ile CAISO'nunkiler başını gösterir.

**Kısa isim çakışması.** ERCOT verisinde SPP "Settlement Point Price" demektir, Southwest Power Pool ile karıştırma.
:::
