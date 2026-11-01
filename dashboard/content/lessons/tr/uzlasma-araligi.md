---
id: uzlasma-araligi
track: uzlasma
title: "Beş dakika, on beş dakika ve WEIM katmanları"
minutes: 20
status: taslak
as_of: 2026-11-01
labs: []
sources:
  - title: "FERC Order 825, 81 FR 42882"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma ve dispatch aralığının hizalanması, kıtlık fiyatı, dipnot 33 (CAISO intertie)"
    date: "2016-06-30"
  - title: "18 CFR 35.28"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(vi) uzlaştırma aralıkları, (g)(1)(iv)(A) kıtlık fiyatı"
  - title: "PJM Manual 28 Rev. 104: Operating Agreement Accounting"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1, PDF s. 16-18 (5 dakikalık uzlaştırma, sayaç şekillendirme, yük), §3.8"
    date: "2026-03-01"
  - title: "MISO MS-OP-029 Market Settlements, r59"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.1, D.25, PDF s. 190, 193 (RT_ASSET_EN_HR, RT_LMP_EN, RES_LP_VOL, RT_ASM_NXE_CPN)"
    date: "2026-07-01"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§9.1.5.1 (saatlik fiyat, 5 dakikalık ex-post LMP'lerin süre ağırlıklı ortalaması)"
    date: "2025-09-30"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6, §2.7.1 (#RtEnergy5minAmt, sayaç sırası)"
    date: "2026-09-18"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.5.2.1.1-2 (arz), §4.5.3.1 (yük), S_i/3600"
    date: "2026-10-29"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.3.2.1(d), (g), III.3.2.1.1"
    date: "2026-11-01"
  - title: "BPA EIM 101 Workshop (ikincil kaynak, CAISO tarifesi değil)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "PDF s. 75, 95-96 (CC 64600, 64700, 64750 ve örnek), base schedule zamanları, yük ve LAP"
    date: "2018-09-13"
  - title: "BPA EIM Workshop, Mayıs 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220526-eim-workshop.pdf"
    section: "s. 30-31 (CC 6045, 6046), s. 39 (kodlar)"
    date: "2022-05-26"
  - title: "BPA EIM Workshop, Mart 2022 (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20220331-eim-workshop.pdf"
    section: "T+7B sayaç, T+70B ilk yeniden hesap, boş sayacın beklenen enerjiyle doldurulması"
    date: "2022-03-31"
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
    section: "PDF s. 27 (15 dakikalık aralık), s. 30 (ORDC adder'ın sonu)"
    date: "2026-06"
  - title: "ERCOT eğitim sunumu, 2024_09 Settlement Energy and PTP Obligations (arama özeti, ikincil kaynak)"
    url: "https://www.ercot.com/files/docs/2024/05/14/2024_09_Settlement_Energy_and_PTP_Obligations.pdf"
    section: "Load Zone'da RTSPPEW terimi"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP6-905-CD, NP6-788-CD, /np3-965-er/60_sced_smne_gen_res"
  - title: "ERCOT NP6-788-CD ürün sayfası, arşiv kopyası"
    url: "http://web.archive.org/web/20261022044344/https://www.ercot.com/mp/data-products/data-product-details?id=NP6-788-CD"
    section: "Üretim sıklığı, Display Duration"
    date: "2026-10-22"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "rt_fivemin_hrl_lmps, rt_hrl_lmps"
  - title: "MISO Market Reports"
    url: "https://www.misoenergy.org/markets-and-operations/real-time--market-data/market-reports/"
    section: "YYYYMMDD_5MIN_LMP.zip, YYYYMMDD_rt_lmp_final.csv"
  - title: "gridstatus istemci kodu, caiso.py (ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "PRC_RTPD_LMP, PRC_INTVL_LMP, LMP_TYPE, PRC_CORR_GRP, koşu kodları"
  - title: "BPA Day-Ahead Market final policy (ikincil kaynak)"
    url: "https://www.bpa.gov/-/media/Aep/projects/day-ahead-market/20250509-dam-final-policy.pdf"
    section: "WEIM katılımcı sayısı, Mayıs 2025"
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
  - q: "ERCOT'ta bir kaynak 15 dakikalık aralığın son dakikalarına doğru rampa yapıyor, SCED fiyatı da o dakikalarda sıçrıyor. Kaynakların desteklediği cümle hangisi?"
    choices: ["Order 825 ERCOT'u da bağlar, kaynak her 5 dakikanın fiyatını alır", "ERCOT aralığı 15 dakikadır, Order 825 metninde ERCOT geçmez, aralık içi kovaryans tek fiyatta kaybolur, tam denklem okunmadı", "ERCOT saatlik uzlaşır, 15 dakikalık fiyat yalnız raporlama içindir"]
    answer: 1
    why: "IMM raporu uzlaştırma aralığını 15 dakika verir. Order 825'in Federal Register metninde ERCOT adı yoktur. Aralık içinde tek fiyat varsa, üretimin fiyatla eşleşmesi ödenmez. Tam denklem Nodal Protocols §6.6'dadır ve okunamadı. Load Zone tarafında ikinci bir terim de var, bu yüzden MWh çarpı fiyat her durumda yetmez."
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

1. **Day-ahead.** PJM, MISO, SPP, NYISO ve ISO-NE'de day-ahead piyasası saatliktir.
2. **Yük miktarı.** PJM ve MISO'da yük saatlik MWh ile uzlaşır. Bu yüzden şekilli yük o iki piyasada saatin ortalama fiyatını öder.
3. **Saatlik sayaç.** Üretici saatlik sayaç verebilir. PJM bu sayacı telemetri ya da state estimator verisiyle 5 dakikaya dağıtır. İki veri çok ayrışırsa saat düz dağılır ve 5 dakikalık avantaj gider.

### ERCOT: 15 dakika

ERCOT'un dispatch motoru SCED (security-constrained economic dispatch) normalde 5 dakikada bir çalışır. Settlement Point Price ise 15 dakikada bir çıkar. Yani ERCOT, incelenen piyasalar içinde uzlaştırma aralığı dispatch aralığından uzun olan tek piyasadır. Order 825'in Federal Register metninde ERCOT adı geçmez. Bir 15 dakikalık aralıkta kaynak, MWh'ine tek fiyat alır. Gerçek zaman co-optimization 2025-12-05'te devreye girdi ve IMM (Independent Market Monitor, bağımsız piyasa izleyicisi) raporuna göre ORDC adder (kıtlıkta fiyata eklenen rezerv değeri) o tarihte bitti. Aralık uzunluğunu doğrulayan kaynak bu rapordur. ERCOT'un kural metni okunamadı.

### WEIM: üç katman

WEIM 2014'ten beri çalışır ve CAISO dışındaki balancing authority'leri (BA, kendi bölgesinde arz ve talebi dengelemekten sorumlu kurum) gerçek zaman piyasasına bağlar. Mayıs 2025'te 21 BA vardı. Başlangıç noktası base schedule'dır: katılımcının saat için bildirdiği çizelge. BPA'nın (Bonneville Power Administration) 2018 anlatımına göre bildirimler T-75, T-55 ve T-40'ta girer. Burada T saatin başıdır. Katılımcının son tarihi T-55, EIM Entity'ninki T-40'tır.

Base schedule'ın kendisi WEIM'de uzlaşmaz. "Imbalance" kelimesi burada base schedule'dan her sapmayı anlatır. Sapma üç adımda fiyatlanır.

1. **FMM (Fifteen-Minute Market).** Her 15 dakikalık aralık için finansal olarak bağlayıcı çizelge üretir. FMM ile base schedule arasındaki fark o FMM'nin LMP'siyle uzlaşır.
2. **RTD (Real-Time Dispatch).** 5 dakikalık talimattır. RTD ile FMM arasındaki fark o RTD'nin LMP'siyle uzlaşır.
3. **Sayaç.** Sayaç ile RTD talimatı arasındaki fark UIE (Uninstructed Imbalance Energy) olur. Bu da RTD'nin LMP'siyle uzlaşır.

İlk ikisi IIE'dir (Instructed Imbalance Energy, talimatlı dengesizlik). Hepsi aynı fikirdir: bir önceki pozisyonu, o koşunun fiyatıyla düzelt. Çarpan yoktur. BPA'ya göre bu üç charge code (uzlaştırma ekstresindeki kalem numarası) EIM uzlaştırma dolarlarının yaklaşık %70-80'ini taşır.

Yük ve katılımcı olmayan üretim bu katmanlardan geçmez. BPA'ya göre yük saatlik LAP (load aggregation point, yükün toplu fiyat noktası) fiyatıyla, katılımcı olmayan üretim ise pNode'unda uzlaşır.

EDAM, WEIM'in day-ahead uzantısıdır. 2026-05-01'de PacifiCorp ile, 2026-10-01'de PGE ile devreye girdi. Bu tarihler basın ve arama özetlerinden gelir. EDAM bölgelerinde bir day-ahead katmanı eklenir. Onun uzlaştırma metni okunamadı, bu yüzden ders onu hesaplamaz.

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

Piyasalar şöyle ayrışır. Tablo gerçek zaman içindir. Day-ahead ilk beş piyasada saatliktir, CAISO ve ERCOT için doğrulanmadı.

| Piyasa | Üretici | Gerçek zamanda yük | Kaynak |
|---|---|---|---|
| PJM | 5 dakika. Saatlik sayaç telemetri ya da state estimator ile şekillenir. İkisi %20'den ve 10 MWh'ten fazla ayrışırsa saat düz dağılır | Saatlik MWh, 5 dakikalık fiyatlara düz dağılır | M28 §1A.1. Kurallar Rev. 79 ile girdi, 2018-04-01 |
| MISO | 5 dakika. `RES_LP_VOL`, sayaca göre ayarlanmış telemetri hacmidir | Saatlik hacim çarpı saatlik `RT_LMP_EN` | MS-OP-029 r59 D.1, D.25 |
| SPP | 5 dakika. Sıra: 5 dakikalık sayaç, profillenmiş saatlik sayaç, state estimator | Aynı 5 dakikalık miktar | Guide 3.1 §2.7.1 |
| NYISO | RTD aralığı, süre saniyeden girer | Load Zone bazında RTD aralığı | MST §4.5.2-3 |
| ISO-NE | 5 dakika. Aynı %20 ve 10 MW testi | 5 dakikalık sayaçlı Load Asset'te 5 dakika. Saatlik sayaçlıda düz dağılım | MR1 III.3.2.1.1 |
| ERCOT | 15 dakika | Doğrulanmadı | IMM 2025, PDF s. 27 |
| CAISO | BPA'ya göre FMM $q/4$, RTD $q/12$ | Doğrulanmadı. BPA'ya göre EIM yükü saatlik LAP | BPA 2018, s. 95-96 |

Süre terimi tarife dilinde şöyle görünür. İşaretler de farklıdır.

| Piyasa | Yazım | İşaret |
|---|---|---|
| MISO | `RT_ASM_NXE_CPN` $=\sum_i[(NXE_i+SCHD\_OFFSET\_VOL)\,RT\_LMP\_EN\_INT/12](-1)+\dots$ | Bedel pozitif, arz negatif |
| SPP | `#RtEnergy5minAmt` $=RtLmp5minPrc\times[\dots]/12$ | Bedel pozitif, ödeme negatif |
| NYISO | $(\min(AE_{iu},RTS_{iu})-DAS_{hu})\times LBMP^{RT}_{iu}\times S_i/3600$. LBMP negatifse ya da reserve pickup'ta $\min$ yerine $AE_{iu}$ | Alacak pozitif |

NYISO'daki $\min$ fazla üretimin ödemesini sınırlar. Ayrıntısı "Talimata uymamanın bedeli" dersindedir.

### ERCOT: yapı, denklem değil

Tam denklem Nodal Protocols §6.6'dadır. Bu metin okunamadı, bu yüzden ders ERCOT için formül vermez. Doğrulanan yapı şudur:

- Settlement Point Price, SCED LMP'lerinden 15 dakikada bir üretilir ve \$/MWh'tir.
- Fiyat Resource Node, Load Zone ve Trading Hub için yayımlanır.
- Eğitim sunumlarının özetlerine göre Load Zone'da enerji ağırlıklı bir fiyatla (`RTSPPEW`) ikinci bir terim vardır. Bu yüzden "MWh çarpı 15 dakikalık fiyat" genel kural değildir.
- Gerçek zaman yan hizmet uzlaştırması da ürün bazında ve 15 dakikalık aralıkta tasarlandı. Bu bilgi de ikincildir.

::: dikkat
**Bu sayılar ERCOT denklemi değildir.** Örnektir. Süre ağırlıklı ortalama ve eşit süre birer varsayımdır. Yalnız 15 dakikalık tek fiyatın neyi kaybettiğini gösterir.

Üç SCED fiyatı \$25, \$40 ve \$310 olsun, ortalama **\$125.00** eder. Düz 10 MWh \$1,250.00 alır ve her beş dakikayı kendi fiyatıyla ödemek de aynı sonucu verir. Aynı 10 MWh 0, 3, 7 MWh olarak sıçramaya doğru üretilirse beş dakikalık değeri **\$2,290.00** olur, ödeme yine \$1,250.00 kalır. Fark \$1,040.00. Bu fark formüldeki $T\operatorname{cov}(q,\lambda)$ değeridir: MW serisi 0, 36, 84 ile kovaryans 4,160.00, çarpı 0.25 saat.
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
| $q^{BS}$ | Base schedule | MW | BPA 2018, s. 95-96 |
| $q^{FMM}$ | 15 dakikalık piyasa çizelgesi | MW | BPA 2018, s. 95-96 |
| $q^{RTD}_i$ | 5 dakikalık dispatch | MW | BPA 2018, s. 95-96 |
| $q^{meter}_i$ | Sayaç üretimi | MW | BPA 2018, s. 95-96 |
| $\lambda^{FMM}$, $\lambda^{RTD}_i$ | O koşunun LMP'si | \$/MWh | BPA 2018, s. 95-96 |
| 4 ve 12 | MW'ı MWh'e çevirir: saatte 4 ve 12 aralık | 1/saat | BPA 2018, s. 95-96 |
| $IIE^{FMM}$ | CC 64600 | \$ | BPA 2018, s. 75; BPA Mayıs 2022, s. 39 |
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

CC 6046 sınırı, $L$ müşteri büyüklüğü (MW) olmak üzere:

$$Limit=\max(0.05\,L,\ 2\ \text{MW})$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Meter_h$, $BS_h$ | Saatlik sayaç ve base schedule | MWh | BPA yük dosyası, 2022 |
| $\lambda^{LAP}_h$ | `HourlyRTMLAPPrice` | \$/MWh | BPA yük dosyası, 2022 |
| $Amount_h$ | CC 64750 üzerinden müşteri payı | \$ | BPA yük dosyası, 2022 |
| $Limit$ | Günlük ortalama mutlak UIE sınırı | MW | BPA Mayıs 2022, s. 31 |

CC 6045 ve CC 6046 BPA'nın müşteri anlatımından gelir. Balancing Test, base schedule ve interchange toplamını saatlik talep tahminiyle karşılaştırır. BA testi geçemezse ve müşteri buna katkı yaptıysa CC 6045 bedeli gelir. BA geçer ve müşterinin günlük ortalama mutlak UIE'si sınırın altındaysa CC 6046 alacağı gelir. Slayt %5'in tabanını söylemez. $L$ için çizelge ya da sayaç okuması bir yorumdur.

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

1. PJM testi: sayaç 100 MWh, telemetri 130 MWh. Fark 30 MWh. Bu, sayacın %30'u, telemetrinin %23.1'idir. İki eşik de aşıldı, saat düz dağılır.
2. Sayaç 30 MWh, telemetri 38 MWh. Fark 8 MWh. Yüzde eşiği aşıldı (%26.7 ya da %21.1), 10 MWh eşiği aşılmadı. Şekil kalır. Test "ve" ile çalışır.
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
3. CC 6046 sınırı: 20 MW müşteride 2.0 MW, 100 MW müşteride 5.0 MW, 400 MW müşteride 20.0 MW. Günlük ortalama mutlak UIE'si 4 MW olan 100 MW'lık müşteri sınırın altındadır.
:::

::: dikkat
**WEIM hesabının kaynağı CAISO tarifesi değildir.** CAISO sunucuları bu ağdan açılmadı. Formüller BPA'nın 2018 sunumundan, kodların 2022 tekrarından ve BPA'nın müşteri dosyalarından gelir. BPA katılımcıdır, kural koyucu değildir. Tarifede kural değişmiş olabilir.

**İşaret belgeye göre değişir.** BPA sunumunda pozitif alacaktır. BPA müşteri dosyasında negatif ödemedir. Bir tutarı karşılaştırmadan önce belgenin işaretini kontrol et.

**İlk ekstrede UIE sıfır görünebilir.** BPA'nın 2022 anlatımına göre sayaç T+7B'de (işlem gününden 7 iş günü sonra) gelmezse CAISO boş değeri Total Expected Energy ile doldurur. UIE az ya da sıfır çıkar, gerçek değer T+70B yeniden hesabında gelir. T+7B ekstresindeki küçük UIE, talimata uyulduğunu kanıtlamaz.

**"ABD her aralığı kendi fiyatıyla öder" cümlesi yarım doğrudur.** Beş piyasada üretici için doğrudur. PJM ve MISO yükü saatin ortalamasını öder. SPP ve NYISO yükü aralıkla uzlaşır. ISO-NE sayaca göre ayrılır.
:::

## Veride nerede görürsün

::: veri
| Sistem | Aralık fiyatı | Saatlik ya da üst fiyat | Alan ve not |
|---|---|---|---|
| PJM Data Miner 2 | `rt_fivemin_hrl_lmps` | `rt_hrl_lmps` | Düğüm `pnode_id`. Arşive geçiş 186 gün ve 731 gün |
| MISO | Haftalık `YYYYMMDD_5MIN_LMP.zip` | `YYYYMMDD_rt_lmp_final.csv` | Saatlik dosya `HE 1` - `HE 24` sütunlarıdır. Üreticinin `RT_LMP_EN_INT` değerini buradan kuramazsın |
| ISO-NE | `lmp_5min_YYYYMMDD_HH-HH.csv` | `lmp_rt_final_YYYYMMDD.csv` | `Locational Marginal Price` |
| ERCOT | `NP6-788-CD`, her SCED | `NP6-905-CD`, 15 dakika, `/np6-905-cd/spp_node_zone_hub` | `settlementPoint`, `deliveryInterval`, `settlementPointPrice`. Görünme süresi 5 ve 7 gün |
| ERCOT sayaç | `/np3-965-er/60_sced_smne_gen_res` | | 60 gün sonra, kaynak bazında 15 dakikalık Settlement Metered Net Energy, filtre `resourceCode` |
| CAISO FMM | OASIS `PRC_RTPD_LMP`, koşu `RTPD` | | `LMP_TYPE`: `LMP`, `MCE`, `MCC`, `MCL`, `MGHG` |
| CAISO RTD | OASIS `PRC_INTVL_LMP`, koşu `RTM` | | Aynı. Düzeltmeler ayrı raporda: `PRC_CORR_GRP` |
| WEIM ekstresi | CC 64600, 64700, 64750 | | Katılımcıya özeldir, açık veri değildir |

**Erişim, 2026-11-01.** ERCOT 403 döndü, CAISO sunucuları DNS'te çözülmedi, PJM API de açılmadı. Yukarıdaki ERCOT ve CAISO alanları API belgesi ve gridstatus kodundan gelir, canlı satırla test edilmedi.

WEIM tutarını yeniden kurmak için iki seri gerekir: FMM ve RTD. Her koşu ileri dönük advisory aralıklar da yayımlar. FMM'de 4-7, RTD'de 9-13 aralık. Saklanmış bir advisory değer, bağlayıcı fiyat değildir.
:::
