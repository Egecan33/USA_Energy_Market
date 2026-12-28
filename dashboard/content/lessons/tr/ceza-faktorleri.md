---
id: ceza-faktorleri
track: rezerv
title: "PJM ve ISO-NE: ceza faktörleri ve kıtlık LMP'si"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
labs: [rezerv-kitlik]
sources:
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "2.3.3.2, 2.8, 2.9, 2.9.1, 4.3, 4.3.3, 4.4.1, 4.4.5"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "6.2.1, 6.2.2, 6.2.3, 6.3.1, 6.3.3"
  - title: "PJM Operating Agreement, Schedule 1 (3.2.3A yürürlük 2026-12-01, ER26-3759-000)"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "2.5.1(a), 3.2.3A(d), 3.2.3A.001(c), 3.2.3A.01(d)"
  - title: "PJM, Formation of Locational Marginal Pricing and its System Energy Component During Reserve Shortage Events (2023-03-07)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/real-time/reserve-shortage-pricing-paper.pdf"
    section: "s. 4-6, ceza faktörlerinin toplamı ve 3,700 dolarlık tavan"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf"
    section: "Shortage, s. 252-256, Table 3-84, SMP tavanı"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec10.pdf"
    section: "Synchronized Reserve, gereksinim %130 ve %120"
  - title: "ISO-NE Market Rule 1, Sections 1 to 12 (sayfa tarihi 2026-11-01, ER26-105-000)"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.8.2, III.1.8.4, III.1.9.1.2, III.2.4, III.2.6.2, III.2.7A, III.3.2.1(q)"
  - title: "ISO-NE Market Rule 1, Sections 13 and 14 (sayfa tarihi 2026-10-01, ER26-3379-000)"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_sec_13_14.pdf"
    section: "III.13.7.2 ile III.13.7.4"
  - title: "ISO-NE Market Rule 1, Appendix A"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_a.pdf"
    section: "III.A.8.1.1, III.A.8.1.2, III.A.8.2.1"
  - title: "FERC, 196 FERC ¶ 61,172, Docket ER26-3047-000 (2026-08-31), performans oranı"
    url: "https://www.iso-ne.com/static-assets/documents/100038/er26-3047-000.pdf"
    section: "Yürürlük 2026-09-01"
  - title: "FERC, 196 FERC ¶ 61,198, Docket ER26-3176-000 (2026-09-14), DASI reformu"
    url: "https://www.iso-ne.com/static-assets/documents/100039/er26-3176-000.pdf"
    section: "Yürürlük 2026-10-22"
  - title: "ISO-NE IMM, An Overview of New England's Wholesale Electricity Markets (2025-05-23)"
    url: "https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf"
    section: "6.4.1, 6.4.2, 9, s. 54-55, 70-71"
  - title: "ISO-NE IMM, Assessment of the Day-Ahead Ancillary Services Market"
    url: "https://www.iso-ne.com/static-assets/documents/100036/imm_assessment_of_da_ancillary_services_market.pdf"
    section: "İlk yıl maliyeti ve artışın kaynakları"
  - title: "EMM Comments on DAAS Reforms (2026-08-06)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/08/EMM-Comments-on-DAAS-Reforms_8-06-2026.pdf"
    section: "s. 1-6, DASI başlangıcı, reform başvurusu, teklif azaltımı"
  - title: "ISO-NE daasstrikeprices dosyası, teslim 2026-11-02"
    url: "https://www.iso-ne.com/transform/csv/daasstrikeprices?start=20261102&end=20261102"
    section: "Strike ve Floor kolonları, 2026-11-01'de okundu"
  - title: "ISO-NE daasreservedata dosyası, teslim 2026-11-02"
    url: "https://www.iso-ne.com/transform/csv/daasreservedata?start=20261102&end=20261102"
    section: "Takas fiyatları, atanan MW, FER Demand Quantity, 2026-11-01'de okundu"
  - title: "ISO-NE 2025 EMM Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf"
    section: "PDF s. 9, 12"
  - title: "18 CFR 35.28(g)(1)(iv)(A), kıtlık fiyatı tetikleyicisi"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(iv)(A)"
  - title: "FERC Order 831, 81 FR 87770"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-12-05/pdf/2016-28320.pdf"
    section: "1,000 ve 2,000 dolarlık teklif tavanları"
  - title: "NYISO Market Services Tariff, Rate Schedule 4 (2026-09-16, ER25-2382-002)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "15.4.7, Attachment F"
  - title: "NYISO Markets Monitor, 2025 State of the Market (2026-05)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "PDF s. 23, kıtlık fiyatı karşılaştırması"
  - title: "Hogan (2013), Electricity Scarcity Pricing Through Operating Reserves"
    url: "https://doi.org/10.5547/2160-5890.2.2.4"
    section: "Özet"
  - title: "MISO BPM-002-r27, Energy and Operating Reserve Markets (yürürlük 2026-09-30)"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "5.2.1, PDF s. 208-209 (Pricing ve System VOLL); revizyon geçmişi, PDF s. 3 (r26, 2025-09-30: VOLL güncellemesi)"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "RTC, sanal AS, Table A3"
  - title: "SPP Integrated Marketplace Protocols, Version 121 (2026-11-03)"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "Sürüm geçmişi"
  - title: "FERC, ER26-105-000 (2025-12-15), Distributed Energy Resource Aggregation değişiklikleri"
    url: "https://www.iso-ne.com/static-assets/documents/100030/er26-105-000.pdf"
    section: "Yürürlük 2026-11-01"
quiz:
  - q: "PJM'de üç gereksinim de ilk basamakta kısa: $\\pi_{SR}=\\pi_{PR}=\\pi_{30}=850$. Marjinal enerji teklifi 60 dolar. Tavanlar uygulandıktan sonra enerji LMP'si kaç dolar olur? Tıkanıklık ve kayıp yok."
    choices: ["910", "1,760", "2,610", "3,700"]
    answer: 2
    why: "LMP ceza faktörlerinin tam toplamını taşır: 60 + 850 + 850 + 850 = 2,610. 1,700 dolarlık tavan ödenen rezerv fiyatına (SRMCP) uygulanır, LMP'ye değil, bu yüzden 1,760 yanlıştır. Enerji bileşeninin ayrı bir tavanı vardır, 3,700 dolar, ve 2,610 onun altındadır. 910 üç gereksinimden yalnız birini sayar."
  - q: "PJM'de LSC 1,500 MW, çarpan 1.20. En büyük gaz arızası 3,000 MW'ın altında. 30 dakikalık reliability gereksinimi kaç MW olur?"
    choices: ["1,800", "2,700", "3,000", "3,190"]
    answer: 2
    why: "SR = 1.2 × 1,500 = 1,800. PR = 1.5 × 1,800 = 2,700. M30 = max(2,700, 3,000) = 3,000. Taban bağlar. 3,190 ikinci basamağın bitişidir, gereksinim değildir. Çarpan 1.30 olsaydı PR 2,925 olurdu ve M30 yine 3,000 kalırdı."
  - q: "ISO-NE'de aşağıdakilerden hangisi tek başına Capacity Scarcity Condition başlatır?"
    choices: ["Ten-Minute Spinning için 50 dolarlık RCPF", "Replacement dahil Total Reserve için 250 dolarlık RCPF", "Zonal Reserve için 250 dolarlık RCPF", "Yalnız rampa sınırından doğan ve enerji dağıtımını bağlamayan Ten-Minute RCPF"]
    answer: 2
    why: "Tetikleyici üç gereksinimdir: Minimum Total, Ten-Minute ve Zonal. İki ayrı 250 dolar var ve yalnız zonal olan tetikler. Enerji dağıtımını bağlamayan rampa sınırı ise III.13.7.2.1 gereği kapsam dışıdır."
  - q: "ISO-NE, 2026-10'da beş dakikalık bir kıtlık aralığı. BR 0.80. Kaynağın CSO'su 100 MW, üretimi ve rezervi 0. Capacity Performance Payment kaç dolar?"
    choices: ["−29,166.67", "−23,333.33", "−62,246.67", "−280,000.00"]
    answer: 1
    why: "Skor (0 − 0.80 × 100) × 5/60 = −6.667 MWh. Oran 2026-09-01'den beri 3,500 dolardır, sonuç −23,333.33. −62,246.67 eski 9,337 dolarlık orandır. −280,000 aralığı bir saat sayar. −29,166.67 BR'yi unutur."
  - q: "ISO-NE DASI, teslim 2026-11-02: strike 272.93 dolar, floor'suz GMM strike 76.06 dolar. Birim 100 MWh TMSR yükümlülüğünü 10.09 dolardan aldı ve çalışmadı. Saatlik RT Hub 120 dolar oldu. Net tutar kaç dolar?"
    choices: ["+1,009", "−3,385", "−11,698", "0"]
    answer: 0
    why: "Close-out max(120 − 272.93, 0) = 0 olur, geriye kredi kalır: 100 × 10.09 = 1,009. −3,385 floor'suz hesaptır: 1,009 − 100 × (120 − 76.06). Floor bu aralıkta ürünü paraya yakın opsiyondan kuyruk opsiyonuna çevirdi. −11,698 Hub 400 dolar olsaydı çıkan sonuçtur."
---

Penalty factor (ceza faktörü), dağıtım modelinin eksik kalan 1 MW rezerve biçtiği fiyattır. PJM ve ISO-NE'de rezerv gereksinimi sert bir sınır değildir. Model gereksinimin altına inebilir, ama her eksik MW için bu bedeli yazar. Bedel gölge fiyat yoluyla LMP'ye (düğüm fiyatı) girer. Bu yüzden sistem sıkışınca teklifi 35 dolar olan ünite marjinalken LMP 2,585 dolara çıkabilir. Kıtlık fiyatı hızlı ünitelerin gelirini etkiler. Yük de aynı fiyatı enerji fiyatı üzerinden öder. Bu ders PJM'in iki basamaklı eğrisini ve ISO-NE'nin sabit RCPF değerlerini sayılarla çözer. Sonra ISO-NE'nin bu fiyatlara bağladığı iki para akışını hesaplar: Capacity Performance Payment ve DASI.

## Nasıl çalışır

**Yumuşak kısıt.** Dağıtım modeli SCED (Security-Constrained Economic Dispatch) enerji ile rezervi aynı anda çözer. Eksik rezerv modelde serbest bir değişkendir ve MW başına bir maliyet taşır. Bu maliyet **penalty factor**'dır. Adı yanıltır: kimseye ceza kesilmez. PJM Manual 11 Bölüm 4.3.3 iki işini söyler. Yeterli rezerv yoksa rezerv bu fiyattan değerlenir. Aynı değer, üstünde takas yoluyla rezerv alınmayan tavandır.

**Fiyat neden LMP'ye geçer.** Sistem rezervde kısa olsun. Yük 1 MW artınca bu MW'ı üreten ünite, rezerv olarak tuttuğu kapasiteyi enerjiye çevirir. Rezerv 1 MW daha eksilir ve model cezayı bir kez daha yazar. O yüzden 1 MW enerjinin marjinal maliyeti, marjinal ünitenin teklifi artı eksilen rezervin cezasıdır. Ucuz bir ünite marjinalken bile LMP sıçrar.

**Yığılma.** Rezervler iç içedir. Bir MW synchronized (dönen) rezerv, daha uzun süreli gereksinimlere de sayılır. Bu MW kaybolunca üç gereksinim birden eksilir ve cezalar toplanır. Küçük bir eksik bu yüzden pahalıdır.

**PJM.** Üç gereksinim var: synchronized, primary (10 dakika) ve 30 dakika. Her biri için iki basamaklı bir ORDC (Operating Reserve Demand Curve, rezerv talep eğrisi) tanımlıdır. ORDC, rezerv azaldıkça rezervin değerini yükselten eğridir. Hogan'ın 2013 makalesi bu değeri ilk ilkelerden kurmayı savunur. PJM'in basamakları ise sistem riskine göre değişmez. Bağımsız monitör (IMM) bu değerleri "administrative" diye niteler ve yükseltilmesine karşıdır. PJM, Reserve Certainty Senior Task Force içinde daha yüksek ORDC fiyatları öneriyor (IMM Q3 2026, Section 3). Bu henüz kural değildir: 2026-12-01'den beri yürürlükteki tarife metninde hâlâ 850 ve 300 yazar.

**ISO-NE.** Eğri yerine sabitler var: RCPF (Reserve Constraint Penalty Factor). Ürünler TMSR (10 dakika dönen), TMNSR (10 dakika dönmeyen) ve TMOR (30 dakika) adını taşır. Kıtlık yokken rezerv fiyatı sıfırdır veya yeniden dağıtılan kaynakların en yüksek fırsat maliyetidir (LMP eksi teklif). Kapasite aşağı doğru, fiyat yukarı doğru akar: TMOR'dan TMNSR'ye, oradan TMSR'ye. Day-ahead RCPF değerleri real-time değerlerle aynıdır (III.2.6.2(c)).

ISO-NE iki parçayı daha ekler. Rezerv fiyatı belirli RCPF'lerden oluşursa **Capacity Scarcity Condition** başlar ve kapasite kaynakları arasında **Capacity Performance Payment** akar. Ödeme negatif de olabilir. İyi performans gösteren alır, göstermeyen öder. Day-ahead tarafta **DASI** (Day-Ahead Ancillary Services) vardır. 2025-03-01'de başlayan bu ürün, RT Hub fiyatı üzerine satılan bir call opsiyonudur.

**Kim öder.** Kıtlık fiyatını yük enerji fiyatı üzerinden öder. Üreticiler ve rezerv sağlayıcılar alır. PJM'de sync rezerv kredilerinin toplamı, RTO bölgesi veya alt bölge bazında, LSE'lere (yüke hizmet eden kuruluşlar) load ratio share ile yazılır. ISO-NE'de DASI kredisi Real-Time Load Obligation payıyla yüke yazılır, close-out tutarları da aynı yolla yüke döner.

**Tetikleyici dağıtım değil, fiyatlamadır.** FERC kuralı 18 CFR 35.28(g)(1)(iv)(A), kıtlık "fiyatlama sırasında görülen" her aralıkta kıtlık fiyatını ister. PJM'de kıtlık yalnız pricing run (LPC, Locational Pricing Calculator) içinde sayılır. 2026'nın ocak-eylül döneminde en az bir RT SCED çözümü 3,342 beş dakikalık aralıkta kısa kaldı. Kıtlık fiyatı ise bunların yalnız 345'inde, 36 günde oluştu, yani %10.3. Bunların 40'ı Winter Storm Fern dahil soğuk havada, 153'ü 29 Haziran ile 15 Temmuz arasındaki sıcak havadaydı.

## Hesap

### PJM: gereksinimler, eğri ve fiyatlar

::: formul
$$\mathrm{SR}^{rel}=k_t\cdot LSC,\qquad \mathrm{PR}^{rel}=1.5\cdot \mathrm{SR}^{rel},\qquad \mathrm{M30}^{rel}=\max(\mathrm{PR}^{rel},\ 3000,\ \text{en büyük gaz arızası})$$

$$D_s(q)=\begin{cases}850 & q\le s^{rel}\\ 300 & s^{rel}<q\le s^{rel}+190+a\\ 0 & \text{aksi halde}\end{cases}\qquad s\in\{\mathrm{SR},\mathrm{PR},\mathrm{M30}\}$$

$$\mathrm{SecRMCP}=\pi_{30},\quad \mathrm{NSRMCP}=\min(\pi_{30}+\pi_{PR},\ 1275),\quad \mathrm{SRMCP}=\min(\pi_{30}+\pi_{PR}+\pi_{SR},\ 1700)$$

$$\mathrm{LMP}^{energy}=\min(c+\pi_{30}+\pi_{PR}+\pi_{SR},\ 3700),\qquad 3700=2000+2\times 850,\ \text{tıkanıklık ve kayıp hariç}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $LSC$ | Largest Single Contingency, en büyük tekil arıza. Gerçek zamanda dinamik. IMM aynı şeye MSSC der | MW | M11 §4.3 |
| $k_t$ | LSC çarpanı. 2023-05-19 ile 2026-01-08 arası 1.30, 2026-01-09'dan beri 1.20. Yalnız IMM yazar. M11 yalnız PJM'in geçici ek rezerv planlayabileceğini söyler | yok | IMM Q3 2026, Sec. 10 |
| $\mathrm{SR}^{rel}$ | Synchronized Reserve reliability gereksinimi | MW | M11 §4.3 |
| $\mathrm{PR}^{rel}$ | Primary Reserve reliability gereksinimi. $k=1.2$ iken LSC'nin %180'idir | MW | M11 §4.3 |
| $\mathrm{M30}^{rel}$ | 30 dakikalık gereksinim, 3,000 MW tabanı ile | MW | M11 §4.3 |
| $q$ | Eğride sağlanan rezerv miktarı | MW | M11 §4.3.3 |
| $a$ | Ağır yükte eklenen ek rezerv | MW | M11 §4.3.3 |
| 190 | İkinci basamağın uzunluğu | MW | M11 §4.3.3 |
| $\pi_{SR},\pi_{PR},\pi_{30}$ | Her gereksinimin pricing run'daki gölge fiyatı (shadow price, kısıtın 1 MW gevşemesinin değeri) | \$/MWh | M11 §4.4.1 |
| $c$ | Marjinal ünitenin teklifi. Bu ünite sonraki MW'ı üretmek için rezervinden vazgeçer | \$/MWh | PJM makalesi, s. 4-6 |
| SRMCP, NSRMCP, SecRMCP | Synchronized, non-synchronized ve secondary (30 dakika) rezerv takas fiyatı, her beş dakika | \$/MWh | M11 §4.4.5 |
| 1700, 1275 | Sync tavanı ($2\times 850$) ve non-sync tavanı ($1.5\times 850$). Secondary tavanı 850 | \$/MWh | M11 §4.4.5, OA Sch. 1 §3.2.3A(d), .001(c), .01(d) |
| 2000 | Doğrulanmış maliyetle ulaşılan enerji teklif tavanı | \$/MWh | M11 §2.9 |
| 3700 | LMP'nin enerji bileşeninin tavanı. Tıkanıklık ve kayıp bunun üstüne gelir | \$/MWh | M11 §2.9, §2.9.1 |

Toplamalı yazımı M11 §4.4.1 verir. §2.8 aynısını voltaj düşürme olayları için tekrarlar: sync fiyatı, üç ceza faktörünün toplamıdır ve 2 × ceza faktörü ile sınırlıdır. Ders yalnız RTO bölgesini işler. Mid-Atlantic Dominion alt bölgesinin kendi gereksinimleri vardır ve gölge fiyatları bunlara eklenir.

::: dikkat
Rezerv tavanları LMP'yi sınırlamaz. Rezerve ödenen tutarı sınırlar. LMP'nin enerji bileşeni gölge fiyatların tam toplamını alır, onu yalnız kendi 3,700 dolarlık tavanı durdurur. PJM'in 2023 makalesi bunu sayıyla gösterir: beş ceza faktörü terimi enerji bileşeninde 2,600 dolar eder, yani 1,700 dolarlık rezerv tavanının üstüne çıkar, ve sonuç yalnız 3,700 dolarda kesilir. IMM bu tavanın pricing run sonucuna, optimizasyonun dışında uygulandığını yazar (Q3 2026, Section 3): 2026'nın ocak-eylül döneminde 18 beş dakikalık aralık bu tavanla kesildi.
:::

### PJM: sync rezervin ödemesi

Atanan kaynak bulunduğu yerin takas fiyatını alır. Uzlaştırma iki ayaklıdır: day-ahead saatlik, balancing beş dakikalık.

::: formul
$$C^{DA}_h=Q^{DA}\,\mathrm{SRMCP}^{DA},\qquad C^{Bal}_i=\frac{(Q^{cap}_i-Q^{DA})\,\mathrm{SRMCP}^{RT}_i}{12}$$

$$Q^{cap}_i=\min\Big(Q^{RT}_i,\ \max\big(\min(EcoMax,\ SRMax)-MW^{RT}_i,\ 0\big)\Big)\quad\text{olay yoksa}$$

$$\text{Charge}_{p,h}=\Big(\sum C^{DA}+\sum C^{Bal}-\text{Shortfall}\Big)\times\frac{LRS_p\,Q^{tot}-Q^{buy}_p+Q^{sell}_p}{Q^{tot}}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Q^{DA},Q^{RT}$ | Day-ahead ve real-time atanan rezerv | MW | M28 §6.2.1, §6.2.2 |
| $Q^{cap}$ | Headroom ile sınırlanmış atama. Ünite boşluğu olmayan rezerv için ödeme almaz | MW | M28 §6.2.2 |
| $EcoMax,\ SRMax$ | Ekonomik üst sınır ve sync rezerv üst sınırı | MW | M28 §6.2.2 |
| $MW^{RT}$ | Ünitenin real-time üretimi | MW | M28 §6.2.2 |
| 12 | Saatteki beş dakikalık aralık sayısı | yok | M28 §6.2.2 |
| $LRS_p$ | Katılımcının load ratio share değeri | oran | M28 §6.3.1 |
| $Q^{tot}$ | Toplam real-time atanan. Sıfırsa day-ahead | MW | M28 §6.3.1 |
| $Q^{buy},Q^{sell}$ | Katılımcının ikili alım ve satımı | MW | M28 §6.3.1 |
| Shortfall | Bir synchronized reserve olayında atamasından az veren kaynağa yazılan tutar: RT SRMCP çarpı eksik MW, o gün atandığı her aralıkta | \$ | M28 §6.2.2 |

Lost opportunity cost kredisi (M28 §6.2.3) ve Retroactive Penalty Charge (§6.3.3) burada işlenmedi.

### ISO-NE: RCPF ve fiyat yığılması

| Gereksinim | RCPF, \$/MWh |
|---|---:|
| Ten-Minute Reserve (TMSR + TMNSR, sistem) | 1,500 |
| Minimum Total Reserve (TMSR + TMNSR + TMOR, Replacement hariç) | 1,000 |
| Zonal Reserve | 250 |
| Total Reserve (Replacement dahil) | 250 |
| Ten-Minute Spinning (TMSR) | 50 |

::: formul
$$P_{TMOR}=\pi_{MinTot},\qquad P_{TMNSR}=\pi_{10}+P_{TMOR},\qquad P_{TMSR}=\pi_{Spin}+P_{TMNSR}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $\pi_{MinTot},\pi_{10},\pi_{Spin}$ | Minimum Total, Ten-Minute ve Spinning gereksiniminin gölge fiyatı. Kısıt kısaysa RCPF'ye eşittir | \$/MWh | III.2.7A(c) |
| $P_{TMOR},P_{TMNSR},P_{TMSR}$ | Ürünlerin real-time rezerv takas fiyatı, bölge bazında, saatlik entegre | \$/MWh | III.2.7A |

Kaynak: Market Rule 1 III.2.7A, sayfa tarihi 2026-11-01. Kıtlık yoksa fiyat, en yüksek birime özgü Real-Time Reserve Opportunity Cost değeridir: Location'daki RT LMP eksi yeniden dağıtımla ilgili teklif fiyatı (III.2.7A(b)). Minimum Total ile Total toplanmaz, birbirinin alternatifidir: iç monitörün piyasa özeti (2025-05-23, Section 6.4) sistemdeki en yüksek rezerv fiyatını 2,550 dolar verir. Dağıtımı bağlamayan, yalnız rampa sınırından doğan kıtlık rezerv fiyatını belirler ama LMP'ye geçmez. Zonal kıtlığın bunun üstüne 250 dolar daha eklemesi cascade kuralından çıkar, ama 2,800 dolarlık toplamı hiçbir kaynak yazmaz, bu yüzden bizim okumamızdır.

### ISO-NE: Capacity Performance Payment

::: formul
$$BR_t=\min\left(1,\ \frac{Load_t+ReserveReq_t}{\sum CSO}\right)$$

$$Score_{r,t}=\left(ACP_{r,t}-BR_t\cdot\max(CSO_r,0)\right)\cdot\frac{5}{60},\qquad Pay_{r,t}=Score_{r,t}\cdot Rate$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $BR_t$ | Capacity Balancing Ratio, 1.0'ı aşamaz. Zonal koşullarda varyantları var | yok | III.13.7.2.3 |
| $Load_t$ | Sistem yükü değil. Actual Capacity Provided toplamı, rezerv atamaları hariç, net System-Backed Exports düşülmüş (2026-10-01'den beri) | MW | III.13.7.2.3 |
| $ReserveReq_t$ | İhlal edilen gereksinime göre değişen rezerv gereksinimi | MW | III.13.7.2.3 |
| $CSO_r$ | Capacity Supply Obligation, kapasite yükümlülüğü | MW | III.13.7.2 |
| $ACP_{r,t}$ | Actual Capacity Provided: üretim artı Reserve Quantity for Settlement, sıfırın altına inmez | MW | III.13.7.2 |
| $5/60$ | Beş dakikalık aralığın saat karşılığı. Kuralda yazmaz. Oran \$/MWh olduğu için bu okuma kullanılır | saat | III.13.7.2 okuması |
| $Rate$ | Capacity Performance Payment Rate | \$/MWh | III.13.7.2.5 |

| Dönem | Rate, \$/MWh |
|---|---:|
| 2018-06-01 ile 2021-05-31 | 2,000 |
| 2021-06-01 ile 2024-05-31 | 3,500 |
| 2024-06-01 ile 2025-05-31 | 5,455 |
| 2025-06-01 ile 2026-08-31 | 9,337 |
| 2026-09-01'den itibaren | **3,500** |

**Ne zaman başlar (III.13.7.2.1).** Rezerv fiyatı şu gereksinimlerden birinin RCPF'sine dayanıyorsa: Minimum Total, Ten-Minute, Zonal. Spinning'in 50 dolarlık ve Total'ın 250 dolarlık değeri başlatmaz. Zonal'ın 250 dolarlık değeri başlatır. RCPF yalnız enerji dağıtımını bağlamayan rampa sınırından doğduysa koşul oluşmaz. Bir bölgede iki koşul varsa yüksek oran geçerlidir.

Aylık limit, stop-loss ve eksik fazla paylaşımı "Kıtlık anının hesabı: PAI ve Pay-for-Performance" dersindedir.

::: dikkat
Eski rakamlara dikkat. ISO-NE'nin FCM parametre sayfası 2026-11-01'de 2026-27 için hâlâ 9,337 gösteriyordu, EMM 2025 raporu da aynı oranı anar. Yürürlükteki oran 3,500 dolardır: FERC indirimi 2026-08-31'de kabul etti (196 FERC ¶ 61,172, ER26-3047-000), yürürlük 2026-09-01, ve III.13.7.2.5 bu oranı taşır. 9,337 dolarla kurulmuş her model 2.67 kat şişiktir.
:::

### ISO-NE: DASI

::: formul
$$K_h=\max\Big(\max(\hat P^{hub}_h+10,\ 0),\ F_d\Big)$$

$$\text{Credit}=Q\cdot P^{DA},\qquad \text{Close-out}=Q\cdot\max(P^{hub,RT}_h-K_h,\ 0)$$

$$FER=\text{yük tahmini}-\max(\text{RT rüzgar ve güneş tahmini}-\text{DA'da takas beklenen rüzgar ve güneş},\ 0)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $K_h$ | Strike fiyatı | \$/MWh | III.1.8.2 |
| $\hat P^{hub}_h$ | ISO'nun saatlik RT Hub fiyat tahmini. Bir Gaussian Mixture Model (GMM) 05:30 ve 10:30'da çalışır | \$/MWh | III.1.8.2, EMM |
| $F_d$ | Günlük taban: verimli, distillate yakan bir gaz türbininin emisyon dahil marjinal maliyeti | \$/MWh | III.1.8.2 |
| $Q$ | TMSR, TMNSR, TMOR veya EIR (Energy Imbalance Reserve) yükümlülüğü | MWh | III.3.2.1(q) |
| $P^{DA}$ | Ürünün day-ahead takas fiyatı. EIR, FER fiyatını alır | \$/MWh | III.3.2.1(q) |
| $P^{hub,RT}_h$ | Saatlik RT Hub fiyatı | \$/MWh | III.3.2.1(q) |
| $FER$ | Forecast Energy Requirement | MW | III.1.8.4 |

Teklif azaltımında davranış eşiği $\max(2\times\text{beklenen close-out},\ 2)+1.5\times\text{kaçınılabilir girdi maliyeti}$ formundadır, birimi \$/MWh (Appendix A, III.A.8.1.1). Etki eşiğinin 2026-10-22'den beri 3 dolarlık bir tabanı vardır (III.A.8.1.2).

Maliyet tartışması: ISO-NE'nin iç monitörü ilk yıl için DA yan hizmetlerini 974 milyon dolar ve eski piyasaya göre %9 artış olarak tahmin etti. Artışın yaklaşık %75'i temel koşullardan, %25'i katılım ve tekliflerden geldi. Dış monitör (EMM) tüketici etkisinin abartıldığını söylüyor, çünkü bu gelir net CONE'dan düşer ve kapasite fiyatını indirir. Dış monitör reformu da destekliyor.

::: dikkat
Floor 2026-10-22'den beri geçerlidir. FERC onu 2026-09-14'te kabul etti (196 FERC ¶ 61,198, ER26-3176-000), bugünkü FER tanımı ve 3 dolarlık etki tabanı ile birlikte. Strike dosyasında floor kolonu ilk kez 2026-10-22 teslimi için, sıfır değeriyle görünür ve ilk kez 2026-10-23'te bağlar. Bu tarihten önceki ve sonraki strike değerleri karşılaştırılamaz. Kural sayfalarındaki 2026-11-01 tarihi, distributed energy resource aggregation üzerine daha sonraki bir başvuruya aittir (ER26-105-000).
:::

### Piyasalar nasıl ayrılır

| 2026-12-28 | PJM | ISO-NE | NYISO |
|---|---|---|---|
| Biçim | Hizmet başına 2 basamak | 5 sabit RCPF | Konuma göre basamaklar |
| Tek gereksinimin üst değeri | $850 | $1,500 (ten-minute) | $750 ve $775 (spin) |
| En üst rezerv fiyatı | Sync tavanı $1,700 | TMSR yığını $2,550, zonal ile $2,800 (okuma) | Yığılmalı. Ayrıntı "MISO, NYISO, SPP: rezerv talep eğrileri" dersinde |
| Dönen rezerve biçilen değer | $850 | $50 | $775 |
| Enerji teklif tavanı | $1,000, doğrulanırsa $2,000 | $1,000, doğrulanırsa $2,000 | $1,000, doğrulanırsa $2,000 |

Bizim çıkarımımız şudur: fark eğrinin biçiminden çok, rezerv almayı bıraktığın seviyededir. ISO-NE 50 dolarla dönen rezerv eksiğine ucuza katlanır, NYISO 775 dolarla katlanmaz. Bu fark hızlı bir ünitenin gelirini eğri biçiminden daha çok etkiler.

Teklif tavanı FERC Order 831'den gelir: 1,000 dolar ile doğrulanmış maliyetin büyüğü. Doğrulanmış maliyet fiyat hesabında 2,000 dolarla sınırlıdır.

### 2025 ve 2026'da ne değişti

| Tarih | Piyasa | Değişiklik |
|---|---|---|
| 2025-03-01 | ISO-NE | DASI başladı |
| 2025-06-01 | ISO-NE | Performans oranı $9,337 oldu |
| 2025-09-30 | MISO | BPM-002-r26: Pricing VOLL $10,000, System VOLL $35,000, yeni ORDC |
| 2025-10-01 | PJM | Regülasyon Faz 1: tek sinyal, yarım saatlik takas, M11 Rev. 136 |
| 2025-12-05 | ERCOT | RTC+B canlıya geçti, ORDC adder bitti |
| 2025-12-06 | ERCOT | DAM içinde sanal yan hizmet teklifleri |
| 2026-01-09 | PJM | Sync gereksinimi MSSC'nin %130'undan %120'sine indi |
| 2026-01-21 ile 27 | ERCOT | Winter Storm Fern, Aralık 2025 ile Şubat 2026 arasındaki NSRS kıtlık hacminin yaklaşık %45'i |
| 2026-07-28 | PJM | M11 Rev. 137 |
| 2026-09-01 | ISO-NE | Performans oranı $3,500'e döndü, ER26-3047-000 |
| 2026-09-16 | NYISO | Rate Schedule 3 ve 4 sayfaları bu tarihi taşıyor, ER25-2382-002 |
| 2026-10-16 | SPP | Protocols version 120 |
| 2026-10-22 | ISO-NE | DASI reformu yürürlükte: strike floor'u, yeni FER tanımı, ER26-3176-000. Floor ilk kez 2026-10-23 tesliminde bağladı, $270.17 |
| 2026-11-01 | ISO-NE | Market Rule 1 sayfaları bu tarihi taşıyor: distributed energy resource aggregation, ER26-105-000 |
| 2026-11-03 | SPP | Protocols version 121 (RR772): takas edilen rezervin depolama kaynağının state of charge sınırlarına nasıl sayıldığı |
| 2026-12-01 | PJM | Regülasyon Faz 2 yürürlükte: RegUp ve RegDn ayrı ürün (M11 Rev. 138) |

## Örnek

PJM ve ISO-NE performans örnekleri **temsilidir**, piyasa verisi değildir. Yalnız LSC 1,210 MW M11'in örneğidir. DASI örneğinde strike, floor, takas fiyatı ve atanan MW gerçektir, RT Hub temsilidir. Doğrusal programlar HiGHS ile çözüldü, LMP'ler sonlu farkla kontrol edildi.

### PJM: yük arttıkça kıtlık LMP'si

::: ornek
**Girdi.** LSC 1,210 MW, $k=1.2$. Gereksinimler: SR 1,452, PR 2,178, M30 3,000 MW. İkinci basamakla birlikte 1,642, 2,368 ve 3,190 MW.

Çevrimiçi üniteler: U1 40,000 MW, teklif 35 dolar, en çok 1,000 MW sync. U2 2,000 MW, teklif 60 dolar, en çok 800 MW sync. Çevrimdışı: 800 MW non-sync ve 1,000 MW secondary, teklif sıfır.

| Yük | Sync | PR toplam | 30 dk toplam | $\pi_{SR}$ | $\pi_{PR}$ | $\pi_{30}$ | Ham SRMCP | SRMCP | NSRMCP | SecRMCP | LMP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 40,000 | 1,642 | 2,442 | 3,442 | 25 | 0 | 0 | 25 | 25 | 0 | 0 | 60 |
| 40,500 | 1,500 | 2,300 | 3,300 | 300 | 300 | 0 | 600 | 600 | 300 | 0 | 635 |
| 40,750 | 1,250 | 2,050 | 3,050 | 850 | 850 | 300 | 2,000 | 1,700 | 1,150 | 300 | **2,035** |
| 41,100 | 900 | 1,700 | 2,700 | 850 | 850 | 850 | 2,550 | 1,700 | 1,275 | 850 | **2,585** |

**Satır 1.** Kıtlık yok. Sync 1,642 MW ile eğri tam dolu. 25 dolar, U1'in enerji marjından vazgeçmesinin bedelidir: 60 − 35. Marjinal ünite U2'dir.

**Satır 2.** SR 1,500 MW, reliability seviyesinin üstünde, ikinci basamakta. PR 2,300 MW için de öyle. 30 dakika 3,300 MW ile doludur. Marjinal ünite U1'dir: $35 + 300 + 300 = 635$.

**Satır 3, adım adım.**

1. U2 en çok 1,200 MW enerji üretir, çünkü 800 MW sync tutuyor. U1 39,550 MW üretir, 450 MW sync kalır. Toplam sync 1,250 MW.
2. SR: 1,250 < 1,452, ilk basamak, $\pi_{SR}=850$.
3. PR: 2,050 < 2,178, ilk basamak, $\pi_{PR}=850$.
4. M30: 3,050, reliability seviyesi 3,000'in üstünde, 3,190'ın altında, ikinci basamak, $\pi_{30}=300$.
5. Ham SRMCP: $850 + 850 + 300 = 2{,}000$. Tavan 1,700'e indirir.
6. LMP: $35 + 2{,}000 = 2{,}035$. Sağlaması: yük 1 MW artınca U1 1 MW fazla üretir, sync 1 MW azalır, üç gereksinim de 1 MW daha kısalır. Modelin maliyeti 2,035 dolar artar. Sonlu fark da 2,035.00 verir.
7. Enerji tavanı: 2,035, 3,700'ün altındadır, hiçbir şey kesilmez. Sync tavanının üstündeki 300, rezervin kendisi yalnız 1,700 alsa da LMP'de kalır.

Sync tavandayken LMP artmaya devam eder. Satır 4'te üç gereksinim de ilk basamakta: SRMCP yine 1,700, LMP ise 2,585 olur. NSRMCP de 1,700'den 1,275'e kesilir. Yalnız RTO'nun olduğu bu durumda LMP'nin rezerv parçası en çok 2,550 olabilir.

**Gelir.** 100 MW sync atanmış bir kaynak bir beş dakikada tavandan $100 \times 1{,}700 / 12 =$ **14,166.67 dolar** alır.

**Gereksinim değişikliğinin etkisi.** Aynı 40,500 MW yükte, 1,500 MW sync ile:

| $k$ | SR reliability | $\pi_{SR}$ | $\pi_{PR}$ | SRMCP | LMP |
|---:|---:|---:|---:|---:|---:|
| 1.20 (2026-01-09'dan beri) | 1,452 | 300 | 300 | 600 | 635 |
| 1.30 (eski) | 1,573 | 850 | 850 | 1,700 | 1,735 |

Gereksinimde 10 puanlık idari değişiklik bu örnekte LMP'yi 1,100 dolar oynatır. Üretimde hiçbir şey değişmedi.
:::

### PJM: rezerv ödemesi ve yüke yazılışı

::: ornek
**Girdi.** Day-ahead 40 MW, 6 dolar. RT atama 50 MW, üretim 255 MW, EcoMax 300 MW. SRMCP bütün saat 8 dolar.

1. Headroom: $300 - 255 = 45$ MW. $Q^{cap}=\min(50,\ 45)=45$ MW.
2. Day-ahead: $40 \times 6 =$ **240 dolar**.
3. Balancing: 12 aralıkta $(45-40)\times 8/12$, toplam **40 dolar**.
4. Saatlik toplam: **280 dolar**. Ünite 50 MW için atandı, ama 45 MW için ödeme aldı.

**Yük tarafı.** LSE'nin payı %10, toplam atama 1,000 MW, ikili alımı 20 MW, toplam kredi 10,000 dolar. Pay: $(0.10\times 1000-20)/1000=0.08$. Tutar: **800 dolar**.
:::

### ISO-NE: cascade

::: ornek
**Girdi.** A ünitesi 20,000 MW, teklif 30 dolar, en çok 600 MW TMSR. Çevrimdışı B 500 MW TMNSR, C 400 MW TMOR. Gereksinimler: Spinning 700, Ten-Minute 1,400, Minimum Total 2,000 MW. Yük 19,800 MW.

**Çözüm.** A'nın 200 MW boşluğu kalır, TMSR 200 MW olur.

| Gereksinim | Sağlanan | Eksik | RCPF |
|---|---:|---:|---:|
| Spinning | 200 | 500 | 50 |
| Ten-Minute | 700 | 700 | 1,500 |
| Minimum Total | 1,100 | 900 | 1,000 |

1. TMOR: 1,000 dolar.
2. TMNSR: $1{,}500 + 1{,}000 = 2{,}500$ dolar.
3. TMSR: $50 + 2{,}500 = 2{,}550$ dolar.
4. LMP: $30 + 2{,}550 =$ **2,580 dolar**.

Fiyat Minimum Total ve Ten-Minute RCPF'lerinden oluştu. Capacity Scarcity Condition başlar.

**Zonal ekleme.** Bütün üniteler 2,500 MW'lık bir zonal gereksinim altında olsun. 1,100 MW sağlanır, 1,400 MW eksik kalır, $\pi_{Zone}=250$. TMOR 1,250, TMNSR 2,750, TMSR **2,800**, LMP **2,830 dolar**.

**Yalnız Spinning kısa.** B'nin kapasitesi 1,500 MW olsun. Ten-Minute 1,700 MW, Minimum Total 2,100 MW ile doludur. Yalnız Spinning 500 MW eksiktir. TMSR 50 dolar, TMNSR ve TMOR 0, LMP **80 dolar**. Capacity Scarcity Condition başlamaz. Spin eksiği aynı 500 MW, ama LMP cascade örneğinden 2,500 dolar düşüktür.

**Kıtlık yoksa.** LMP 45 dolar, yeniden dağıtılan ünitenin teklifi 30 dolar olsun. Rezerv fiyatı fırsat maliyetidir: **15 dolar**.
:::

### ISO-NE: performans ödemesi

::: ornek
**Girdi.** $Load+ReserveReq = 20{,}000 + 2{,}300$ MW, $\sum CSO = 28{,}000$ MW. Beş dakikalık bir kıtlık aralığı. A ve B ünitelerinin CSO değeri 300 MW. A 340 MW sağlıyor, B arızada.

1. $BR = 22{,}300 / 28{,}000 = 0.7964$.
2. Başabaş: $0.7964 \times 300 = 238.93$ MW. Bu seviyenin üstü kazanır, altı öder.
3. A: $(340 - 238.93) \times 5/60 = 8.423$ MWh.
4. B: $(0 - 238.93) \times 5/60 = -19.911$ MWh.

| | Skor, MWh | 3,500 dolar ile (güncel) | 9,337 dolar ile (eski) |
|---|---:|---:|---:|
| A | 8.423 | **+29,479.17** | +78,641.99 |
| B | −19.911 | **−69,687.50** | −185,906.34 |

**Kaynağın gözüyle 1 MWh.** Cascade örneğindeki gibi LMP 2,580 dolarsa, kıtlık anında üretilen ek 1 MWh enerji fiyatını ve performans oranını birlikte kazanır: $2{,}580 + 3{,}500 = 6{,}080$ dolar. Eski oranla 11,917 dolardı. NYISO monitörü, oran kesintisinden önce ISO-NE ve PJM için "küçük kıtlıklarda" 4,000 ile 12,000 dolar arası bildirmişti (2025 raporu, PDF s. 23). Toplama bizim hesabımızdır.
:::

### ISO-NE: DASI opsiyonu

::: ornek
**Gerçek girdiler, teslim 2026-11-02, HE19, 2026-11-01'de ISO Express'ten okundu.** Strike 272.93, GMM strike 76.06, TMSR fiyatı 10.09, atanan 343.2 MW. Floor bağlıyor: $\max(76.06,\ 272.93)=272.93$.

Saatlik toplam kredi: $343.2 \times 10.09 =$ 3,462.89 dolar.

FER: yük tahmini 14,360 MW, FER 13,591.2 MW. Rüzgar ve güneş terimi $14{,}360 - 13{,}591.2 = 768.8$ MW.

**Temsili sonuç, 100 MWh TMSR, RT Hub 400 dolar, ünitenin maliyeti 100 dolar, konum fiyatı Hub'a eşit.**

1. Kredi: $100 \times 10.09 = 1{,}009$ dolar.
2. Close-out oranı: $400 - 272.93 = 127.07$ dolar.
3. Close-out: $100 \times 127.07 = 12{,}707$ dolar.
4. Ünite çalışmadıysa: $1{,}009 - 12{,}707 =$ **−11,698 dolar**.
5. Ünite çalıştıysa enerji marjı $100 \times (400 - 100) = 30{,}000$ dolar, net **+18,302 dolar**.

Close-out, çalışmayan birim için net maliyettir. Çalışan birimde enerji geliri bunu karşılar.

**Floor'un etkisi.** RT Hub 120 dolarsa close-out 0 olur. Floor olmasaydı oran $120 - 76.06 = 43.94$ dolar, 343.2 MW üzerinde 15,080.21 dolar olurdu.

2026-11-01'de okunan HE18 satırlarında beklenen Hub 49 ile 73 dolar arasındayken, floor sonrası strike 266 ile 281 dolar arasına çıktı. Beklenen close-out 2026-10-20'de 5.30 dolardı, floor'dan sonra 0.00 ile 0.06 dolar arasına indi. Satılan şey, paraya yakın opsiyondan kuyruk opsiyonuna döndü. Davranış eşiği de değişir. Girdi maliyeti sıfır varsayımıyla eşik $\max(2\times 5.30,\ 2)=10.60$ dolardan $\max(2\times 0.06,\ 2)=2$ dolara iner.
:::

## Laboratuvar

Yükü 150'den 178 MW'a çıkar ve rezerv eğrisinin 300 ve 850 dolarlık basamakları aşılırken LMP'nin ucuz üniteye rağmen nasıl sıçradığını izle, ama labda PJM'in sync tavanı olmadığını unutma.

{{lab:rezerv-kitlik}}

## Veride nerede görürsün

::: veri
| Sonuç | Sistem | Rapor veya feed | Alan |
|---|---|---|---|
| PJM RT rezerv fiyatı | Data Miner 2 | `reserve_market_results`, `ancillary_services_fivemin_hrl` | `service`, `mcp`, `mcp_capped`, `as_req_mw`, `total_mw`, `as_mw` |
| PJM DA rezerv fiyatı | Data Miner 2 | `da_reserve_market_results` | Aynı alanlar |
| PJM kıtlık aralık sayısı | IMM | Çeyreklik State of the Market, Section 3 | Metin ve tablolar |
| ISO-NE RT rezerv fiyatı | ISO Express | `/transform/csv/finalhourlyreserveprice?start=&end=`, ertesi iş günü | Bölge ve ürün fiyatı |
| ISO-NE kıtlık aralıkları | ISO Express | `/transform/csv/cscr?start=`, birkaç gün sonra | Capacity scarcity kayıtları |
| ISO-NE performans skoru | ISO Express | `/transform/csv/performancescore?type=final&month=`, aylık | Aylık skor |
| ISO-NE DA rezerv | ISO Express | `/transform/csv/daasreservedata?start=&end=`, D-1 | Gereksinimler, Forecasted MW Requirement, FER Demand Quantity, dört takas fiyatı, dört atanan MW |
| ISO-NE strike | ISO Express | `/transform/csv/daasstrikeprices?start=&end=`, D-1, hesap 10:30 | GMM Calculated Strike Price, Floor, Strike Price, Expected RT Hub LMP, Expected Closeout |

ISO Express yolları `www.iso-ne.com` altındadır. Kullanıcı hesabı gerekmez, ama herkese açık bir sayfadan alınan çerez ister. Çerezsiz istek 403 döner. PJM alan adları gridstatus istemci kodundan gelir, PJM belgesinden değil. PJM API'si anahtarsız 403 döndü. M11 `ancillary_services_fivemin_hrl` feed'ini adıyla anar. Beş dakikalık ISO-NE rezerv fiyatı için `fiveminreserveprice` adı geçiyor, ama burada test edilmedi.

Canlı test, 2026-11-01: `cscr` 2026-10-29 için olay döndürmedi. `performancescore` 2026-09 için satır döndürmedi. Yani boş sonuç hata değil, kıtlık olmayan dönem olabilir.

Dosyadaki Expected RT Hub LMP ile GMM strike farkı tam 10 değildir. GMM kolonu dolu olan, okunan beş günde fark 9.85 ile 10.17 arasında kalır. Yayımlanmış bir neden bulamadık.

PJM 2026-12-01'de dört yeni feed ekledi (Data Miner sürüm 26.12). Bunlardan Real-Time Ancillary Service Market Results, rezervler ile RegUp ve RegDn için gereksinimi, alınan MW'ı ve takas fiyatını taşır.
:::

::: dikkat
ISO-NE'de `fiveminrcp` rezerv fiyatı değildir. Buradaki RCP, Regulation Clearing Price'tır. Rezerv fiyatı için `finalhourlyreserveprice` kullan. PJM'de de "kısa çözümü olan 3,342 aralık" ile "345 kıtlık aralığı" aynı şey değildir. Kıtlık fiyatını metered durum değil, pricing run belirler.
:::
