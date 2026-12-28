---
id: uzlasma-araligi
track: uzlasma
title: "Beş dakika, on beş dakika ve WEIM katmanları"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "FERC Order 825, 81 FR 42882"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "PDF s. 1-2 (gerekçe), s. 5 dipnot 33 ve s. 11 (CAISO), s. 26, 28 (kural metni)"
    date: "2016-06-30"
  - title: "18 CFR 35.28"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(vi) uzlaştırma aralıkları, (g)(1)(iv)(A) kıtlık fiyatı"
  - title: "PJM Manual 28 Rev. 105: Operating Agreement Accounting"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1, PDF s. 15-18 (5 dakikalık uzlaştırma, sayaç şekillendirme, yük); §3.8; revizyon geçmişi, PDF s. 180"
    date: "2026-12-01"
  - title: "MISO MS-OP-029 Market Settlements, r61"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.1, PDF s. 189-193 (RT_ASSET_EN_HR, RT_LMP_EN); D.25, PDF s. 350-352 (RES_LP_VOL, RT_ASM_NXE_CPN)"
    date: "2026-11-11"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§9.1.5.1, PDF s. 321 (saatlik fiyat, 5 dakikalık ex-post LMP'lerin süre ağırlıklı ortalaması)"
    date: "2026-09-30"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.1, PDF s. 295-297 (#RtEnergy5minAmt, sayaç sırası)"
    date: "2026-09-17"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.5.2.1.1-2, PDF s. 154-155 (arz); §4.5.3.1, PDF s. 159 (yük); S_i/3600"
    date: "2025-10-31"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.3.2.1, PDF s. 120; III.3.2.1.1, PDF s. 131-132"
    date: "2026-11-01"
  - title: "BPA 2026 Transmission, Ancillary, and Control Area Service Rate Schedules (BP-26, Appendix E)"
    url: "https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26/Final-Proposal/Appendix-EFinal-Proposal-Transmission-Rate-Schedules-and-GRSPsBP26A01AP02.pdf"
    section: "Section IV.A-B, PDF s. 69-73 (UIE, FMM-IIE, RTD-IIE, fiyatlar, CAISO tarifesi 29.11(b) atıfları); IV.C.3, PDF s. 74 (%5 ya da 2 MW sınırı)"
    date: "2025-10-01"
  - title: "BPA Open Access Transmission Tariff"
    url: "https://www.bpa.gov/-/media/Aep/transmission/open-access-transmission-tariff/bpa-oatt.pdf"
    section: "§1.42-1.43, 1.47, 1.93, 1.98, PDF s. 21, 30-31; Attachment Q §4.2.4.5.2, PDF s. 512 (T-57, T-55)"
    date: "2025-10-01"
  - title: "BPA BP-26E Final Record of Decision"
    url: "https://www.bpa.gov/-/media/Aep/rates-tariff/bp-26e/bp-26e-a-01-bp-26e-rod.pdf"
    section: "§1.2.1, PDF s. 13 (EDAM 2026-05-01, yeni ve yeniden numaralanan charge code'lar)"
    date: "2026-11-10"
  - title: "BPA EIM 101 Workshop (ikincil kaynak, CAISO tarifesi değil)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "PDF s. 49, 52 (base schedule zamanları), s. 74-75 (yük, LAP, CC 64600, 64700, 64750), s. 95-96 (örnek), advisory aralıklar"
    date: "2018-09-13"
  - title: "BPA EIM Workshop, Mayıs 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf"
    section: "s. 30-31 (CC 6045, 6046), s. 39 (kodlar)"
    date: "2022-05-26"
  - title: "CAISO Tariff, Section 11, Settlements and Billing"
    url: "https://www.caiso.com/documents/section-11-california-iso-settlements-and-billing-as-of-jul-22-2026.pdf"
    section: "11.29.7.1, 11.29.7.1.1, PDF s. 169-170 (T+9B ve T+70B statement'ı, eksik sayacın doldurulması)"
    date: "2026-07-22"
  - title: "BPA üretici kaynağı örnek çalışma kitabı (ikincil kaynak, veri satırları boş)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-gr-gen-resource-imbalance-cc64750-64600-64700-20220513-0611-td20220106-recalc70.xlsx"
    section: "Uninstructed Imbalance Quantity, RTD UIE Amount, FMM IIE Amount, RTD IIE Amount"
    date: "2022"
  - title: "BPA yük örnek çalışma kitabı (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/xxxxx-cust-name-load-uiecc-64750-20220429-0755-td20211228-recalc70.xlsx"
    section: "Imbalance Quantity, Customer UIE Allocation, HourlyRTMLAPPrice"
    date: "2022"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 11 (5 dakikalık dispatch), s. 27 (15 dakikalık aralık), s. 30 (ORDC adder'ın sonu), s. 160 (saatlik day-ahead)"
    date: "2026-06"
  - title: "ERCOT Nodal Protocols, Section 6: Adjustment Period and Real-Time Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "§6.6.1.1, s. 6-139 (15 dakikalık fiyat); §6.6.1.6(1), s. 6-151 (rezerv fiyatı); §6.6.3.1(4), bölüm s. 6-167'den başlar (üretici sayaç fiyatı); §6.6.3.2, s. 6-182 (yük, RTSPPEW); §6.6.3.3, s. 6-186 (hub). Sayfalar dosyanın içindekiler listesindendir"
    date: "2026-12-01"
  - title: "ERCOT, Real-Time Market Energy Settlement (2026_11 eğitim sunumu)"
    url: "https://www.ercot.com/files/docs/2026/11/17/2026_11-Real-Time-Market-Energy-Settlement.pdf"
    section: "PDF s. 33 (yük örneği)"
    date: "2026-11"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-905-CD, NP6-788-CD, NP6-796-ER, /np3-965-er/60_sced_smne_gen_res"
  - title: "PJM Data Miner 2 API Guide, Version 15, 2026-02-10"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "s. 41-42 (rt_fivemin_hrl_lmps, rt_hrl_lmps), s. 51 (arşiv süreleri)"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "YYYYMMDD_5MIN_LMP.zip, YYYYMMDD_rt_lmp_final.csv"
  - title: "gridstatus istemci kodu, caiso.py (ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "PRC_RTPD_LMP, PRC_INTVL_LMP, LMP_TYPE, PRC_CORR_GRP, koşu kodları"
  - title: "BPA Day-Ahead Market final policy (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "PDF s. 6 (WEIM'in başlangıcı, Mayıs 2025'te 21 BA)"
    date: "2025-05-09"
  - title: "Utility Dive, EDAM is solid and stable so far (basın)"
    url: "https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/"
    section: "2026-05-01 PacifiCorp ile başlangıç"
    date: "2026-05"
  - title: "RTO Insider, PGE EDAM entry (basın)"
    url: "https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities"
    section: "2026-10-01 PGE girişi"
    date: "2026-10-01"
quiz:
  - q: "LMP 9 aralıkta 40, 3 aralıkta 200 dolar/MWh. Bir ünite yalnız pahalı 3 aralıkta 120 MW üretiyor ve 20 MW düz day-ahead pozisyonu taşıyor. Gerçek zaman tutarında 5 dakikalık uzlaştırma, saatlik ortalamaya göre kaç dolar fark yaratır?"
    choices: ["3,000", "3,600", "6,000"]
    answer: 1
    why: "Fark kovaryanstır. 5 dakikalık tutar 4,400 dolar, saatlik tutar (30 - 20) × 80 = 800 dolar, fark 3,600 dolar. Düz pozisyon sabittir, kovaryansa girmez. Pozisyonsuz hesap da 6,000 eksi 2,400 ile aynı farkı verir. 3,000 pozisyonu fiyat sıçramasından düşer, 6,000 ise yalnız 5 dakikalık gelirdir."
  - q: "LMP 10 aralıkta 20, 2 aralıkta 140 dolar/MWh. Bir yük ucuz aralıklarda 80 MW, pahalı aralıklarda 140 MW çekiyor. Day-ahead pozisyonu yok. Tutarlar ne olur?"
    choices: ["PJM ve MISO tipi 3,600 dolar, NYISO tipi 4,600 dolar", "PJM ve MISO tipi 4,600 dolar, NYISO tipi 3,600 dolar", "Her ikisi 3,600 dolar, çünkü yük hep saatlik uzlaşır"]
    answer: 0
    why: "PJM ve MISO'da yük saatlik MWh çarpı saatlik ortalama öder: 90 × 40 = 3,600 dolar. NYISO her RTD aralığını kendi fiyatıyla çarpar: 4,600 dolar. Aradaki 1,000 dolar kovaryanstır. Order 825 üreticinin gelirini aralığa bağladı, ama yükü her piyasada aralığa taşımadı."
  - q: "WEIM kaynağı: base schedule 200 MW, FMM 220 MW ve 30 dolar. RTD dispatch 230, 220, 210 MW, LMP 36, 30, 24 dolar. Sayaç 230, 220, 198 MW. Üç katmanın toplamı kaç dolar? (Pozitif kaynağa alacak.)"
    choices: ["136.00", "160.00", "150.00"]
    answer: 0
    why: "FMM IIE: 20 × 30 / 4 = 150. RTD IIE: +30, 0, -20, toplam 10. UIE: 0, 0, -12 × 24 / 12 = -24. Toplam 136. 160, UIE katmanını unutur. 150 yalnız FMM katmanıdır. Bölenlere dikkat: FMM'de 4, RTD'de 12."
  - q: "BPA'nın yük dosyasında base schedule 100 MW, sayaç 97 MW, saatlik LAP fiyatı 40 dolar. Dosya Customer UIE Allocation için -120 gösteriyor. Bu ne demek?"
    choices: ["Yük az çekti ve 120 dolar ceza ödüyor", "Yük 3 MWh'ı LAP fiyatından sisteme geri satmış gibi 120 dolar alıyor", "Yük saatlik uzlaştığı için tutar sıfırdır, -120 hatadır"]
    answer: 1
    why: "Quantity = (97 - 100) × -1 = +3. Amount = (3 × 40) × -1 = -120. BPA'nın müşteri dosyalarında negatif tutar müşteriye ödemedir. Aynı dosyalar sayaç 103 MW iken +120 yazar, bu da bir bedeldir. Eğitim sunumunda ise pozitif alacak demektir. Bir tutarı okumadan önce belgenin işaretini kontrol et."
  - q: "ERCOT, örnek sayılar. Eşit süreli üç SCED aralığında fiyatlar $30, $30 ve $180. Bir üretici 20, 40 ve 120 MW'lık base point'leri izliyor, sayacı 15 MWh. Başka bir taraf aynı düğümde 15 MWh'lik bir trade uzlaştırıyor. Adder sıfır. İkisi kaç dolar eder?"
    choices: ["İkisi de $1,200.00, çünkü 15 dakikanın tek fiyatı her şeyi kapsar", "Üretici $1,200.00, trade $1,950.00", "Üretici $1,950.00, trade $1,200.00"]
    answer: 2
    why: "Trade süre ağırlıklı fiyatla uzlaşır: (30 + 30 + 180) / 3 = $80.00, çarpı 15 = $1,200.00. Sayaçtaki üretim base point × saniye ile ağırlıklı fiyattan uzlaşır: (20 × 30 + 40 × 30 + 120 × 180) / 180 = $130.00, çarpı 15 = $1,950.00. Hiçbir base point 0.001 MW'ın altında değildir, yani alt sınır bir şey değiştirmez. Beş dakikalık uzlaştırma da aynı $1,950.00'ı öderdi, çünkü üretim base point'leri izledi. ERCOT 15 dakikada bir uzlaştırır, ama sayaç fiyatı dispatch'i izlemenin değerini korur."
---

Uzlaştırma aralığı, gerçek zaman enerjisinde bir miktarın ve bir fiyatın geçerli olduğu süredir. ABD'de bu süre piyasaya ve tarafa göre değişir. PJM, MISO, SPP, NYISO ve ISO-NE üreticiyi dispatch ettikleri aralıkta uzlaştırır, bu aralık 5 dakikadır. Dispatch, operatörün üniteye verdiği üretim talimatıdır. ERCOT 15 dakikada uzlaştırır. CAISO'nun Batı'daki gerçek zaman piyasası WEIM (Western Energy Imbalance Market) ise 15 ve 5 dakikalık iki katmanı üst üste koyar. Bu seçim doğrudan dolardır. Bir saatte yalnız üç pahalı aralıkta 60 MW üreten ünite 5 dakikalık uzlaştırmada \$4,500.00, saatlik ortalamada \$1,462.50 alır. Üstelik aynı piyasada yük başka bir aralıkla uzlaşabilir. Ders bu farkı tek bir kovaryans formülüne indirir ve WEIM'in üç katmanını sayıyla kurar.

## Nasıl çalışır

### Dispatch aralığı ve uzlaştırma aralığı

İki aralığı ayır. Dispatch aralığı, operatörün yeni talimat ve yeni LMP (locational marginal price, düğümsel marjinal fiyat) ürettiği süredir. Uzlaştırma aralığı, paranın hesaplandığı süredir. İkisi eşitse pahalı beş dakikada üreten pahalı beş dakikanın fiyatını alır. Uzlaştırma aralığı daha uzunsa miktar ve fiyat önce ortalanır, sonra çarpılır. Ortalamaların çarpımı, çarpımların ortalaması değildir. Aradaki fark, üretim ile fiyatın birlikte hareketidir.

### Order 825

FERC, Order 825 ile (2016-06-30) RTO ve ISO'lara üç hizalama getirdi. Gerçek zaman enerjisi dispatch edildiği aralıkta uzlaşacak. Gerçek zaman rezervi fiyatlandığı aralıkta uzlaşacak. Intertie (bölgeler arası bağlantı) işlemi çizelgelendiği aralıkta uzlaşacak. Kural bugün 18 CFR 35.28(g)(1)(vi) altındadır. Gerekçe açıktır: saatlik ortalamada ödeme, aralıktaki üretim ve fiyata değil, saatin ortalama üretimi ve ortalama fiyatına bağlı kalıyordu. Bu da tepki vermenin değerini gizliyordu.

Aynı order kıtlık fiyatını da bağladı. Tetik, enerji ya da rezerv kıtlığının "o aralığın fiyatlandırılması sırasında" görülmesidir. Yani belirleyen fiyatlama koşusudur, sayaçtaki gerçek durum değil.

### Saatlik nerede kaldı

Order 825 saatliği her yerden kaldırmadı. Üç yerde duruyor.

1. **Day-ahead.** PJM, MISO, SPP, NYISO, ISO-NE ve ERCOT'ta day-ahead piyasası saatliktir.
2. **Yük miktarı.** PJM ve MISO'da yük saatlik MWh ile uzlaşır. Bu yüzden şekilli yük o iki piyasada saatin ortalama fiyatını öder.
3. **Saatlik sayaç.** Üretici saatlik sayaç verebilir. PJM bu sayacı telemetri ya da state estimator verisiyle 5 dakikaya dağıtır, saat toplamında sayaca hangisi yakınsa onu seçer. Seçilen veri bile sayaçtan çok uzaksa saat düz dağılır ve 5 dakikalık avantaj gider.

### ERCOT: 15 dakika

ERCOT'un dispatch motoru SCED (security-constrained economic dispatch) normalde 5 dakikada bir çalışır. Settlement Point Price ise 15 dakikada bir çıkar. Yani ERCOT, incelenen piyasalar içinde uzlaştırma aralığı dispatch aralığından uzun olan tek piyasadır. Order 825'in Federal Register metninde ERCOT adı geçmez.

15 dakikalık tek aralıkta yine de birden çok fiyat vardır. Day-ahead pozisyonları ve trade'ler, SCED fiyatlarını süreyle ortalayan Settlement Point Price ile uzlaşır. Üreticinin sayaçtaki enerjisi kendi sayaç fiyatıyla uzlaşır. Bu fiyat aynı SCED fiyatlarını base point ile, yani SCED'in üniteye verdiği MW talimatıyla ağırlıklandırır. Sayaçtaki yük ise enerji ağırlıklı bir Load Zone fiyatı öder. Bu yüzden dispatch'i izleyip fiyat sıçramasına giren ünite sıçramanın parasını alır, trade almaz.

Gerçek zaman co-optimization 2025-12-05'te devreye girdi ve IMM (Independent Market Monitor, bağımsız piyasa izleyicisi) raporuna göre ORDC adder (kıtlıkta fiyata eklenen rezerv değeri) o tarihte bitti.

### WEIM: üç katman

WEIM 2014'ten beri çalışır ve CAISO dışındaki balancing authority'leri (BA, kendi bölgesinde arz ve talebi dengelemekten sorumlu kurum) gerçek zaman piyasasına bağlar. Mayıs 2025'te 21 BA vardı. Başlangıç noktası base schedule'dır: katılımcının saat için bildirdiği çizelge. BPA'nın (Bonneville Power Administration) 2018 anlatımına göre bildirimler T-75, T-55 ve T-40'ta girer. Burada T saatin başıdır. Katılımcının son tarihi T-55, EIM Entity'ninki T-40'tır. BPA'nın bugünkü tarifesi de müşterinin base schedule'ını T-55'te finansal olarak bağlayıcı sayar.

Base schedule'ın kendisi WEIM'de uzlaşmaz. "Imbalance" kelimesi burada base schedule'dan her sapmayı anlatır. Sapma üç adımda fiyatlanır.

1. **FMM (Fifteen-Minute Market).** Her 15 dakikalık aralık için finansal olarak bağlayıcı çizelge üretir. FMM ile base schedule arasındaki fark o FMM'nin LMP'siyle uzlaşır.
2. **RTD (Real-Time Dispatch).** 5 dakikalık talimattır. RTD ile FMM arasındaki fark o RTD'nin LMP'siyle uzlaşır.
3. **Sayaç.** Sayaç ile RTD talimatı arasındaki fark UIE (Uninstructed Imbalance Energy) olur. Bu da RTD'nin LMP'siyle uzlaşır.

İlk ikisi IIE'dir (Instructed Imbalance Energy, talimatlı dengesizlik). Hepsi aynı fikirdir: bir önceki pozisyonu, o koşunun fiyatıyla düzelt. Çarpan yoktur. BPA 2018'de bu üç charge code'un (uzlaştırma ekstresindeki kalem numarası) EIM uzlaştırma dolarlarının yaklaşık %70-80'ini taşıdığını söyledi.

Yük bu katmanlardan geçmez. Bir kez uzlaşır: sayaç eksi base schedule, saatlik LAP (load aggregation point, yükün toplu fiyat noktası) fiyatıyla. Teklif vermeyen üretici kendi pNode'unda uzlaşır. Çizelgesi T-57'den sonra değişmezse yalnız UIE katmanı kalır ve base schedule'dan ölçülür. Manual dispatch alırsa ya da çizelgesi değişirse üç katman da uygulanır. İki kural da BPA'nın tarife cetvelindedir (Section IV.A).

EDAM, WEIM'in day-ahead uzantısıdır. 2026-05-01'de PacifiCorp ile, 2026-10-01'de PGE ile devreye girdi. İlk tarih BPA'nın karar belgesinde de vardır, ikincisi basından gelir. EDAM bölgelerinde bir day-ahead katmanı eklenir. Onun uzlaştırma metni okunamadı, bu yüzden ders onu hesaplamaz. CAISO, EDAM ile yeni charge code'lar ekledi ve bazı eski kodların numarasını değiştirdi. Aşağıdaki kod numaraları 2018 ve 2022'den gelir, güncel bir ekstreyle karşılaştır.

## Hesap

### Aralıkta uzlaştırma ve ortalamada uzlaştırma

::: formul
Uzlaştırma süresi $T$ saat, içindeki aralıklar $i=1,\dots,n$ olsun. Süre $\tau_i$ saattir ve $\sum_i\tau_i=T$ eder.

$$Pay^{int}=\sum_{i=1}^{n}q_i\,\lambda_i\,\tau_i$$

Eşit aralıklarda ($\tau_i=T/n$) ortalama yöntemi şöyledir:

$$Pay^{avg}=T\,\bar q\,\bar\lambda,\qquad \bar q=\frac{1}{n}\sum_i q_i,\qquad \bar\lambda=\frac{1}{n}\sum_i\lambda_i$$

İkisinin farkı, süre çarpı miktar ile fiyatın kitle kovaryansıdır:

$$Pay^{int}-Pay^{avg}=T\,\operatorname{cov}(q,\lambda)=T\,\frac{1}{n}\sum_i(q_i-\bar q)(\lambda_i-\bar\lambda)$$

Bir saat ve 12 aralıkta $T=1$, $\tau_i=1/12$ olur. Day-ahead pozisyonu varsa $q_i$ yerine $q_i-q^{DA}$ yazılır. $q^{DA}$ aralık içinde sabit olduğu için kovaryans değişmez.
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $q_i$ | $i$ aralığındaki güç | MW | Order 825, M28 §1A.1 |
| $\lambda_i$ | O aralığın gerçek zaman LMP'si | \$/MWh | Order 825 |
| $\tau_i$ | Aralık süresi. NYISO'da $S_i/3600$, $S_i$ saniye | saat | NYISO MST §4.5.2-3 |
| $T$ | Uzlaştırma periyodu: bir saat ya da çeyrek saat | saat | Bu derste genelleştirme |
| $n$ | Periyottaki aralık sayısı | adet | |
| $q^{DA}$ | Day-ahead pozisyonu. Saate düz dağılır, MW gibi okunur | MW | M28 §3.8 |
| $\operatorname{cov}(q,\lambda)$ | Kitle kovaryansı, $n$'e bölünür | \$/saat | Cebirsel özdeşlik |

Kovaryans formülü bütün tartışmayı özetler. Düz yükte kovaryans sıfırdır ve aralık önemsizdir. Pahalı dakikada çalışan peaker ve batarya kazanır. Ucuz dakikada üreten kaynak kaybeder, çünkü ortalama onu fazla öderdi. Formül işaretlidir.

Piyasalar şöyle ayrışır. Tablo gerçek zaman içindir. Day-ahead ilk altı piyasada saatliktir, CAISO için doğrulanmadı.

| Piyasa | Üretici | Gerçek zamanda yük | Kaynak |
|---|---|---|---|
| PJM | 5 dakika. Saatlik sayaç telemetri ya da state estimator ile şekillenir. Bu veri sayaçtan, sayacın %20'sinden ve 10 MWh'ten fazla ayrışırsa saat düz dağılır | Saatlik MWh, 5 dakikalık fiyatlara düz dağılır | M28 §1A.1. Kurallar Rev. 79 ile girdi, 2018-04-01 |
| MISO | 5 dakika. `RES_LP_VOL`, sayaca göre ayarlanmış telemetri hacmidir, aralık sayacı verilmişse odur | Saatlik hacim çarpı saatlik `RT_LMP_EN` | MS-OP-029 r61 D.1, D.25 |
| SPP | 5 dakika. Sıra: 5 dakikalık sayaç, profillenmiş saatlik sayaç, state estimator | Aynı 5 dakikalık miktar | Guide 3.1 §2.7.1 |
| NYISO | RTD aralığı, süre saniyeden girer | Load Zone bazında RTD aralığı | MST §4.5.2-3 |
| ISO-NE | 5 dakika. Aynı %20 ve 10 MW testi | 5 dakikalık sayaçlı Load Asset'te 5 dakika. Saatlik sayaçlıda düz dağılım | MR1 III.3.2.1.1 |
| ERCOT | 15 dakika. Sayaç fiyatı base point × saniye ile ağırlıklı | 15 dakika, sayaçtaki MWh enerji ağırlıklı Load Zone fiyatı `RTSPPEW` ile | Protocols §6.6.3.1(4), §6.6.3.2 |
| CAISO (WEIM) | FMM $q/4$, RTD $q/12$ | Saatlik LAP fiyatı | BPA tarife cetveli IV.A; BPA 2018, s. 95-96 |

Süre terimi tarife dilinde şöyle görünür. İşaretler de farklıdır.

| Piyasa | Yazım | İşaret |
|---|---|---|
| MISO | `RT_ASM_NXE_CPN` $=\sum_i[(NXE_i+SCHD\_OFFSET\_VOL)\,RT\_LMP\_EN\_INT/12](-1)+\dots$ | Bedel pozitif, arz negatif |
| SPP | `#RtEnergy5minAmt` $=RtLmp5minPrc\times[\dots]/12$ | Bedel pozitif, ödeme negatif |
| NYISO | $(\min(AE_{iu},RTS_{iu})-DAS_{hu})\times LBMP^{RT}_{iu}\times S_i/3600$. LBMP negatifse ya da reserve pickup'ta $\min$ yerine $AE_{iu}$ | Alacak pozitif |

NYISO'daki $\min$ fazla üretimin ödemesini sınırlar. Ayrıntısı "Talimata uymamanın bedeli" dersindedir.

### ERCOT: bir aralıkta üç fiyat

Kurallar Nodal Protocols'ın 2026-12-01 tarihli metninde, Section 6.6'dadır. ERCOT, QSE (qualified scheduling entity) ile hesaplaşır. Pozitif tutar QSE'nin borcudur.

::: formul
Bir Resource Node'un 15 dakikalık fiyatı, içindeki SCED aralıkları $y$ üzerinden:

$$RTSPP=\max\Bigl(-251,\ \sum_y w_y\,(RTLMP_y+RTRDPA_y)\Bigr),\qquad w_y=\frac{s_y}{\sum_y s_y}$$

Üreticinin sayaç fiyatı base point ile de ağırlıklanır, base point en az 0.001 MW sayılır:

$$\lambda^{meter}=\max\Bigl(-251,\ \sum_y w^{BP}_y\,RTLMP_y+RTRDP\Bigr)$$

$$w^{BP}_y=\frac{b_y\,s_y}{\sum_y b_y\,s_y},\qquad b_y=\max\Bigl(0.001,\ \sum_r\max(0,\ BP_{r,y})\Bigr)$$

QSE'nin aralıktaki net pozisyonu, MWh:

$$Q=\frac{SSSK+DAEP+RTQQEP-SSSR-DAES-RTQQES}{4}$$

Hub, Load Zone ve Resource Node'da gerçek zaman tutarı (`RTEIAMT`), depolama şarjı hariç:

$$A^{hub}=-RTSPP\,Q$$

$$A^{zone}=-\bigl[RTSPP\,Q+RTSPPEW\,(G-L)\bigr]$$

$$A^{node}=-\bigl[E\,\lambda^{meter}+RTSPP\,Q\bigr]$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $RTSPP$ | 15 dakikanın Settlement Point Price'ı. -\$251'in altına inmez | \$/MWh | Protocols §6.6.1.1, s. 6-139 |
| $RTLMP_y$, $RTRDPA_y$ | SCED aralığı $y$'nin LMP'si ve reliability deployment price adder'ı | \$/MWh | Protocols §6.6.1.1 |
| $s_y$, $w_y$ | SCED aralığı $y$'nin 15 dakika içindeki saniyesi ve payı (`RNWF`) | saniye, birimsiz | Protocols §6.6.1.1 |
| $BP_{r,y}$, $b_y$ | Base point, SCED'in $r$ kaynağına verdiği MW talimatı. $b_y$ aynı sayaçtaki kaynakları toplar, negatif base point'i sıfır sayar ve 0.001'in altına inmez | MW | Protocols §6.6.3.1(4) |
| $\lambda^{meter}$, $RTRDP$ | Sayaç fiyatı (`RTRMPR`) ve yalnız saniyeyle ortalanan deployment adder'ı | \$/MWh | Protocols §6.6.3.1(4) |
| $SSSK$, $SSSR$ | Self-schedule, sink ve source tarafı | MW | Protocols §6.6.3.1-3 |
| $DAEP$, $DAES$ | Day-ahead alış ve satış | MW | Protocols §6.6.3.1-3 |
| $RTQQEP$, $RTQQES$ | Alınan ve satılan enerji trade'leri | MW | Protocols §6.6.3.1-3 |
| $RTSPPEW$ | Enerji ağırlıklı Load Zone fiyatı | \$/MWh | Protocols §6.6.3.2, s. 6-182 |
| $L$, $G$ | Sayaçtaki yük ve settlement-only üretim (`RTAML`, `RTMGSOGZ`) | MWh | Protocols §6.6.3.2 |
| $E$ | Sayaçtaki üretimin QSE'ye düşen payı | MWh | Protocols §6.6.3.1, s. 6-167'den |

Yani yük de 15 dakikada bir uzlaşır, fiyatı $RTSPPEW$'dir. Aynı Load Zone'daki program ve trade'ler $RTSPP$ kullanır. Rezerv fiyatları aynı süre ağırlıklarını kullanır (§6.6.1.6(1), s. 6-151) ve ürün bazında `NP6-796-ER` içinde yayımlanır.

::: ornek
**Aynı 10 MWh, iki fiyat.** Fiyatlar örnektir, ağırlıklar ERCOT'undur. Her biri 300 saniyelik üç SCED aralığı var, adder yok. Python'da hesaplandı.

| SCED aralığı | LMP | Base point, MW | Üretim, MWh |
|---|---:|---:|---:|
| 1 | \$25 | 0 | 0 |
| 2 | \$40 | 36 | 3 |
| 3 | \$310 | 84 | 7 |

1. **Trade.** Süre ağırlıklı fiyat (25 + 40 + 310) / 3 = **\$125.00**. 40 MW'lık trade bu aralıkta 10 MWh'tir ve **\$1,250.00** eder.
2. **Sayaçtaki üretim.** 0, 36 ve 84 MW'lık base point'ler 0.001, 36 ve 84 ağırlığını verir. Sayaç fiyatı (0.001 × 25 + 36 × 40 + 84 × 310) / 120.001 = **\$228.9983** olur, aynı 10 MWh **\$2,289.98** alır. Beş dakikalık uzlaştırma \$2,290.00 öderdi. İki sentlik fark 0.001 MW'lık alt sınırdan gelir.
3. Üretici trade'den \$1,039.98 fazla alır. Beş dakikalık uzlaştırmada fark \$1,040.00 olurdu. Bu, formüldeki $T\operatorname{cov}(q,\lambda)$ terimidir: kovaryans 4,160.00, çarpı 0.25 saat.
4. Ağırlık sayaçtan değil base point'ten gelir. SCED düz 40 MW isteseydi ve ünite yine 0, 3 ve 7 MWh üretseydi, sayaç fiyatı \$125.00 olur, enerjisi \$1,250.00 alırdı. Bütün base point'ler sıfırsa 0.001 MW'lık alt sınır ağırlıkları eşitler, fiyat yine \$125.00 olur. ERCOT'un dispatch'ten sapma için ayrıca yazdığı bedel burada yok.
5. Ünite ayrıca day-ahead'de 40 MW satmış olsun. O zaman $Q$ = -10 MWh, gerçek zaman tutarı -(2,289.98 - 1,250.00) = **-\$1,039.98**, yani ödemedir. Net enerjisi sıfırdır, net parası değildir.
6. **Yük, ERCOT'un kendi örneği.** QSE day-ahead'de 120 MW, trade ile 200 MW aldı, yükü 100 MWh çekti. $RTSPP$ = \$90 ve $RTSPPEW$ = \$91 iken tutar -(90 × 80 - 91 × 100) = **\$1,900.00**, yani borçtur (sunum, PDF s. 33).
7. **Taban.** -\$300, -\$300 ve -\$240'lık üç aralığın ortalaması -\$280'dir. Settlement Point Price -\$251 olur, çünkü taban ortalamaya uygulanır.
:::

::: dikkat
**Bu kadarı bir ERCOT ekstresini yeniden kurmaya yetmez.** Hub ve Load Zone fiyatları birçok baradan kurulur, ders bunun nasıl yapıldığını göstermez. $RTSPPEW$'nin arkasındaki ağırlıklar da burada yok. Depolama şarjının kendi terimleri var. Protokol metninde henüz yürürlükte olmayan iki değişiklik de basılıdır, NPRR1188 ve NPRR1214. Base point ağırlıklarını korur, deployment adder'ını sayaç fiyatından çıkarırlar.
:::

### WEIM üretici kaynağı

::: formul
$$IIE^{FMM}=\frac{(q^{FMM}-q^{BS})\,\lambda^{FMM}}{4}$$

$$IIE^{RTD}_i=\frac{(q^{RTD}_i-q^{FMM})\,\lambda^{RTD}_i}{12},\qquad UIE_i=\frac{(q^{meter}_i-q^{RTD}_i)\,\lambda^{RTD}_i}{12}$$

Bir FMM aralığındaki toplam, üç RTD aralığı ($i=1,2,3$) üzerinden:

$$Total=IIE^{FMM}+\sum_{i=1}^{3}\bigl(IIE^{RTD}_i+UIE_i\bigr)=IIE^{FMM}+\sum_{i=1}^{3}\frac{(q^{meter}_i-q^{FMM})\,\lambda^{RTD}_i}{12}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $q^{BS}$ | Base schedule | MW | BPA OATT §1.93; BPA 2018, s. 95-96 |
| $q^{FMM}$ | 15 dakikalık piyasa çizelgesi | MW | BPA 2018, s. 95-96 |
| $q^{RTD}_i$ | 5 dakikalık dispatch | MW | BPA 2018, s. 95-96 |
| $q^{meter}_i$ | Sayaç üretimi | MW | BPA 2018, s. 95-96 |
| $\lambda^{FMM}$, $\lambda^{RTD}_i$ | O koşunun, kaynağın pNode'undaki LMP'si | \$/MWh | BPA tarife cetveli IV.A.2 |
| 4 ve 12 | MW'ı MWh'e çevirir: saatte 4 ve 12 aralık | 1/saat | BPA 2018, s. 95-96 |
| $IIE^{FMM}$ | CC 64600 | \$ | BPA tarife cetveli IV.A.2; kodlar: BPA 2018, s. 75; BPA Mayıs 2022, s. 39 |
| $IIE^{RTD}_i$ | CC 64700 | \$ | Aynı |
| $UIE_i$ | CC 64750 | \$ | Aynı |

Son satırdaki sadeleşme önemli bir şey söyler. RTD IIE ile UIE aynı fiyatla işler. Bu ayrım toplam doları değiştirmez, doların hangi koda düşeceğini değiştirir. Etiket yine de önemlidir, çünkü CC 6046 sınırı UIE'ye bakar.

BPA'nın 2022 müşteri dosyası aynı hesabı enerji olarak yazar:

::: formul
$$UIE\ Quantity=Meter-RT\ Expected-FMM\ Expected-Standard\ Ramping-Base\ Schedule$$
:::

`RTD UIE Amount = IF J=1 THEN 0 ELSE -1 × (Qty × RTD LMP)`, `FMM IIE Amount = IF H=1 THEN 0 ELSE -1 × (FMM Expected × FMM LMP)`, `RTD IIE Amount = IF J=1 THEN 0 ELSE -1 × (RT Expected × RTD LMP)`. H ve J bayrakları Oversupply Management Protocol ya da negatif fiyatta contingency reserve teslimi için kalkar ve tutarı sıfırlar. Bu dosyanın örnek satırları boştur, yalnız formül okunabildi. Beklenen enerjileri kademeli farklar olarak okursam ve Standard Ramping Energy sıfırsa, formül sunumdaki $(q^{meter}-q^{RTD})/12$ ile aynı çıkar. Bu okuma kaynakta yazmaz, bir çıkarımdır.

### WEIM yükü ve zamanlama testi

::: formul
Saat $h$ için, BPA'nın müşteri dosyası işaretiyle (negatif tutar müşteriye ödeme):

$$Q_h=-(Meter_h-BS_h),\qquad Amount_h=-(Q_h\times\lambda^{LAP}_h)$$

CC 6046 sınırı, $L$ müşterinin günlük ortalama çizelgesi (MW) olmak üzere:

$$Limit=\max(0.05\,L,\ 2\ \text{MW})$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Meter_h$, $BS_h$ | Saatlik sayaç ve base schedule | MWh | BPA yük dosyası, 2022 |
| $\lambda^{LAP}_h$ | `HourlyRTMLAPPrice` | \$/MWh | BPA yük dosyası, 2022 |
| $Amount_h$ | CC 64750 üzerinden müşteri payı | \$ | BPA yük dosyası, 2022 |
| $Limit$ | Günlük ortalama mutlak UIE sınırı | MW | BPA tarife cetveli IV.C.3 |

CC 6045 ve CC 6046, piyasanın bedelini ve alacağını BPA'nın müşterilerine aktarır. Balancing Test, base schedule ve interchange toplamını saatlik talep tahminiyle karşılaştırır. BA testi geçemezse ve müşteri buna katkı yaptıysa CC 6045 bedeli gelir. BA geçer ve müşterinin günlük ortalama mutlak UIE'si sınırın altındaysa CC 6046 alacağı gelir. Tarife cetveli %5'i müşterinin günlük ortalama çizelgesinden alır ve alacağı koşulu sağlayan müşteriler arasında sayaçtaki yüke göre paylaştırır.

## Örnek

::: ornek
**Sayıların türü.** A, B ve D bölümleri örnektir. C bölümünün girdileri BPA'nın 2018 eğitim örneğidir, gerçek piyasa verisi değildir. Hesaplar Python ile çalıştırıldı.

**A. Aralık mı, ortalama mı (örnek).** Saatin 12 LMP'si: 9 aralıkta \$30, 3 aralıkta \$300. Basit ortalama **\$97.50**. Gelir tutarları pozitiftir.

1. Peaker yalnız pahalı 3 aralıkta 60 MW üretir. Enerji 15 MWh, $\bar q$ 15 MW. Değişken maliyet \$90/MWh, yani \$1,350.00.
2. 5 dakikalık ödeme: 3 × 60 × 300 / 12 = **\$4,500.00**. Yakalanan fiyat \$300.00.
3. Saatlik ödeme: 15 × 97.50 = **\$1,462.50**. Yakalanan fiyat \$97.50.
4. Fark \$3,037.50. Kovaryans da 3,037.50 çıkar. Marj \$3,150.00'dan \$112.50'ye düşer.
5. Aynı ünite 20 MW düz day-ahead pozisyonu taşısın. Gerçek zaman tutarı 5 dakikada \$2,550.00, saatlikte -\$487.50 olur. Fark yine \$3,037.50.
6. Düz 100 MW yük: iki yöntemde de \$9,750.00. Kovaryans 0.
7. 60 MW üreten başka bir ünite yalnız ucuz 9 aralıkta çalışsın. Enerji 45 MWh. 5 dakikada \$1,350.00, saatlikte \$4,387.50 alır. Fark **-\$3,037.50**. Ortalama bu üniteyi fazla öderdi.
8. Şekilli yük: ucuz aralıklarda 90 MW, pahalı aralıklarda 150 MW, toplam 105 MWh. PJM ve MISO tipi: 105 × 97.50 = **\$10,237.50**. SPP ve NYISO tipi, aralık aralık: **\$13,275.00**, yani \$126.43/MWh. Fark \$3,037.50. 60 MW'lık aynı basamak aynı kovaryansı verir.

**B. Sayaç ve süre (örnek).**

1. PJM testi: sayaç 100 MWh, telemetri 130 MWh. Fark 30 MWh. Bu, sayacın %30'udur, manual da sayaca göre ölçer. İki eşik de aşıldı, saat düz dağılır.
2. Sayaç 30 MWh, telemetri 38 MWh. Fark 8 MWh. Yüzde eşiği aşıldı (%26.7), 10 MWh eşiği aşılmadı. Şekil kalır. Test "ve" ile çalışır.
3. Düz dağılımın bedeli: A'daki peaker düz profillenirse 12 aralıkta 15 MW sayılır. Ödeme \$1,462.50 olur, 5 dakikalık avantajın tamamı gider.
4. NYISO süresi: 100 MW, \$40, $S_i$ = 300 saniye. Enerji 8.333 MWh, tutar \$333.33. Aynı aralık 240 saniye sürerse 6.667 MWh, \$266.67. Düzeltme kendiliğinden gelir.

**C. WEIM kaynağı, bir FMM aralığı (BPA'nın girdileri, Python ile yeniden hesap).** Base schedule 350 MW, FMM 385 MW, FMM LMP \$22.50. Pozitif tutar kaynağa alacaktır.

| Aralık | RTD MW | LMP | Sayaç MW | RTD IIE | UIE |
|---|---:|---:|---:|---:|---:|
| :15-:20 | 400 | 23.50 | 405 | +29.375 | +9.792 |
| :20-:25 | 355 | 20.75 | 360 | -51.875 | +8.646 |
| :25-:30 | 320 | 17.50 | 310 | -94.792 | -14.583 |
| Toplam | | | | -117.292 | +3.854 |

1. FMM IIE: 35 × 22.50 / 4 = **+\$196.875**. Kaynak 8.750 MWh'ı FMM'de satar.
2. RTD IIE: +15 × 23.50 / 12, -30 × 20.75 / 12, -65 × 17.50 / 12. Toplam **-\$117.292**.
3. UIE: +5 × 23.50 / 12, +5 × 20.75 / 12, -10 × 17.50 / 12. Toplam **+\$3.854**.
4. Toplam, yuvarlamadan: **+\$83.4375**, yani \$83.44. BPA'nın slaytı \$83.45 gösterir, çünkü yuvarlanmış terimleri toplar.
5. Sadeleşmiş formülle sağlama: sayaç eksi FMM 20, -25, -75 MW. Tutarlar +39.167, -43.229, -109.375, yuvarlamadan toplam -\$113.4375. Bu değer RTD IIE artı UIE'ye eşittir.
6. Enerji: sayaç 89.583 MWh, base schedule 87.500 MWh, net +2.083 MWh.
7. Kaynak bu 2.083 MWh üzerinden \$83.44 kazandı, yani \$40.05/MWh. Bu, aralıktaki her LMP'nin üzerindedir. Nedeni şudur: FMM'de 8.750 MWh'ı \$22.50'den sattı, gerçek zamanda net 6.667 MWh'ı \$113.44'e, ortalama \$17.02'den geri aldı.
8. BPA dosyasının işaretiyle aynı kalemler: FMM IIE -196.875, ilk UIE -9.792. Negatif burada ödemedir. İlk aralığın UIE miktarı 33.750 - 1.250 - 2.917 - 0 - 29.167 = 0.4167 MWh, yani (405 - 400) / 12.

Bu toplam, kaynağın tüm geliri değildir. Base schedule'daki 87.500 MWh WEIM'de uzlaşmaz.

**D. WEIM yükü ve sınır (örnek).** Base schedule 100 MW, LAP \$40, bir saat.

1. Sayaç 103 MW: $Q$ = -3, tutar (-3 × 40) × -1 = **+\$120**. BPA dosyasında bu bir bedeldir.
2. Sayaç 97 MW: $Q$ = +3, tutar **-\$120**. Bu müşteriye ödemedir.
3. CC 6046 sınırı: günlük ortalama çizelge 20 MW ise 2.0 MW, 100 MW ise 5.0 MW, 400 MW ise 20.0 MW. Çizelgesi 100 MW, günlük ortalama mutlak UIE'si 4 MW olan müşteri sınırın altındadır.
:::

::: dikkat
**WEIM kuralı burada BPA tarafından okundu.** CAISO sunucuları buradan açılmadı, bu yüzden CAISO'nun uzlaştırma formülleri okunmadı. Üç katman ve fiyatları, BPA'nın 2025-10-01'den beri yürürlükteki tarife cetvelinden gelir. Bu cetvel CAISO'nun bedellerini BPA'nın müşterilerine aktarır ve her katman için CAISO tarifesinin 29.11(b) bölümüne atıf yapar. Bölenler ve sayılar BPA'nın 2018 sunumundandır. BPA katılımcıdır, kural koyucu değildir.

**İşaret belgeye göre değişir.** BPA sunumunda pozitif alacaktır. BPA müşteri dosyasında negatif ödemedir. Bir tutarı karşılaştırmadan önce belgenin işaretini kontrol et.

**İlk ekstrede UIE sıfır görünebilir.** CAISO ilk ekstreyi T+9B'de (işlem gününden 9 iş günü sonra) çıkarırken üreticinin sayacı eksikse yerine Total Expected Energy değerini kullanır (tarife 11.29.7.1.1). UIE az ya da sıfır çıkar, gerçek değer T+70B yeniden hesabında gelir. T+9B ekstresindeki küçük UIE, talimata uyulduğunu kanıtlamaz.

**"ABD her aralığı kendi fiyatıyla öder" cümlesi yarım doğrudur.** Beş piyasada üretici için doğrudur. ERCOT'ta base point'lerini izleyen üretici için doğrudur. PJM ve MISO yükü saatin ortalamasını öder. SPP ve NYISO yükü aralıkla uzlaşır. ISO-NE sayaca göre ayrılır. ERCOT yükü 15 dakikalık bir fiyat öder.
:::

## Veride nerede görürsün

::: veri
| Sistem | Aralık fiyatı | Saatlik ya da üst fiyat | Alan ve not |
|---|---|---|---|
| PJM Data Miner 2 | `rt_fivemin_hrl_lmps` | `rt_hrl_lmps` | Düğüm `pnode_id`. Arşive geçiş 186 gün ve 731 gün |
| MISO | Haftalık `YYYYMMDD_5MIN_LMP.zip` | `YYYYMMDD_rt_lmp_final.csv` | Saatlik dosya `HE 1` - `HE 24` sütunlarıdır. Üreticinin `RT_LMP_EN_INT` değerini buradan kuramazsın |
| ISO-NE | `lmp_5min_YYYYMMDD_HH-HH.csv` | `lmp_rt_final_YYYYMMDD.csv` | `Locational Marginal Price` |
| ERCOT | `NP6-788-CD`, her SCED | `NP6-905-CD`, 15 dakika, `/np6-905-cd/spp_node_zone_hub` | Filtreler `settlementPoint`, `deliveryIntervalFrom`, `deliveryIntervalTo` |
| ERCOT sayaç | `/np3-965-er/60_sced_smne_gen_res` | | 60 gün sonra, üretim kaynağı bazında Settlement Metered Net Energy, filtre `resourceCode` |
| CAISO FMM | OASIS `PRC_RTPD_LMP`, koşu `RTPD` | | `LMP_TYPE`: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` |
| CAISO RTD | OASIS `PRC_INTVL_LMP`, koşu `RTM` | | Aynı. Düzeltmeler ayrı raporda: `PRC_CORR_GRP` |
| WEIM ekstresi | CC 64600, 64700, 64750 | | Katılımcıya özeldir, açık veri değildir |

**Erişim, 2026-12-28.** MISO ve ISO-NE dosyaları açıldı. PJM API 403 döndü, CAISO sunucuları DNS'te çözülmedi. ERCOT'un sitesi burada 403 döndü; protokolleri ve eğitim sunumu aynı gün, sitenin kabul ettiği bir bağlantıdan okundu. Yukarıdaki PJM, ERCOT ve CAISO alanları API belgesi ve gridstatus kodundan gelir, canlı satırla test edilmedi.

WEIM tutarını yeniden kurmak için iki seri gerekir: FMM ve RTD. BPA'nın 2018 sunumuna göre her koşu ileri dönük advisory aralıklar da yayımlar. FMM'de 4-7, RTD'de 9-13 aralık. Saklanmış bir advisory değer, bağlayıcı fiyat değildir.
:::
