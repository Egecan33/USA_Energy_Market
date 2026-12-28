---
id: iki-asamali-uzlasma
track: uzlasma
title: "İki aşamalı uzlaştırma: üretici ve yük"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [iki-uzlastirma]
sources:
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1 (beş dakikalık uzlaştırma, PDF s. 15-18), §3.4 (kayıp düzeltmesi, PDF s. 24), §3.8 (enerji, PDF s. 27-29), §5.2.6 (LOC), §5.3.2.2-5 (sapma, PDF s. 67-71), §5.3.6, §8.2.1 (tıkanıklık, PDF s. 92-95)"
    date: "2026-12-01"
  - title: "PJM Manual 29: Billing, Rev. 32"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "§2.2 (fatura kalemleri)"
    date: "2025-05-21"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.1.5 (RT sapmaları LPC fiyatıyla uzlaşır, PDF s. 21)"
    date: "2026-12-01"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf"
    section: "Table 4-6 (PDF s. 13, aylık LOC kredileri), Table 4-13 (PDF s. 16, Ocak-Haziran 2026 ortalama oranlar), Table 4-14 (PDF s. 17, kim hangi oranı öder), s. 6 (following-dispatch kuralı)"
    date: "2026 Q2"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec4.pdf"
    section: "PDF s. 18 (Ocak-Eylül 2026 oranları)"
    date: "2026 Q3"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf"
    section: "PDF s. 27 (dispatch ve pricing LMP farkı, Ocak-Eylül 2026)"
    date: "2026 Q3"
  - title: "MISO MS-OP-029 r61, BPM-005 r29 paketi"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "B.1.4, D.1, D.25 (DA_ASSET_EN, RT_ASSET_EN, RT_ASM_NXE, RT_ASM_EXE), PDF s. 185, 190, 193, 349-354"
    date: "2026-11-11"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§9.1.5.1 (RT_LMP_EN, zaman ağırlıklı ortalama)"
    date: "2026-09-30"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.1 (RtEnergy5minAmt, PDF s. 295), s. 292 (sayaç profili)"
    date: "2026-09-17"
  - title: "NYISO Market Services Tariff, §4.5 (yürürlük 2025-10-31)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§4.5.2.1.1-2 (üretici ödemesi), §4.5.3.1 (müşteri ücreti)"
    date: "2025-10-31"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.3.2.1, (d), (g); III.3.2.1.1 (sayaç değeri)"
    date: "2026-11-01"
  - title: "ISO-NE Internal Market Monitor, Market Primer"
    url: "https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf"
    section: "PDF s. 35-36 (100 MWh ve 125 MWh örneği)"
  - title: "FERC Order 825, 81 FR 42882"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma ve dispatch aralığını eşitleme kuralı"
    date: "2016-06-30"
  - title: "ERCOT Nodal Protocols, Section 4: Day-Ahead Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "§4.6.2.1-2, s. 4-96 ile 4-98 (saatlik day-ahead enerji)"
    date: "2026-12-01"
  - title: "ERCOT Nodal Protocols, Section 6: Adjustment Period and Real-Time Operations"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "§6.6.3.1, bölüm s. 6-167'den başlar (üretici); §6.6.3.2, s. 6-182 (yük). Sayfalar dosyanın içindekiler listesindendir"
    date: "2026-12-01"
  - title: "BPA EIM 101 Workshop (ikincil kaynak, CAISO tarifesi değil)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "PDF s. 95-96 (FMM, RTD ve uninstructed katmanları)"
    date: "2018-09-13"
  - title: "PJM Data Miner API Guide, Version 15"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "da_hrl_lmps (s. 17), prelim_or_rates (s. 39), rt_fivemin_hrl_lmps, rt_hrl_lmps (s. 41-42), row_is_current"
    date: "2026-02-10"
  - title: "gridstatus istemci kaynak kodu (SPP alan adları, ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus"
    section: "SPP LMP sorguları"
quiz:
  - q: "Santral day-ahead'de 200 MW'ı 40 $/MWh'tan sattı. Saat boyunca sabit 190 MW üretti. On iki aralığın hepsinde RT LMP 70 $/MWh. Sapma payını dışarıda bırakırsan saatlik net enerji geliri kaçtır?"
    choices: ["$7,600", "$7,300", "$8,000", "$13,300"]
    answer: 1
    why: "DA kredisi 200 × 40 = $8,000. Dengeleme (190 - 200) × 70 = -$700. Net $7,300. Santral üretmediği 10 MWh'ı 40'tan satmıştı, 70'ten geri alır. $7,600 cevabı 190 MWh'ı DA fiyatıyla öder, yani RT'yi yok sayar. $13,300 cevabı üretimi RT fiyatıyla öder ve DA pozisyonunu unutur."
  - q: "PJM'de bir LSE'nin InSchedule yükü 505 MWh, kayıp faktörü φ = 0.01. Day-ahead'de 480 MWh'ı 45 $/MWh'tan aldı. Saatin ortalama RT bölge fiyatı 55 $/MWh. Saatlik enerji faturası kaçtır?"
    choices: ["$22,975.00", "$22,697.25", "$27,497.25"]
    answer: 1
    why: "RT yükü 0.99 × 505 = 499.95 MWh. DA 480 × 45 = $21,600. Dengeleme 19.95 × 55 = $1,097.25. Toplam $22,697.25. $22,975.00 cevabı φ düzeltmesini atlar. LMP kayıp bileşenini zaten taşıdığı için bu, kaybı iki kez saymak olur. $27,497.25 ise DA hedge'i yokmuş gibi bütün yükü RT'den öder."
  - q: "Dispatch edilemeyen bir ünite 200 MW day-ahead programına göre ölçülüyor. Durum A: 8 aralık boyunca 12 MW eksik, kalan 4 aralık tam. Durum B: 12 aralığın hepsinde 10 MW eksik. PJM sapma payına giren MWh kaçtır?"
    choices: ["A 8, B 0", "A 8, B 10", "A 0, B 10"]
    answer: 0
    why: "Yüzde 5 testi aralık bazındadır ve eşik dahil değildir. A'da 12/200 = %6 geçer, saatlik toplam 8 × 12 / 12 = 8 MWh, 5 MWh kapısını da geçer. B'de 10/200 tam %5'tir, geçmez, bütün aralıklar sıfırlanır. Toplamda daha az eksik üreten A öder, daha çok eksik üreten B ödemez. Bu bir uçurum kuralıdır."
  - q: "Santral 100 MW sattı. İlk 6 aralıkta 100 MW üretti ve RT LMP 30 $/MWh idi. Son 6 aralıkta 80 MW üretti ve RT LMP 90 $/MWh idi. PJM'de balancing tutarı kaçtır?"
    choices: ["-$600", "-$900", "-$1,200"]
    answer: 1
    why: "Üretici aralık aralık uzlaşır: 6 × (-20) × 90 / 12 = -$900. -$600 cevabı saatlik ortalamaları çarpar: (90 - 100) × 60. Santral eksiğini pahalı aralıklarda verdiği için ortalama hesap $300 eksik kalır. Fark, üretim ile fiyatın kovaryansıdır. PJM yükünde bu fark oluşmaz, çünkü yük saatlik MWh ile bütün aralıklara düz dağıtılır."
  - q: "Santral 100 MW'ı 60 $/MWh'tan sattı, sonra arıza yaptı ve hiç üretmedi. RT LMP bütün saat 200 $/MWh. Sapma payı hariç net gelir kaçtır ve bu tutarın fiziksel ve hedge parçaları nedir?"
    choices: ["$0: üretim yoksa ödeme de yoktur", "$6,000: DA ödemesi kesindir", "-$14,000: fiziksel $0, hedge -$14,000"]
    answer: 2
    why: "DA kredisi $6,000, dengeleme (0 - 100) × 200 = -$20,000, net -$14,000. Parçalara ayırınca fiziksel kısım 0 × 200 = $0, hedge kısmı 100 × (60 - 200) = -$14,000. DA satışı fiziksel üretimden bağımsız bir finansal yükümlülüktür. Arıza açık pozisyon yaratır ve açık RT fiyatından kapanır."
---

ABD'nin organize elektrik piyasalarında aynı saat iki kez fiyatlanır. Day-ahead market (gün öncesi piyasa, DA) bir gün önce saatlik bir pozisyon kilitler. Real-time market (gerçek zamanlı piyasa, RT) yalnız o pozisyondan sapan miktarı kapatır. Bu düzene two-settlement (iki aşamalı uzlaştırma) denir. PJM, MISO, SPP, NYISO ve ISO-NE aynı iki satırı kullanır: DA miktarı çarpı DA fiyatı, artı gerçekleşen eksi DA miktarı çarpı RT fiyatı. İki fiyat da LMP'dir (locational marginal price, baranın marjinal fiyatı). Ayrı bir dengesizlik fiyatı yoktur. 100 MW satıp 94.6 MWh üreten santral, 100 MWh için DA parasını alır ve eksik 5.4 MWh'ı RT fiyatından geri alır. Bir üreticinin geliri, bir LSE'nin (load-serving entity, son kullanıcıya enerji sağlayan tedarikçi) faturası ve bir hedge'in sonucu bu hesabın üstüne kurulur. Bu ders hesabı on iki beş dakikalık aralıkta kurar, PJM'in sapma payını ekler ve ISO'lar (bağımsız sistem ve piyasa işletmecileri) arasındaki farkları gösterir.

## Nasıl çalışır

**Day-ahead pozisyonu finansal bir bağdır.** Katılımcı teklif verir, ISO piyasayı temizler, her saat için bir miktar ve bir LMP çıkar. Para bu miktar üzerinden akar. Santral ertesi gün çalışmasa bile DA satışı geçerlidir.

**Real-time yalnız farkı fiyatlar.** ISO-NE piyasa izleme biriminin örneği kısadır: 100 MWh'ı \$50'dan alan alıcı \$5,000 öder. 125 MWh çekerse fazladan 25 MWh'ı \$48'den öder, yani \$1,200. Toplam \$6,200 olur. İlk 100 MWh, RT fiyatı ne olursa olsun \$50'da kalır.

**RT ayrı bir dengeleme adımı değildir, ikinci piyasadır.** Sapma, ISO'nun o aralıkta herkese uyguladığı fiyatla kapanır. Eksik ve fazla için aynı fiyat geçerlidir. Bu yüzden sapma yönüne göre kazandırabilir de kaybettirebilir de.

**Hesap, iki parçaya ayrılan bir özdeşliktir.** İki satırı toplayınca şu kalır: fiziksel olarak üretilen MWh'ın RT değeri, artı DA pozisyonu çarpı DA ile RT arasındaki fark. Birinci parça ünitenin gerçekte kazandığıdır. İkinci parça saf finansal hedge'dir. Varlığı olmayan bir virtual trader yalnız ikinci parçayı taşır.

**Sapma kelimesi iki ayrı şeyi anlatır.** Dengeleme satırındaki sapma, gerçekleşenin DA pozisyonundan farkıdır ve her ISO'da vardır. Uplift satırındaki sapma başka bir ölçüdür. PJM, devreye aldığı ünitelerin zararını make-whole ödemesiyle kapatır. Bu ödeme uplift'in bir parçasıdır ve Balancing Operating Reserve (BOR) adını taşır. PJM bu paranın bir bölümünü sapanlardan toplar. Üreticide ölçü, dispatch'e uymayan ünitenin referans MW'ından sapmasıdır. Ayrı bir ceza kalemi yoktur, sapan MWh bu havuzun dağıtımına girer.

**Saatlik ve beş dakikalık taraflar karşılaşır.** DA saatliktir. FERC Order 825 (2016), FERC'e bağlı ISO'lardan RT enerjiyi dispatch ettikleri aralıkta uzlaştırmalarını istedi. PJM bu kuralı Manual 28'e 78. ve 79. revizyonlarla işledi, ikisi de 2018-04-01'de yürürlüğe girdi. Bu yüzden PJM DA miktarını saatin on iki aralığına düz dağıtır. Üretici her aralığın kendi fiyatıyla uzlaşır. PJM yükü saatlik MWh ile girer ve bu değer her aralığa eşit dağıtılır. Sonuçta yük saatin basit ortalama fiyatını öder.

**Yükten önce kayıp çıkar.** LMP içinde bir kayıp bileşeni var. Kayıp dahil yükü bu fiyatla çarpmak kaybı iki kez saydırır. PJM bu yüzden InSchedule (yük sorumluluğu sistemi) değerini bir kayıp faktörüyle indirir ve hesabı indirilmiş MWh üzerinden yapar. Manual 28 §3.4 gerekçeyi açıkça yazar.

**Fatura burada bitmez.** LSE'nin faturasından FTR (financial transmission right, tıkanıklık farkına yazılan finansal hak) kredileri ve kayıp kredileri düşer, uplift eklenir. Bu hesaplar "Artan para nereye gider" ve "Uplift neden var" derslerindedir.

## Hesap

::: formul
$$\text{Net}_{g,h}=q^{DA}_{g,h}\,\lambda^{DA}_{g,h}+\sum_{i=1}^{12}\bigl(q^{RT}_{g,i}-q^{DA}_{g,h}\bigr)\,\lambda^{RT}_{g,i}\,\frac{1}{12}$$

$$\lambda=\pi^{E}+\pi^{C}+\pi^{L}$$

$$\text{Cost}_{L,h}=D^{DA}_{h}\,\lambda^{DA}_{z,h}+\sum_{i=1}^{12}\bigl(D^{RT}_{h}-D^{DA}_{h}\bigr)\,\lambda^{RT}_{z,i}\,\frac{1}{12},\qquad D^{RT}_{h}=(1-\phi_{EDC,h})\,Q^{InSchedule}_{h}$$

$$\text{Net}_{g,h}=\underbrace{\sum_{i=1}^{12}q^{RT}_{g,i}\,\lambda^{RT}_{g,i}\,\frac{1}{12}}_{\text{fiziksel}}+\underbrace{q^{DA}_{g,h}\bigl(\lambda^{DA}_{g,h}-\bar\lambda^{RT}_{g,h}\bigr)}_{\text{hedge}},\qquad \bar\lambda^{RT}_{g,h}=\frac{1}{12}\sum_{i=1}^{12}\lambda^{RT}_{g,i}$$

$$\text{Balancing Spot Market Energy Charge}_i=\frac{(W^{RT}_i-W^{DA}_i)\,\pi^{E,RT}_i}{12}-\frac{(I^{RT}_i-I^{DA}_i)\,\pi^{E,RT}_i}{12}$$

$$\text{Dev}_i=\begin{cases}\lvert MW^{RT}_i-MW^{ref}_i\rvert&\text{off-dispatch ve }\dfrac{\lvert MW^{RT}_i-MW^{ref}_i\rvert}{MW^{ref}_i}>\%5\\[4pt]0&\text{aksi halde}\end{cases}$$

$$\text{Dev}_h=\frac{1}{12}\sum_{i=1}^{12}\text{Dev}_i,\qquad \text{Pay}_h=\begin{cases}\text{Dev}_h\,\rho&\text{Dev}_h\ge 5\text{ MWh}\\[4pt]0&\text{aksi halde}\end{cases}$$

$$\rho=r^{RTO}_{dev}+r^{reg}_{dev}+r_{LOC}$$
:::

İlk iki satır üreticiyi, üçüncü satır yükü verir. Dördüncü satır aynı üretici hesabını iki parçaya ayırır. Beşinci satır PJM'in resmî yazımıdır: bir ücret olarak yazar, çekişten (withdrawal) enjeksiyonu (injection) düşer ve tıkanıklıkla kayıp için aynı satırı tekrarlar. Son üç satır yalnız PJM içindir ve dengeleme hesabına değil uplift tarafına aittir.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $q^{DA}_{g,h}$ | Üreticinin $h$ saatinde DA'da temizlenen miktarı, on iki aralığa düz dağıtılır | MWh, aralıkta MW olarak okunur | PJM M28 §1A.1 |
| $q^{RT}_{g,i}$ | $i$ aralığındaki ortalama MW (Revenue Data for Settlements) | MW | PJM M28 §1A.1 |
| $\lambda^{DA}_{g,h}$ | Üretici barasında saatlik DA LMP | \$/MWh | PJM M28 §3.8 |
| $\lambda^{RT}_{g,i}$ | Üretici barasında beş dakikalık RT LMP | \$/MWh | PJM M28 §3.8, §8.2.1 |
| $\frac{1}{12}$ | Aralık başına saat. MW × \$/MWh çarpımını dolara çevirir | saat | PJM M28 §3.8 |
| $\pi^{E},\pi^{C},\pi^{L}$ | Sistem enerjisi, tıkanıklık ve kayıp bileşenleri | \$/MWh | PJM M28 §3.8, §8.2.1 |
| $D^{DA}_{h}$ | Temizlenen talep ve decrement teklifleri | MWh | PJM M28 §3.8 |
| $D^{RT}_{h}$ | Kayıptan arındırılmış RT yükü | MWh | PJM M28 §3.4 |
| $\phi_{EDC,h}$ | Dağıtım şirketinin (electric distribution company) saatlik kayıp faktörü: toplam iletim kaybı bölü kayıp dahil toplam yük | boyutsuz | PJM M28 §3.4 |
| $Q^{InSchedule}_{h}$ | InSchedule sisteminden gelen, kayıp dahil yük sorumluluğu | MWh | PJM M28 §3.4 |
| $\lambda_{z}$ | Yük toplulaştırma noktası veya bölge LMP'si | \$/MWh | PJM M28 §3.8 |
| $W, I$ | Çekiş ve enjeksiyon | MW | PJM M28 §3.8 |
| $MW^{ref}_i$ | Referans. Dispatch'ten %10'dan fazla saparsa ramp sınırlı desired MW, %20'den fazla saparsa dispatch LMP desired MW. Ünite düştüyse, çalışmadıysa veya iki piyasada da dispatch edilemiyorsa DA programı. DA'da dispatch edilebilir, RT'de Fixed Gen ise dispatch LMP desired MW | MW | PJM M28 §5.3.2.3 |
| $\text{Dev}_h$ | Saatlik değerlendirilen sapma | MWh | PJM M28 §5.3.2.3 |
| $r^{RTO}_{dev}, r^{reg}_{dev}$ | RTO ve bölge (East veya West) deviation oranları. Oran = günün kredisi / günün toplam sapması | \$/MWh | PJM M28 §5.3.2.2, Table 4-13 |
| $r_{LOC}$ | Lost opportunity cost oranı | \$/MWh | Table 4-13, Table 4-14 |

Kurallar PJM Manual 28 Rev. 105 metninden alındı (yürürlük 2026-12-01). FERC, PJM'in uplift uygunluğu için following-dispatch taramasını 2025-12-05'te onayladı. Uygulama 2027 ilk yarısında bekleniyor, yani bu bölümdeki uplift kuralları değişebilir.

Oranlar için bir not. Ocak-Haziran 2026 ortalamaları RTO deviation 1.288, East deviation 0.958, West deviation 0.034 ve LOC 0.875 \$/MWh idi. Canceled resources oranı 0.000 kaldı. Doğu'da $\rho=$ 3.121, Batı'da 2.197 \$/MWh eder. Aynı Doğu sepeti 2025'in ilk yarısında 0.817 \$/MWh idi, yani 3.8 katına çıktı. Ocak-Eylül 2026'da aynı üç ortalama 1.290, 0.971 ve 0.831 oldu, Doğu'da toplam 3.092. Bu sayılar günlük oranların ortalamasıdır. İlk yarının \$144.5 milyonluk LOC kredisinin \$91.0 milyonu yalnız Ocak 2026'dadır (Table 4-6). Sıradan bir gün büyük olasılıkla ortalamanın altındadır. Oran gün bittikten sonra belli olur, santral hesabı önceden bilemez. Kaynak için bir uyarı: izleme biriminin tablosu RTO deviation oranı için günlük en yüksek değeri 0.017 basar, yani kendi ortalamasının altında. Sayı, canceled resources satırının en yüksek değeriyle aynıdır, o sütunda bir kopyalama hatası gibi görünüyor; bu ders yalnız ortalamaları kullanır.

Piyasalar aynı parayı farklı satırlarda ve farklı işaretle yazar:

| ISO | Üretici RT satırı | Üretici satırının işareti | Yük RT satırı | Fark |
|---|---|---|---|---|
| PJM | Enerji, tıkanıklık, kayıp için üç ayrı satır | Ücret pozitif | Saatlik MWh, beş dakikalık fiyatlara düz | Üretici saatlik veya beş dakikalık sayaç verebilir. Saatlik sayaç telemetriyle şekillenir, iki değer %20'den ve 10 MWh'tan fazla ayrışırsa saat düz dağıtılır. ISO-NE'de aynı test var |
| MISO | `RT_ASM_NXE` ve `RT_ASM_EXE`. Yani `RT_ASSET_EN` içinde değil | Ücret pozitif, arz negatif | `RT_ASSET_EN_HR`: saatlik hacim × saatlik RT LMP | `RT_LMP_EN`, ex-post beş dakikalık LMP'lerin zaman ağırlıklı ortalamasıdır. Her Local Balancing Authority'de bir Residual Load sahibi açıklanamayan enerjiyi üstlenir. Fazla üretim Excessive Energy satırına gider |
| SPP | `#RtEnergy5minAmt` $=$ `RtLmp5minPrc` $\times[(\text{RtBillMtr}-\text{DaClrd})+(\text{RtToaBillMtr}-\text{DaToaClrd})-\sum_t\text{RtEnFin}]/12$ | Ücret pozitif, ödeme negatif | Aynı satır, beş dakikalık veya profillenmiş sayaç | Tek LMP satırı. İkili programlar tutarın içinde netleşir |
| NYISO | $\bigl(\min(AE_{iu},RTS_{iu})-DAS_{hu}\bigr)\times LBMP^{RT}_{iu}\times S_i/3600$ | Kredi pozitif | Müşteri ücreti: $(AEW_{icz}-DAS_{hcz})\,LBMP^{RT}_{iz}\,S_i/3600$, RTD aralığı, bölge bazında | Pozitif fiyatta ödeme RT programı artı Compensable Overgeneration ile sınırlıdır. Fiyat negatifse ya da large event reserve pickup veya maximum generation pickup sırasında $AE_{iu}$ kullanılır. $S_i$ aralığın saniyesidir, beş dakikada 300 |
| ISO-NE | Location-specific Real-Time Locational Adjusted Net Interchange Deviation × her LMP bileşeni | Üretim pozitif, yük negatif | Real-Time Load Obligation Deviation aynı satırda | Uzlaştırma aralığı beş dakika olarak tanımlıdır. Enerji, tıkanıklık ve kayıp üç ayrı ücrettir |
| ERCOT | `RTEIAMT` $=-[E\,\lambda^{meter}+RTSPP\,Q]$ | Ücret pozitif, ödeme negatif | `RTEIAMT` $=-[RTSPP\,Q-RTSPPEW\,L]$ | Day-ahead satırı saatliktir, aralık 15 dakikadır. $Q$, day-ahead ve trade alışları eksi satışlarıdır, MW bölü 4. $E$ ve $L$ sayaçtaki üretim ve yüktür, MWh. Sayaç fiyatı $\lambda^{meter}$ her SCED aralığının LMP'sini $\max(0.001,\ \sum\max(0,BP))\times s$ ile, yani MW cinsinden base point çarpı saniyeyle ağırlıklandırır. Bu yüzden sayaçtaki üretim `RTSPP` ile ödenmez. Self-schedule, settlement-only üretim ve depolama şarjı yazılmadı. Hesabı "Beş dakika, on beş dakika ve WEIM katmanları" dersinde |
| CAISO | Burada anlatılmıyor | | | Tarife açılamadı. Western EIM'in FMM, RTD ve uninstructed katmanları, BPA dosyalarının gösterdiği haliyle, "Beş dakika, on beş dakika ve WEIM katmanları" dersinde |

## Örnek

::: ornek
Sayılar örnek içindir, piyasa verisi değildir. Yalnız $\rho$ gerçek bir ortalamadır (PJM, Ocak-Haziran 2026, Doğu). Bütün aritmetik Python'da çalıştırıldı. Tablo geliri gösterir, yakıt maliyeti dahil değildir.

**Adım 1, DA kredisi.** Santral 100 MW'ı DA'da \$50.00'den sattı. Fiyatın bileşenleri enerji 46, tıkanıklık 3, kayıp 1. Kredi $100\times50=$ \$5,000.00.

**Adım 2, on iki aralık.** Santral fiyat yükselirken programın altına iniyor. Her satırda tutar $(q^{RT}_i-100)\times\lambda_i/12$.

| Aralık | $q^{RT}$, MW | Sapma, MW | Enerji | Tıkanıklık | Kayıp | RT LMP | Tutar, \$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 0 | 45 | 2 | 1 | 48 | 0.00 |
| 2 | 100 | 0 | 44 | 2 | 1 | 47 | 0.00 |
| 3 | 100 | 0 | 47 | 2 | 1 | 50 | 0.00 |
| 4 | 90 | -10 | 53 | 8 | 1 | 62 | -51.67 |
| 5 | 90 | -10 | 57 | 12 | 1 | 70 | -58.33 |
| 6 | 85 | -15 | 60 | 14 | 1 | 75 | -93.75 |
| 7 | 85 | -15 | 58 | 13 | 1 | 72 | -90.00 |
| 8 | 90 | -10 | 56 | 9 | 1 | 66 | -55.00 |
| 9 | 95 | -5 | 52 | 5 | 1 | 58 | -24.17 |
| 10 | 100 | 0 | 48 | 3 | 1 | 52 | 0.00 |
| 11 | 100 | 0 | 47 | 2 | 1 | 50 | 0.00 |
| 12 | 100 | 0 | 46 | 2 | 1 | 49 | 0.00 |
| **Ortalama veya toplam** | **94.583** | **-5.417** | | | | **58.25** | **-372.92** |

**Adım 3, üç bileşen.** Aynı formülü her bileşene ayrı uygula. Enerji -\$307.50, tıkanıklık -\$60.00, kayıp -\$5.42. Toplam yine -\$372.92. Üç parçalı yazım toplamı değiştirmez.

**Adım 4, net.** $5{,}000.00-372.92=$ **\$4,627.08**. Santral 94.583 MWh için ölçülen MWh başına \$48.92 kazandı. DA fiyatı \$50.00 idi.

**Adım 5, özdeşlikle kontrol.** Fiziksel parça $\sum q^{RT}_i\lambda_i/12=$ \$5,452.08. Bu, MWh başına \$57.64 eder. Hedge parçası $100\times(50-58.25)=$ -\$825.00. Toplam \$4,627.08. Aynı sayı çıktı. Santral fiziksel olarak iyi bir saat geçirdi, ama RT fiyatının altında sattığı DA pozisyonu \$825 kaybettirdi.

**Adım 6, her tarifenin kendi işareti.** Aynı para, iki farklı işaretle yazılır:

| ISO | RT tutarı | Okunuşu |
|---|---:|---|
| MISO, SPP, PJM | +372.92 | Ücret pozitif, santral öder |
| NYISO, ISO-NE | -372.92 | Kredi pozitif, negatif kredi santrale ücret demektir |

MISO ve SPP'de DA tutarı da -5,000.00 görünür, çünkü arz negatiftir ve negatif ücret ödeme demektir.

**Adım 7, LSE.** InSchedule yükü 1,060 MWh, $\phi=0.02$.

1. RT yükü: $0.98\times1{,}060=$ 1,038.80 MWh. Düzeltme 21.20 MWh'ı çıkardı.
2. DA: 1,000 MWh, bölge fiyatı \$52.00, tutar \$52,000.00.
3. Dengeleme: Bölge RT fiyatı her aralıkta üstteki RT LMP'den \$2 yüksek, ortalaması \$60.25. $(1{,}038.80-1{,}000)$ MW sabit olduğu için toplam $38.80\times60.25=$ \$2,337.70.
4. Toplam **\$54,337.70**, MWh başına \$52.31. RT ortalaması \$60.25 idi. Yükün %96.26'sı DA'da hedge edilmişti.
5. Kontrol: bütün yük RT'den alınsa \$62,587.70 tutardı. Hedge kazancı $1{,}000\times(60.25-52)=$ \$8,250.00. Sonuç yine \$54,337.70.

Kayıp düzeltmesi atlansaydı dengeleme \$3,615.00 çıkardı, yani \$1,277.30 fazla.

**Adım 8, aynı saatte üretici ve yük.** Üretici barası DA 40, yük barası DA 60. Üretici 100 MW sattı. Yük 300 MW aldı. Saat içinde iki bara ayrı fiyat alıyor: üretici barasının ortalaması \$49.17, yük barasınınki \$74.00. Üretici üretimi 100 MW'tan 90 MW'a kadar iniyor, yükün sayacı ortalama 308.667 MW.

| Taraf | DA, \$ | Dengeleme, \$ | Net, \$ |
|---|---:|---:|---:|
| Üretici, kredi | 4,000.00 | -306.42 | 3,693.58 |
| Yük, ücret | 18,000.00 | 641.33 | 18,641.33 |

Yükün dengelemesi $(308.6667-300)\times74=$ \$641.33 eder. Alttaki uyarı neden bu sayının doğru olduğunu anlatıyor.

**Adım 9, tam bir sapma hesabı (PJM).** Ayrı bir örnek. Santral dispatch edilemiyor, bu yüzden referansı DA programıdır. 100 MW'ı \$60.27'den sattı, yani DA kredisi \$6,027.00. RT LMP bütün saat aynı. $\rho=1.288+0.958+0.875=$ 3.121 \$/MWh.

Ana durum: 70 MW üretti, RT LMP \$68.31. Sapma -30 MWh. $30/100=\%30$ ve 30 MWh, iki test de geçilir. Dengeleme $-30\times68.31=$ -\$2,049.30. Sapma payı $30\times3.121=$ -\$93.63. Net **\$3,884.07**.

| Durum | RT LMP | Dengeleme, \$ | Değerlendirilen MWh | Sapma payı, \$ | Net, \$ | Gerçekleşeni DA'da satsaydı, \$ | Fark, \$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 70 MW, RT yüksek | 68.31 | -2,049.30 | 30 | -93.63 | 3,884.07 | 4,218.90 | -334.83 |
| 70 MW, RT düşük | 50.23 | -1,506.90 | 30 | -93.63 | 4,426.47 | 4,218.90 | +207.57 |
| 130 MW, RT yüksek | 68.31 | +2,049.30 | 30 | -93.63 | 7,982.67 | 7,835.10 | +147.57 |
| 130 MW, RT düşük | 50.23 | +1,506.90 | 30 | -93.63 | 7,440.27 | 7,835.10 | -394.83 |
| 97 MW, RT yüksek | 68.31 | -204.93 | 0 | 0.00 | 5,822.07 | 5,846.19 | -24.12 |

Son sütun önemli. Fiyat sapmanın yönüne ters gittiğinde santral sapma payını ödedikten sonra bile DA fiyatını geçti. Eksik üreten santral, \$60.27'den sattığını \$50.23'ten geri aldı. RT fiyatında bir ceza payı yoktur. Sapmanın ek maliyeti yalnız $\rho$'dur ve burada RT fiyatının %4.57'si kadardır. Sessiz bir günde sıfır olabilir. Batı'da aynı 30 MWh \$65.91 öderdi, 2025'in ilk yarısındaki Doğu ortalamasıyla \$24.51.

**Adım 10, eşikler uçurumdur.** Dispatch edilemeyen ünite, 100 MW DA programı.

| Saatin şekli | Saatlik sapma, MWh | Değerlendirilen, MWh | Pay, \$ |
|---|---:|---:|---:|
| Sabit 5 MW eksik | 0.000 (%5 aşılmıyor) | 0.000 | 0.00 |
| Sabit 6 MW eksik | 6.000 | 6.000 | 18.73 |
| 5 aralık 10 MW eksik | 4.167 | 0.000 | 0.00 |
| 6 aralık 10 MW eksik | 5.000 | 5.000 | 15.61 |
| Bütün saat 30 MW eksik | 30.000 | 30.000 | 93.63 |

Bir MW daha hata, altı MWh'lık bir hesap tabanı açar. Bir aralık daha hata, beş MWh'lık taban açar. Test bir kez geçilince sapmanın tamamı sayılır, yalnız aşan kısım değil.

Adım 2'deki santrale dönelim ve onun da dispatch edilemediğini varsayalım. Dokuzuncu aralıktaki 5 MW, %5'i aşmadığı için sıfırlanır. Kalan toplam 60 MW, saatlik 5.000 MWh eder, kapıyı tam geçer. Pay \$15.61 olur. Saatlik ortalama sapmayla, yani 5.417 MWh ile hesaplasaydın \$16.91 çıkardı.
:::

::: dikkat
**Saatlik ortalamayla üretici hesabı yapma.** Adım 2'de ortalama sapma çarpı ortalama fiyat $-5.417\times58.25=$ -\$315.52 verir. Doğru tutar -\$372.92'dir. Aradaki -\$57.40, üretim ile fiyatın kovaryansıdır. Santral eksiğini pahalı aralıklarda verdiği için beş dakikalık hesap daha çok alır.

**PJM yükünü beş dakikalık MW ile hesaplama.** Adım 8'de on iki farklı yük değerini on iki fiyatla çarpmak \$697.92 verir ve \$56.58 fazladır. PJM kuralı açıktır: yükün her aralıktaki değeri saatlik MWh değerine eşittir. Yük ağırlıklı fiyat 74.18 aritmetik olarak doğrudur, ama PJM yükünün ödediği fiyat değildir, o fiyat basit ortalama 74.00'tür. MISO yükü de saatlik fiyatla uzlaşır. SPP ve NYISO yükü ise aralık bazındadır. ISO-NE'de beş dakikalık sayacı olan Load Asset kendi beş dakikalık değerleriyle uzlaşır. PJM ve MISO'da saatlik RT fiyatı üretici için referanstır, ama yük için ödenen fiyattır.

**DA'dan sapmak dispatch'ten sapmak değildir.** PJM 30 MW aşağı dispatch ederse santral dengelemeyi yine öder, çünkü DA pozisyonundan uzaklaştı. Ama talimata uyduğu için sapma payı doğmaz. Üstelik PJM'in bir iletim kısıtı ya da başka bir güvenilirlik nedeniyle düşürdüğü kaynak lost opportunity cost kredisi alabilir (M28 §5.2.6). Dispatch edilebilir bir ünite için bir de ön kapı vardır: dispatch'e uymuyor sayılması için sapmanın %10'u geçmesi gerekir. 100 MW'lık programda 6 MW kaçıran böyle bir ünite hiç değerlendirilmez. Yukarıdaki %5 testi daha çok programa göre ölçülen üniteleri vurur.

**Yükün sapması da para eder.** Adım 7'deki 38.80 MWh, çekiş sapması (withdrawal deviation) olarak aynı havuza girer. Bu hesap zone, hub ve interface başına ayrı yapılır, aynı bölgedeki uzun ve kısa pozisyonlar netleşir. Formülde üreticideki %5 ve 5 MWh eşikleri yer almaz. Table 4-14 yüke ve üretime aynı oranları uygular: RTO deviation, bölge deviation, LOC ve canceled resources. Doğu ortalamasıyla pay \$121.09 eder. Dispatch Differential LOC oranı (ortalama 0.002 \$/MWh) sepetin dışındadır, çünkü PJM onu sapmalara değil, real-time yük artı ihracata dağıtır (M28 §5.3.6).

**RT LMP hangi koşunun fiyatı?** PJM'de RT SCED (beş dakikalık dispatch) üretim hedefini verir, LPC (Locational Price Calculator) fiyatı hesaplar. Sapma LPC fiyatıyla uzlaşır. PJM izleme biriminin Ocak-Eylül 2026 için yük ağırlıklı ortalamaları pricing LMP için \$74.98, dispatch LMP için \$66.07, birimin kendi yuvarlamasıyla fark \$8.90. MISO'da uzlaşma Real-Time Ex-Post LMP iledir, ex-ante dosyası başka bir sayıdır.
:::

## Laboratuvar

"Eksik üretim, RT pahalı" ve "Eksik üretim, RT ucuz" hazır ayarlarını karşılaştır, "Küçük sapma, bant içinde" ile sapma payının sıfırlandığını gör, sonra "12 aralık, fiyat sıçraması" ayarında Adım 2'nin -372.92 tutarını aralık aralık izle.

{{lab:iki-uzlastirma}}

## Veride nerede görürsün

::: veri
Fiyatlar her ISO'da kamuya açıktır. Bir katılımcının uzlaştırma tutarı özeldir. Yukarıdaki hesabı dışarıdan yapmak için fiyatı alırsın, miktarı kendi pozisyonundan koyarsın.

| Sistem | Rapor veya feed | Alan |
|---|---|---|
| PJM Data Miner 2 (API anahtarı gerekir) | `da_hrl_lmps`, `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | `total_lmp_da`, `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da`, RT için `_rt` |
| PJM Market Settlements Reporting System (MSRS, katılımcıya özel) | Fatura kalemleri (M29 §2) | "Spot Market Energy (Day-ahead) charges", "Spot Market Energy (Balancing) charges", "Transmission Congestion (Day-ahead)" ve "(Balancing)", "Transmission Losses (Day-ahead)" ve "(Balancing)", "Operating Reserve (Balancing) charges" |
| PJM izleme birimi | State of the Market, Table 4-13 ve 4-14 | Günlük oranların ortalaması, \$/MWh |
| PJM Data Miner 2 | `prelim_or_rates` | Ön günlük oranlar: `rto_bal_op_res_dev_rate`, `east_bal_op_res_dev_rate`, `west_bal_op_res_dev_rate`. Feed'de LOC oranı yok |
| MISO Market Reports | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_rt_lmp_final.csv` (birkaç gün sonra: 2026-12-28'de en yenisi 2026-12-22 idi), beş dakikalık ex-post için haftalık `YYYYMMDD_5MIN_LMP.zip` | `Node`, `Type`, `Value`, `HE 1` ile `HE 24`. `Value` şunlardan biridir: `LMP`, `MCC`, `MLC` |
| MISO uzlaştırma beyanı (katılımcıya özel) | Charge type | `DA_ASSET_EN`, `RT_ASSET_EN`, `RT_ASM_NXE`, `RT_ASM_EXE` |
| SPP portalı | `DA-LMP-SL`, `RTBM-LMP-SL` | `LMP`, `MLC`, `MCC`, `MEC`. Adlar istemci kodundan; portal yanıt vermedi |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_00-04.csv` | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |

PJM alan adları PJM'in API Guide belgesinden, SPP adları `gridstatus` istemcisinden gelir. PJM API'si anahtarsız çağrıya 403 döner, canlı satır açılmadı. PJM'de LMP satırları sürümlüdür, `row_is_current=true` kullanmazsan çift sayarsın. ERCOT ve CAISO'nun fiyat alanları "LMP'nin üç bileşeni" dersindedir. CAISO'nun uzlaştırma satırları burada anlatılmıyor.
:::
