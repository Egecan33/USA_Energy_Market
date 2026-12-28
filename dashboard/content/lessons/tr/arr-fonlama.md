---
id: arr-fonlama
track: ftr
title: "ARR ve eksik fonlama: açığı kim taşır"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
labs: [ftr-getirisi]
sources:
  - title: "PJM Manual 06: Financial Transmission Rights, Rev. 35, effective 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§2.2 ARR Target Allocation; §4.2-4.5 tahsis aşamaları, oranlama, s.30; §6.1 self-scheduling; §8.2, §8.4, §8.5 fonlama"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, effective 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§8.4.1-8.4.6, s.96-100 FTR kredileri; §16.4, s.137-138 ARR gelir testi; §17.1, s.139-140 ARR kredileri"
  - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "Table 13-10, s.975 (ARR hedefleri ve residual ARR); Table 13-46, 13-47, 13-48; s.961, s.1015; 2024/25 ve 2025/26 planlama dönemleri"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec13.pdf"
    section: "Table 13-47; 2025/26 ve 2026/27'nin ilk dört ayı"
  - title: "PJM FTR sayfası ve 2026/27 Annual FTR Auction dosyaları"
    url: "https://www.pjm.com/markets-and-operations/ftr"
    section: "Round 1-4 sonuçları, Obligation Nodal Prices; 2026-12-28'de okundu"
  - title: "PJM 2026/27 NSPL ve ARR kredileri, bölge bazında"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-nspl-arr-credits-zonal.xlsx"
    section: "Zone Name, NSPL MW, ARR Credit $ alanları ve dipnotlar; 2026-12-28'de okundu"
  - title: "PJM Market Operations Report, 2026-10-28"
    url: "https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261028/20261028-item-05a---1-pjm-market-operations-report---presentation.pdf"
    section: "Slayt 48: Eylül 2026 FTR funding"
  - title: "MISO BPM-004: FTR and ARR, r29, effective 2026-07-31"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§6.1, §6.2, Appendix B §8.1.3"
  - title: "MISO BPM-005, MS-OP-029 r61, effective 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "C.1, C.3, C.5, C.7, C.8, s.140-170: FTR_HR_ALC, FTR_MN_ALC, FTR_YR_ALC, FTR_FFG, FTR_GUL"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s.53; Figure 28"
  - title: "NYISO OATT, Attachment N"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "§20.2.1 Formula N-1; §20.2.4.1 Formula N-5, N-6, N-7; §20.2.4.2.2; §20.2.5 Formula N-15; §20.3 (sayfa tarihi 2018-09-19)"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "s.162: 2025 congestion surplus ve shortfall dağıtımı"
  - title: "ISO-NE Market Rule 1, Section III"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.5.2.5, III.5.2.6"
  - title: "ISO-NE Market Rule 1, Appendix C: Auction Revenue Rights"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_c.pdf"
    section: "III.C.1, III.C.2.2, III.C.3"
  - title: "ISO-NE Internal Market Monitor, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "§9.2.2, s.193-194: FTR fonlaması"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s.65-69; Figure 43"
  - title: "SPP MMU 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "s.152-153, s.181-183: TCR ve ARR funding"
  - title: "SPP Integrated Marketplace Protocols, Rev. 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§5, §5.1, s.257-262: ARR ve TCR süreci"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.14-18, s.155-172"
  - title: "W. Hogan, Financial Transmission Right Formulations, 2002"
    url: "https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf"
    section: "s.28, denklem 13"
  - title: "D.C. Circuit, Case 17-1101 memorandum, 2018-06-12"
    url: "https://media.cadc.uscourts.gov/judgments/docs/2018/06/17-1101-1735492.pdf"
    section: "Balancing congestion'ın FTR fonlamasından çıkarılması"
quiz:
  - q: "PJM'de hat limiti 80 MW. İki ARR talebi var, 300'er MW. Hat üzerindeki etkileri 0.40 ve 0.20. Oranlama sonucu ödüller kaç MW olur?"
    choices: ["100 MW ve 200 MW", "150 MW ve 150 MW", "133.33 MW ve 66.67 MW", "80 MW ve 80 MW"]
    answer: 0
    why: "Formül F × (R/ΣR) × (1/e) şeklindedir. 80 × 0.5 / 0.40 = 100 MW, 80 × 0.5 / 0.20 = 200 MW. İkisi de hatta 40 MW akış bırakır, toplam 80 MW. PJM hat kapasitesini talep payına göre böler, MW'ı sonra etkiye bölerek bulur. Bu yüzden hatta az yük bindiren talep daha çok MW alır. 150 ve 150 hatta 90 MW bindirir, limiti aşar."
  - q: "PJM'de bir saatte day-ahead congestion geliri $30,000. Net hedefler +$30,000, +$20,000, −$5,000. Day-ahead JOA değeri sıfır. +$20,000 hedefli katılımcı o saatte ne kadar credit alır?"
    choices: ["$10,000", "$12,000", "$14,000", "$20,000"]
    answer: 2
    why: "Negatif hedef havuza para getirir: A = 30,000 − (−5,000) = $35,000. Pozitif hedefler $50,000, ρ = 0.70, credit 20,000 × 0.70 = $14,000. $12,000 negatif hedefi havuza eklemeyi unutur. $10,000 onu havuzdan düşer, yani işareti ters çevirir."
  - q: "PJM'de bir LSE'nin ARR'ı var, self-schedule etmedi, ARR kredisini aldı. Planlama yılının ortasında yolunun congestion'ı beklenenin iki katına çıktı. Ne olur?"
    choices: ["ARR kredisi de iki katına çıkar, çünkü ARR congestion öder", "ARR hedefi değişmez, çünkü müzayede fiyatından gelir. Artış bu yolda FTR alanın target'ına gider. LSE'ye ancak yıl sonu fazlası varsa dolaylı pay düşer", "LSE ARR'ını iptal edip FTR'a geçebilir", "Yükün ödediği congestion aynı kalır"]
    answer: 1
    why: "ARR müzayede gelirine hak verir, congestion'a değil. Hedef q/R × Σ(fiyat farkı) formülüyle müzayede bittiğinde sabitlenir. Congestion artışının korunması FTR'ı tutana gider. 2025/26'da PJM'de ARR ve self-scheduled FTR congestion'ın yalnız %55.7'sini karşıladı, FTR kârı $2.2 milyar oldu. Yıl sonu fazlası ARR tarafına akar ama bu bir hedge değildir, $762.0 milyon gibi tutarlar dönemden döneme değişir."
  - q: "100 MW ARR'ın 2026/27 hedefi WESTERN HUB'dan DOM'a $10,082,454. Birinci LSE krediyi alır. İkincisi Round 1'de self-schedule eder. Gerçekleşen ortalama fark 8,760 saatte $9.00/MWh ve ρ = 1 olursa ikincisi birinciye göre nerede kalır?"
    choices: ["$2,198,454 geride", "$2,198,454 önde", "Fark yok, ARR kredisi ve FTR bedeli birbirini götürür", "$7,884,000 geride"]
    answer: 0
    why: "Self-schedule'da ARR kredisi ile FTR bedeli birbirini götürür, kalan FTR ödemesi 100 × 8,760 × 9.00 = $7,884,000'dur. Birinci LSE $10,082,454 almıştır. Fark 7,884,000 − 10,082,454 = −$2,198,454. Self-schedule fiyatı sıfırlamaz, gerçekleşen congestion riskini satmamayı seçer. $14.00 olsaydı aynı hesap +$2,181,546 verirdi."
  - q: "Hat kesintisi yüzünden bir saatte congestion geliri $24,000, FTR/TCC hedefleri $30,000. Açığı kim taşır?"
    choices: ["Her yerde hak sahipleri %80 alır", "PJM'de hak sahibi %80 alır, kalan şelaleye girer. NYISO'da TCC sahibi $30,000'in tamamını alır, $6,000 açık iletim sahiplerine gider", "Her iki piyasada da açığı yük öder", "PJM'de iletim sahipleri, NYISO'da TCC sahipleri öder"]
    answer: 1
    why: "Açık aynı: 60 × (500 − 400) = $6,000. PJM'de hak sahipleri saatlik oranlanır, kalan yıl sonunda FTR sahiplerine uplift olur. NYISO'da TCC tam ödenir. Formula N-5, N-6 ve N-7 kesintinin yol açtığı kısmı sorumlu iletim sahibine yazar. Formula N-1 kalanı, bütün iletim sahiplerinin paylaştığı Net Congestion Rents'te bırakır. ISO-NE ve ERCOT'ta başka kurallar vardır."
---

ARR (Auction Revenue Right), iletim hizmeti alan yükün FTR müzayedesi gelirinden pay alma hakkıdır. FTR (Financial Transmission Right) iki nokta arasındaki day-ahead congestion farkını öder. ARR ise aynı yolun müzayede fiyatını öder. Bu ayrım dersin omurgasıdır. Yük congestion öder, bu para hak sahiplerine döner, ama para ile haklar her saat eşleşmez. Hak sahiplerinin hedefi toplanan paradan büyükse eksik fonlama (underfunding), küçükse fazla (surplus) doğar. Tutarlar büyüktür: PJM'de 2025/26'da day-ahead congestion geliri \$5,652.3 milyon, ARR hedefleri \$1,918.1 milyon, ARR sahiplerine giden kalan fazla \$762.0 milyondu. Aylık ilk ödeme oranı ise Mart 2025'te %73.2'ye kadar indi. Bu derste ARR'ın nasıl tahsis edildiğini, nasıl ödendiğini ve açığın hangi piyasada kime yazıldığını rakamla kuruyoruz.

## Nasıl çalışır

Bu ders FTR'ın ödemesini (`ftr-temelleri`) ve müzayedeyi (`sft-muzayede`) biliyor kabul eder. Zincir beş adımdır. PJM üzerinden anlatıyoruz, çünkü en ayrıntılı kuralı o yayınlıyor.

**1. Yük congestion öder.** Hat dolunca yük tarafındaki LMP üretici tarafındakinden yüksek olur. Yükün ödediği, üreticinin aldığından fazladır. Aradaki para congestion rent'tir, yani ISO'nun elinde kalan kiradır.

**2. ARR tahsis edilir.** Planlama yılından önce, PJM'de mart ayında, firm iletim müşterileri ücretsiz ARR alır. ARR bir kaynaktan yük bölgesine MW cinsinden bir yoldur. PJM'de 2026/27 için 131 ana şirket altında 1,626 ARR katılımcısı vardı. Tahsis aşamalıdır:

- Stage 1A: network service peak load'un (NSPL, müşterinin iletim hizmetini belirleyen tepe yük) %60'ına kadar. Uygun firm point-to-point müşterilerinde bu oran %50'dir.
- Stage 1B: NSPL eksi Stage 1A ödülü kadar.
- Stage 2: iki tur. Her turda kalan payın yarısı istenebilir.

Tahsis de bir feasibility testinden geçer. Talepler hattı aşarsa MW kesilir. Stage 1A kesilmez. PJM şebekeyi Stage 1A'yı koruyacak şekilde planlar ve 10 yıl ilerisini NSPL'nin %60'ı ile analiz eder.

**3. ARR sahibi seçim yapar.** İki yol vardır.

- Krediyi al. Yolun Annual FTR Auction fiyatı üzerinden para gelir. Geri kalan congestion riski başkasına satılmış olur.
- Self-schedule et, yani ARR'ı FTR'a çevir. Round 1'de seçilen MW'ın %25'i dört roundun her birinde o roundun fiyatından temizlenir. ARR kredisi ile FTR bedeli eşit olur ve sahibin elinde FTR kalır.

2026/27'de uygun ARR'ların %26.5'i self-schedule edildi. 2025/26'da elde tutulan FTR'ların %3.4'ü self-scheduled idi. İkisi farklı ölçüdür.

**4. Her saat FTR hedefi hesaplanır.** Hedefe target allocation denir. Hedef, MW çarpı iki noktanın day-ahead congestion farkıdır. Saatin parası hedefleri karşılıyorsa herkes tam alır. Karşılamıyorsa pozitif hedefler oranlanır. Negatif hedefli katılımcı her zaman tam öder.

**5. Açık ve fazla şelaleye girer.** Fazla önce açıkları kapatır. Yıl sonunda hâlâ fazla varsa PJM'de ARR sahiplerine gider. Hâlâ açık varsa FTR sahiplerine uplift yazılır. Yani PJM'de açığı FTR sahipleri, fazlayı ARR sahipleri taşır. Fazlanın FTR sahiplerinden ARR sahiplerine geçmesi M28 Rev. 80 ile 2018-06-01'de oldu.

Açığın kaynağı şebeke farkıdır. Müzayede bir şebeke varsaydı, day-ahead başka bir şebekeyle çözüldü. Fizibilite ve gelir yeterliliği teoremi `sft-muzayede` dersindedir. Burada açığın para olarak nereye gittiğine bakıyoruz.

Balancing congestion PJM'de bu havuza girmez. 2017/2018 planlama döneminden beri real-time load artı ihracata yazılır. D.C. Circuit bunu 2018-06-12'de onayladı. Mahkeme FERC'in şu tespitini makul buldu: balancing congestion'ı katmak FTR'ın hedge olarak etkinliğini azaltır.

## Hesap

### 1. Havuz: congestion rent ve target allocation

::: formul
$$CR_h=\sum_{n}\bigl(W_{n,h}-I_{n,h}\bigr)\,\pi^{C}_{n,h}=\sum_{k}\mu_{k,h}\,F^{\max}_{k}$$

$$TA_{f,h}=Q_f\,\bigl(\pi^{C}_{sink,h}-\pi^{C}_{source,h}\bigr)$$
:::

İkinci eşitlik doğrusal programın dualitesidir. Tüm limitlere uyan, kayıpsız bir dağıtım için geçerlidir.

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $CR_h$ | Saatin congestion rent'i, yükün fazla ödediği | \$ | PJM M28 §8.4.2 |
| $W_{n,h}$, $I_{n,h}$ | $n$ düğümünde çekiş ve enjeksiyon | MWh | M28 §8.2.1 |
| $\pi^{C}_{n,h}$ | LMP'nin congestion bileşeni | \$/MWh | M28 §8.4.1 |
| $\mu_{k,h}$ | $k$ kısıtının gölge fiyatı | \$/MWh | LP duali |
| $F^{\max}_{k}$ | $k$ kısıtının limiti | MW | Ağ modeli |
| $Q_f$ | FTR miktarı | MW | Müzayede sonucu |
| $TA_{f,h}$ | Target allocation | \$ | M28 §8.4.1 |

Formül PJM, MISO, SPP, ISO-NE ve NYISO tarifesinde aynı yöndedir. NYISO'nun yayımladığı fiyat dosyaları ters işaret taşır: LBMP eğitim sunumu LBMP = Energy + Loss - Congestion yazar (s. 8, 32), EIA'in day-ahead bölge fiyatı kopyası da bunu doğrular. Bkz. `ftr-temelleri` dersi. ERCOT'ta piyasa izleyicisi CRR'ı sink ile source arasındaki day-ahead fiyat farkını ödeyen hak olarak anlatır. Protocols §7 açılmadı.

### 2. ARR tahsisi: aşama sınırları ve oranlama

PJM'de $N$ tepe yüklü network müşterisi için sınırlar şöyledir.

::: formul
$$\sum ARR^{1A}\le 0.6\,N,\qquad \sum ARR^{1B}\le N-\sum ARR^{1A},\qquad ARR^{2,\text{tur}}\le\tfrac12\Bigl(N-\sum ARR^{1}\Bigr)$$

$$a_i=F\times\frac{R_i}{\sum_j R_j}\times\frac{1}{e_i}$$
:::

Oranlama formülünün anlamı basittir. Kapasiteyi talep edilen MW payına göre böl, sonra MW'a çevirmek için etkiye böl. Akış payı talep payına eşit olur.

MISO aynı işi ağırlıklı en küçük kareler cezasıyla yapar. Kesinti $r_i$ iken:

::: formul
$$\min_{r}\ \sum_i\frac{r_i^{2}}{R_i}\quad\text{öyle ki}\quad\sum_i e_i\,r_i\ge\sum_i e_iR_i-F$$
:::

MISO cezayı, MW kesintisinin karesinin ilk ARR MW'ına bölümü olarak verir (BPM-004 Exhibit 8-3). Kısıt, tek bir hat için feasibility testidir.

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $N$ | Network service peak load | MW | M06 §4.2-4.5 |
| $ARR^{1A}$, $ARR^{1B}$ | Stage 1 ödülleri | MW | M06 §4.2-4.5 |
| $ARR^{2,\text{tur}}$ | Stage 2'nin bir turundaki talep sınırı | MW | M06 §4.2-4.5 |
| $a_i$ | Oranlanmış ödül. PJM'de 0.1 MW'a yuvarlanır | MW | M06 §4.2-4.5, s.30 |
| $F$ | Hattın kapasitesi | MW | M06 s.30 |
| $R_i$ | Talep | MW | M06 s.30 |
| $e_i$ | Talebin hat üzerindeki MW başına etkisi | boyutsuz | M06 s.30 |
| $r_i$ | MISO'da talepten yapılan kesinti | MW | BPM-004 Appendix B §8.1.3 |

### 3. ARR settlement

ARR hedefi her round için müzayede fiyatından hesaplanır, sonra paylaşılır.

::: formul
$$TA^{ARR}=\sum_{r=1}^{R}\frac{q}{R}\,\bigl(P_{d,r}-P_{s,r}\bigr)$$

$$\text{Credit}_i=\begin{cases}TA_i&TA_i<0\\ \kappa\,TA_i&TA_i>0\end{cases}\qquad\kappa=\min\Bigl(1,\ \frac{A-\sum_{j:TA_j<0}TA_j}{\sum_{j:TA_j>0}TA_j}\Bigr)$$

$$A_d=\frac{R^{m}}{D^{m}}+\frac{R^{a}}{D^{p}}+\frac{R^{lt}}{D^{p}}$$
:::

MISO'da ARR fiyatı, FTR'a çevrilen MW'ın round fiyatı ile çevrilmeyen MW'ın üç roundluk eşit ağırlıklı ortalamasının karışımıdır.

::: formul
$$P=\frac{\sum_iP_iX_i+\bigl(X-\sum_iX_i\bigr)\sum_jP_j/3}{X}$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $q$ | ARR miktarı | MW | M06 §2.2 |
| $R$ | Round sayısı, PJM'de 4 | adet | M06 §2.2 |
| $P_{d,r}$, $P_{s,r}$ | Sink ve source'un $r$ roundundaki Annual FTR obligation nodal fiyatı | \$/MW | M06 §2.2 |
| $\kappa$ | ARR ödeme oranı | boyutsuz | M28 §17.1 |
| $A$, $A_d$ | Dönemin ve günün net müzayede geliri | \$ | M28 §16.4 |
| $R^{m}$, $R^{a}$, $R^{lt}$ | Aylık, yıllık ve Long Term müzayede net geliri | \$ | M28 §16.4 |
| $D^{m}$, $D^{p}$ | Aydaki ve planlama dönemindeki gün sayısı | gün | M28 §16.4 |
| $P$ | MISO'da MW başına ARR fiyatı | \$/MW | BPM-004 §6.2 |
| $P_i$, $X_i$ | $i$ roundunun fiyatı ve o roundda çevrilen MW | \$/MW, MW | BPM-004 §6.2 |
| $X$ | Toplam ARR MW | MW | BPM-004 §6.2 |

Negatif hedefler tam tahsil edilir, pozitif hedefler oranlanır. M06 §8.2 settlement'ın günlük, M28 §17.1 aylık yapıldığını yazar. İki manuel kelimede ayrışır. MISO'da kalan yıllık müzayede geliri, nomination cap ile sahip olunan ARR MW arasındaki boşluk oranında Stage 2'ye uygun sahiplere gider.

### 4. FTR fonlama: saat, ay, planlama yılı

PJM'de her saat için:

::: formul
$$A_h=CR^{DA}_h+JOA^{DA}_h-\sum_{p:TA_{p,h}<0}TA_{p,h}$$

$$\rho_h=\min\Bigl(1,\ \frac{\max(A_h,0)}{\sum_{p:TA_{p,h}>0}TA_{p,h}}\Bigr)$$

$$\text{Credit}_{p,h}=\begin{cases}TA_{p,h}&TA_{p,h}<0\\ \rho_h\,TA_{p,h}&TA_{p,h}>0\end{cases}\qquad\text{Deficiency}_{p,h}=TA_{p,h}-\text{Credit}_{p,h}$$

$$\sum_kTA_k-CR=\sum_l\mu_l\bigl(Hy^f-F^{DA}\bigr)_l$$
:::

Son satır açığın nedenidir. Açık, gölge fiyat çarpı müzayedenin varsaydığı akış ile day-ahead limiti arasındaki MW farkıdır.

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $CR^{DA}_h$ | Implicit ve explicit day-ahead congestion charge'ları | \$ | M28 §8.4.2 |
| $JOA^{DA}_h$ | MISO ve NYISO ile market-to-market anlaşmasının yalnız day-ahead değeri. Real-time değer balancing congestion'a gider | \$ | M28 §8.4.2, §8.4.5 |
| $TA_{p,h}$ | Katılımcı $p$'nin saatlik net hedefi | \$ | M28 §8.4.1 |
| $A_h$ | Pozitif hedeflere dağıtılacak para | \$ | M28 §8.4.2 |
| $\rho_h$ | Saatin ödeme oranı (payout ratio) | boyutsuz | M28 §8.4.3 |
| $\text{Deficiency}_{p,h}$ | Ödenmeyen hedef | \$ | M28 §8.4.3 |
| $H$ | Kaydırma faktörü (PTDF) matrisi | MW/MW | Hogan 2002, s.28 |
| $y^f$ | Hakların ima ettiği net enjeksiyonlar | MW | Hogan 2002, s.28 |
| $\mu_l$, $F^{DA}$ | $l$ hattının gölge fiyatı ve day-ahead limiti | \$/MWh, MW | Hogan 2002, s.28 |

Saat bittikten sonra M28 §8.4.2-8.4.4 ve M06 §8.4-8.5 şu sırayı uygular:

1. Diğer saatlerin fazlası ve ARR hedefinden artan müzayede geliri, o ayın eksiklerini oransal öder.
2. Kalan, planlama döneminin önceki eksiklerini oransal öder.
3. Kalan sonraki aya taşınır.
4. Yıl sonunda fazla, ARR eksiklerini öder.
5. Kalan, net pozitif hedefli ARR sahiplerine gider.

Yıl sonunda hâlâ ödenmeyen tutar transmission rights uplift olur. Net pozitif hedefe göre FTR sahiplerine yazılır. Net negatif sahipler "her zaman" hedefinin %100'ünü öder. Aylık toplam fazla negatifse Day-Ahead Operating Reserve'e pozitif charge olarak yazılır.

### 5. Piyasalar nasıl ayrışır

| Piyasa | ARR | Havuz ve adım | Açığı kim taşır | Fazla nereye | Son veri |
|---|---|---|---|---|---|
| PJM | Var | DA congestion, negatif hedefler, artan müzayede geliri. Saat, ay, yıl | FTR sahipleri, uplift ile | ARR sahipleri | 2025/26: \$762.0 milyon ARR sahiplerine |
| MISO | Var. Registered entitlement, Stage 1A long-term, Stage 1B, Stage 2. Fizibil olmayan Stage 1A tutulur, uplift ile ödenir | DA congestion, obligation charge, JOA. Saat, ay, takvim yılı | FTR sahipleri, dönem hedefi oranında | Sonraya taşınır, yıl sonunda ödenmemiş sahiplere | 2025 tam fonlu. Ocak ve aralık açıklarını fazlalar kapattı |
| SPP | Var. Doğrulanmış firm iletim hizmeti olan müşterilere yıllık ve aylık tahsis | TCR adıyla. "TCR instruments will be fully funded in each hour" | TCR sahipleri, saatlik TCR tutarlarının mutlak değeri oranında günlük uplift | Önce ayın, sonra yılın uplift'ini geri öder. Kalan, ARR nomination cap sahiplerine gider | 2025: TCR funding %85, hedef %90-100, açık \$358 milyon, ARR funding %128 |
| NYISO | Yok. Müzayede geliri Net Auction Revenue ile iletim sahiplerine gider | Congestion Rents, saatlik, aylık netleşir | İletim sahipleri. TCC tam ödenir | İletim sahipleri | 2025: net \$31 milyon fazla (\$62 milyon fazla, \$31 milyon açık), TCC müzayede gelirine göre dağıtıldı |
| ISO-NE | Var. Her ayın net müzayede geliri ARR'lara gider. ARR'lar çoğunlukla congestion ödeyen yüktedir | DA ve RT congestion geliri ile negatif hedefler. Ay, sonra takvim yılı | FTR sahipleri, oransal. Ödenmeyen faiziyle yıl sonunu bekler | "the entities who paid Congestion Costs" | 2025 tam fonlu, \$8 milyon fazla |
| ERCOT | Yok. CRR geliri CARD ile yüke gider. NOIE'lere PCRR verilir | DAM congestion rent, balancing account. Aylık | Önce etkilenen tesiste üretici konumunda biten CRR'lar, sonra pozitif CRR'lara oransal charge | Eski kısa ödemeler, \$10 milyon tavanlı fon, kalan LSE'ler | 2025: yaklaşık \$293 milyon fazla, son kısa ödeme Kasım 2020, deration'lar \$33 milyon kesti, fonlama yaklaşık %99 |
| CAISO | Okunmadı | Okunmadı | Okunmadı | Okunmadı | Tarife sitesi açılmadı |

ERCOT'ta CARD, CRR müzayede gelirini paylaştırır. Bölgeler arası kısmı system load ratio share ile, bölge içi kısmı aylık coincident peak'teki zonal pay ile dağıtılır. PCRR, perakende rekabetinden önceki üretim mülkiyeti ya da sözleşmesine dayanarak Non-Opt-In Entity'lere (NOIE) verilen CRR'dır. ERCOT Protocols §7 açılmadığı için bu satır piyasa izleyicisi raporuna dayanır.

MISO'da aynı mantık settlement kodlarıyla yazılır:

::: formul
$$\text{FTR\_FFG\_HR}=\text{AO\_FTR\_TARG\_CR}+\text{FTR\_PTP\_OBL\_CHARGE}-\text{FTR\_HR\_ALC\_HR}$$
:::

`FTR_GUL_HR` bunun negatifidir. FFG full funding guarantee, GUL uplift'tir.

NYISO'nun açık formülü, yukarıdaki kimliğin tarifedeki halidir. Formula N-5 her bağlayıcı kısıtın kalanını verir:

::: formul
$$DCR_{a,h}=\text{ShadowPrice}_{a,h}\times\Bigl[\bigl(FLOW_{a,h,DAM}-FLOW_{a,h,TCC\,Auction}\bigr)+S_{a,h}\,\bigl(\text{UprateDerate}_{a,h}+\text{UnsoldCapacity}_{a,h}\bigr)\Bigr]$$
:::

İki akış da satılmış TCC'lerin akışıdır, day-ahead programının değil. Birincisi day-ahead kaydırma faktörlerini, ikincisi müzayede şebekesinin faktörlerini kullanır. Bu yüzden devreden çıkan hat ilk parantezde, değişen rating $\text{UprateDerate}$ teriminde görünür. Kısıtı gevşetmek maliyeti düşürecekse gölge fiyat negatiftir ve işaret çarpanı $S_{a,h}$ −1 olur. Negatif $DCR$ sorumlu iletim sahibine yazılan açık bedelidir, pozitif $DCR$ ona yapılan ödemedir. Belirlenmiş eşiğin altındaki kalanlar sıfır sayılır ve Net Congestion Rents'te kalır.

## Örnek

::: ornek
**Örnek 1: temsili. Havuz ve fazla satılan defter.** Üç bara, eşit reaktans. G1 bara 1'de \$20, en çok 400 MW. G2 bara 2'de \$45, en çok 300 MW. Yük 300 MW, bara 3'te. Hat 1-3 limiti 120 MW. Bara 3'e kaydırma faktörleri 2/3 ve 1/3. Program HiGHS ile çözüldü.

1. Dağıtım: G1 60 MW, G2 240 MW. $\mu=75$ \$/MWh.
2. LMP: bara 1 \$20, bara 2 \$45, bara 3 \$70.
3. Yük öder: 300 × 70 = \$21,000. Üreticiler alır: 60 × 20 + 240 × 45 = \$12,000.
4. Rent: \$9,000. Sağlama: 75 × 120 = \$9,000.

Şimdi iki FTR defteri deneyelim.

| Defter | 1→3 | 2→3 | Hat akışı | Hedef | $\rho$ | Sonuç |
|---|---:|---:|---:|---:|---:|---|
| Fizibil | 100 MW, \$5,000 | 80 MW, \$2,000 | 93.33 MW | \$7,000 | 1 | Fazla \$2,000 |
| Fazla satılmış | 150 MW, \$7,500 | 120 MW, \$3,000 | 140 MW | \$10,500 | 0.8571 | Açık \$1,500 |

İkinci defterde krediler \$6,428.57 ve \$2,571.43 olur. Açık formülü de aynı sonucu verir: 75 × (140 − 120) = \$1,500. Şebekenin taşıyabileceğinden fazla hak satmak eksik fonlamayı doğurur.
:::

::: ornek
**Örnek 2: PJM'in Exhibit 1'i, sonra aynı girdi MISO kuralıyla.** Önce aşama sınırı: NSPL 100 MW. Stage 1A en çok 60 MW. Stage 1A 60 MW ise Stage 1B en çok 40 MW. Stage 1 toplamı 70 MW ise Stage 2'nin her turu (100 − 70) / 2 = 15 MW.

Şimdi oranlama. Hat limiti 50 MW. İki talep, 200'er MW. Etkiler 0.50 ve 0.25. İstenen akış 150 MW, limit 50 MW.

PJM:

1. Talep #1: 50 × (200/400) × (1/0.50) = 50 MW.
2. Talep #2: 50 × (200/400) × (1/0.25) = 100 MW.
3. Akış: 25 + 25 = 50 MW.

MISO. Amaç $(r_1^2+r_2^2)/200$, kısıt $0.5r_1+0.25r_2\ge100$:

1. Birinci derece koşullar $r_1=2r_2$ verir.
2. $1.25r_2=100$, yani $r_2=80$, $r_1=160$.
3. Ödüller 40 MW ve 120 MW. Akış: 20 + 30 = 50 MW.

Şebeke aynı, talepler aynı, ama MW başka müşteriye gidiyor. Solver da aynı sonucu verdi.
:::

::: ornek
**Örnek 3: gerçek fiyatlar, PJM 2026/27.** 100 MW ARR, WESTERN HUB'dan DOM'a, 24 saat obligation fiyatları. Yol anlatım için seçildi, gerçek bir tahsis değil. Fiyatlar PJM'in dört round dosyasından, 2026-12-28'de okundu.

| Round | DOM \$/MW | WESTERN HUB \$/MW | Fark \$/MW | 25 MW için \$ |
|---:|---:|---:|---:|---:|
| 1 | 213,854.85 | 112,731.45 | 101,123.40 | 2,528,085.00 |
| 2 | 215,185.00 | 113,569.00 | 101,616.00 | 2,540,400.00 |
| 3 | 216,500.34 | 117,717.35 | 98,782.99 | 2,469,574.75 |
| 4 | 221,222.89 | 119,447.12 | 101,775.77 | 2,544,394.25 |

1. Her round 100/4 = 25 MW sayılır.
2. Hedef: 25 × (101,123.40 + 101,616.00 + 98,782.99 + 101,775.77) = \$10,082,454.
3. 8,760 saatte MWh başına: \$11.51.
4. Self-schedule: sahip her roundda 25 MW'ı aynı fiyattan alır, \$10,082,454 öder. $\kappa=1$ iken ARR kredisi ile FTR bedeli birbirini götürür, elde FTR kalır.

Seçimin değeri yıl sonunda ortaya çıkar. Aşağıdaki gerçekleşen farklar temsilidir.

| Gerçekleşen ortalama fark | $\rho$ | FTR ödemesi | ARR kredisine göre |
|---:|---:|---:|---:|
| \$14.00/MWh | 1 | \$12,264,000 | +\$2,181,546 |
| \$9.00/MWh | 1 | \$7,884,000 | −\$2,198,454 |
| \$14.00/MWh | 0.90 | \$11,037,600 | +\$955,146 |
:::

::: ornek
**Örnek 4: temsili. ARR oranlaması ve MISO fiyatı.** PJM biçimiyle hedefler +\$100, +\$80, −\$30. Net müzayede geliri \$120.

1. $\kappa=\min(1,\ (120+30)/180)=0.8333$.
2. Krediler \$83.33, \$66.67, −\$30.
3. Eksik \$30, yıl sonu fazlasını bekler.

MISO'nun örneği: toplam 150 MW, roundlarda fiyat \$1,000, \$2,000, \$3,000, her roundda 20 MW çevriliyor, 90 MW çevrilmiyor. $P=(20,000+40,000+60,000+90\times2,000)/150=$ \$2,000/MW. Çevrim dengesizse sonuç değişir. 60 MW yalnız Round 1'de çevrilirse $(60\times1,000+90\times2,000)/150=$ \$1,600/MW olur.

Gerçek ölçek, PJM 2026/27. Annual FTR Auction net geliri \$3,755.8 milyon, günlüğü 3,755.8 / 365 = \$10.290 milyon. Bölge dosyasındaki ARR kredileri toplamı \$3,818.8 milyon, günlüğü \$10.462 milyon. Bu dosya toplamını hedef sayarsak günde yaklaşık \$0.173 milyonu aylık ve Long Term gelir kapatmalıdır. Bu benim okumamdır, kaynak böyle bir uzlaştırma yapmıyor. Benzer bir kenar Temmuz 2025'te açığa döndü. PJM residual ARR'ları ay ay öder ve bunların hedefi \$23.2 milyona sıçradı. Toplam ARR hedefi \$179,150,126, müzayede geliri \$178,920,600 oldu, \$229,526 ödenmemiş kaldı. Kayıtlardaki ilk aylık ARR eksiğiydi ve dönem sonunda congestion fazlası onu kapattı.
:::

::: ornek
**Örnek 5: temsili. PJM şelalesi, baştan sona.** Bir saat. Day-ahead congestion \$24,000. Net hedefler: P +\$24,000, Q +\$10,000, R −\$4,000.

1. $A_h=24,000-(-4,000)=$ \$28,000.
2. Pozitif hedefler \$34,000, $\rho=0.8235$.
3. Krediler: P \$19,764.71, Q \$8,235.29, R −\$4,000.
4. Eksikler: P \$4,235.29, Q \$1,764.71, toplam \$6,000.
5. Sağlama: pozitif hedeflere çıkan \$28,000, havuza giren 24,000 + 4,000 = \$28,000.

Ay sonu, 1. kademe. Diğer saatlerin fazlası \$3,500, artan müzayede geliri \$1,000, toplam \$4,500. P \$3,176.47, Q \$1,323.53 alır. İkisinin de oranı %95.59 olur. \$1,500 ödenmemiş kalır.

Sonraki ay iki yol vardır. İkisinde de o ayın kendi eksiği \$2,000.

| Adım | Fazla bol | Fazla az |
|---|---:|---:|
| Ayın fazlası | \$9,000 | \$1,000 |
| 1. kademe: ayın eksiği | \$2,000 ödenir, \$7,000 kalır | \$1,000 ödenir, \$0 kalır |
| 2. kademe: önceki eksik \$1,500 | \$1,500 ödenir, \$5,500 kalır | Ödenemez |
| 3. kademe: taşınan | \$5,500 | \$0 |
| Yıl sonu 4. kademe: ARR eksiği \$1,800 | \$1,800 ödenir, \$3,700 kalır | Ödenemez |
| Yıl sonu 5. kademe | \$3,700 ARR sahiplerine | \$0 |
| Ödenmemiş FTR eksiği | \$0 | \$2,500 |

Fazla az yolunda \$2,500 uplift olur. Yıl boyu net pozitif hedefleri P \$600,000, Q \$400,000 ise P \$1,500, Q \$1,000 öder, yani hedefin %0.25'i. Açık, hak sahiplerinin içinde kalır.
:::

::: ornek
**Örnek 6: temsili. Aynı açık, başka piyasalar.** Hattın limiti düşürüldü (derating). A→C 600 MW, B→C 300 MW, 500 MW limitle satıldı. Day-ahead limiti 400 MW'a düştü, LMP'ler 20, 40, 60 kaldı. Hedefler \$30,000, rent 60 × 400 = \$24,000. Açık \$6,000, oran %80. Formül sağlaması: 60 × (500 − 400) = \$6,000.

| Piyasa | Hesap | Sonuç |
|---|---|---|
| PJM | $\rho=0.80$, kalan şelale | Hak sahipleri %80 alır, açık sonraki kademelere girer |
| MISO, başka rakamlar | Hedefler A \$12,000, B \$8,000, fon \$15,000 | `FTR_HR_ALC` \$9,000 ve \$6,000. `FTR_FFG` +\$3,000 ve +\$2,000. `FTR_GUL` −\$3,000 ve −\$2,000 |
| NYISO | Rents 24,000 − TCC 30,000. N-5: TCC akışı iki şebekede de 500 MW, derating −100 MW ve $S=-1$, yani −60 × [0 + 100] = −\$6,000 | TCC tam ödenir. Sorumlu iletim sahibine \$6,000 yazılır, Net Congestion Rents sıfır olur. Sorumlu bir sahip olmasaydı −\$6,000'i bütün sahipler paylaşırdı |
| ISO-NE, başka rakamlar | 900,000 − 100,000 + 50,000 = \$850,000, pozitif hedef \$1,000,000 | Ay için %85. Kalan %15 yıl sonunu faiziyle bekler |

MISO'da hedefler önce saat içinde garanti edilir, uplift aynı saatte karşılar. Fark sonra çıkar, çünkü aylık ve yıllık uplift dönem hedefi oranında yeniden dağıtılır. MISO bunun bir katılımcıya aldığından fazla maliyet yükleyebileceğini yazar.
:::

::: ornek
**Örnek 7: gerçek veri. PJM'in iki yılı.** ARR hedefleri monitörün Table 13-10'undan, kalanı Table 13-47 ve 13-48'inden, \$ milyon.

| Kalem | 2024/25 | 2025/26 |
|---|---:|---:|
| ARR hedefleri, yıllık ve residual | 1,468.7 | 1,918.1 |
| FTR müzayede geliri | 1,664.9 | 2,158.1 |
| Hourly congestion geliri | 2,494.9 | 5,652.3 |
| Net FTR hedefleri | 2,731.0 | 5,130.3 |
| Ödeme, congestion ve ARR fazlası ile | %98.8 | %100.0 |
| Kalan eksik | 39.9 | 0 |
| ARR sahiplerine kalan fazla | 0 | 762.0 |

2025/26'yı yeniden kuralım.

1. Congestion fazlası: 5,652.3 − 5,130.3 = 522.0. Monitör \$522.1 milyon yazıyor.
2. Müzayede fazlası: 2,158.1 − 1,918.1 = 240.0. Monitör \$239.9 milyon yazıyor, fark yuvarlamadır. İkisinin toplamı \$762.0 milyonu verir.
3. ARR sahiplerine toplam: 1,918.1 + 762.0 = 2,680.1, hedefin %39.7 üstü.

2024/25'te işaret döner. Congestion 2,494.9 − 2,731.0 = −236.1, müzayede 1,664.9 − 1,468.7 = +196.2. Toplam −39.9, yayınlanan kalan eksiğin tam kendisi. Bu eksik FTR sahiplerine uplift olarak yazıldı.

Yıl ortalaması ayları gizler. Aylık ilk ödeme oranı Mart 2025'te %73.2, Mart 2026'da %86.2 idi. Ocak 2026'da Winter Storm Fern sırasında gelir \$1,359.7 milyon, hedef \$996.0 milyondu. Fark \$363.7 milyon fazla, oran 1.365. PJM'in 2026-10-28 raporuna göre Eylül 2026'da ödeme %88 (−\$57.4 milyon), 2026/27 yıl içi %100 (+\$279.1 milyon).
:::

::: dikkat
**ARR congestion ödemez.** ARR sahibi müzayede fiyatını alır, gerçekleşen congestion'ı değil. Hedef müzayedeyle sabitlenir. Congestion yükselirse artış FTR sahibine gider. PJM monitörüne göre 2025/26'da ARR ve self-scheduled FTR congestion'ın %55.7'sini karşıladı, birikimli 2011/12'den beri %65.7. Aynı dönemde FTR kârı \$2.2 milyardı, finansal şirketlerin payı \$1,578.4 milyon, fiziksel taraflarınki \$595.3 milyondu. Fon tamamen dolu olabilir ve yük yine de korunmamış olabilir.
:::

::: dikkat
**Kesinti portföye bağlıdır.** PJM oranı katılımcının net saatlik hedefine uygular. Örnek 5'in $\rho$ değeriyle, net +\$10,000 tutan sahip \$1,764.71 kesinti yer. Aynı yolu −\$8,000'lik bir pozisyonla netleşmiş tutan sahip +\$2,000 üzerinden \$352.94 yer. Rakamlar temsilidir.
:::

::: dikkat
**Monitör tablosunu ham okuma.** Table 13-47 ARR hedeflerini 1,448.1 ve 1,885.5 yazar, Table 13-10'daki 1,468.7 ve 1,918.1'den düşük. Bunları müzayede gelirinden çıkarırsan 216.8 ve 272.6 bulursun, gerçek fazla olan 196.2 ve 239.9'u değil. Table 13-10 residual ARR hedeflerinin tamamını içerir ve sonucu yalnız onun toplamları kurar. 2024/25 sütununda ikinci bir tuzak var: basılı "Positive" ve "FTR Target Allocations" satırları yer değiştirmiş görünüyor. 3,304.4 − 573.4 = 2,731.0 ve Table 13-48 toplamı 2,731.0. Basılı %75.5 congestion payout'u 2,494.9 / 3,304.4'tür, net tabanda %91.35 olur. 2025/26'da 6,530.4 − 1,400.2 = 5,130.2, basılı 5,130.3 ise yuvarlamadır. Bu bizim aritmetik okumamızdır, monitörden teyit alınmadı.
:::

Bir tartışma açık kalıyor. Monitör çerçeveye karşı çıkar. Müzayede gelirini istekli alıcıların belirlediğini, bu yüzden hepsinin ARR sahiplerine ait olduğunu ve hiçbir kısmının "surplus" sayılamayacağını savunur. "Target allocations are not congestion" diye ekler. Ona göre hedef bir vaattir, congestion ise yükün ödediği paradır. Monitör 2025/26 için yükün \$2.2 milyar eksik karşılandığını söyler. Congestion'ın %90.0'ı yük bölgesi dışındaki kısıtlardan geldi, ARR MW'ının yalnız %21.4'ü bölge dışından başlıyor. Karşı görüşte aynı monitör piyasa yapısını rekabetçi sayar ve kârlar dalgalıdır: finansal şirketler 2023/24'te \$227 milyon, 2025/26'da \$1.58 milyar kazandı. Bu sayılar tek bir kurumun raporundan gelir.

### 2025 ve 2026'da neler değişti

| Tarih | Değişiklik | Durum |
|---|---|---|
| Temmuz 2025 | PJM'de ARR funding ilk kez eksik kaldı | Planlama döneminde kapandı |
| Kasım 2025 | ERCOT NPRR 1288 çok aylık blok alımları bitirdi | Yürürlükte |
| Haziran 2026 | M06'ya göre PJM'in eski off-peak FTR'ları bu tarihe kadar bitiyor. Yerine daily off-peak ve weekend on-peak geliyor | M06 §6.1 |
| 2026/27 | Annual FTR Auction net geliri \$3,755.8 milyon, önceki yıl \$1,895.3 milyon | Yaklaşık iki katı |
| Haziran-Eylül 2026 | Yılın ARR hedefleri \$3,809.3 milyon, müzayede geliri \$4,042.8 milyon. Dönem şimdi bitse ARR sahiplerine \$280.2 milyon giderdi | IMM Q3 2026, dönem sürüyor |
| 2026-07-31 | MISO BPM-004 r29, §4.10.8.2 base-loading açıklaması güncellendi | Yürürlükte |
| 2026-09-24 | PJM M06 Rev. 35, ER22-2110 dosyasına uyum metni | Yürürlükte |
| Öneri | MISO monitörü yıllık müzayedenin payını %90'dan yaklaşık üçte bire indirmeyi öneriyor | Kural değil, öneri |

## Laboratuvar

"Oran fonlamadan gelsin" önayarını seç, day-ahead geliri \$24,000'den aşağı çek ve $\rho$ ile şelalenin kalan açığını izle.

{{lab:ftr-getirisi}}

## Veride nerede görürsün

::: veri
| Sistem | Rapor ya da feed | Alan |
|---|---|---|
| PJM FTR sayfası | `2026-2027-1a-mw-and-nspl.xlsx`, `2026-2027-annual-arr-bids.xlsx`, `2026-2027-stage-1-resources-by-zone.xlsx`, `2026-2027-stage-1a-over-allocation.xlsx`, `2026-2027-facilities-loaded-95-percent-after-stage-1.xlsx` | Tahsis girdileri |
| PJM FTR sayfası | `2026-2027-annual-auction-round-{1..4}-results.xlsx` | `Obligation Nodal Prices RD n`, sütun 24H. ARR hedefi buradan kurulur |
| PJM FTR sayfası | `2026-2027-nspl-arr-credits-zonal.xlsx` | `Zone Name`, `NSPL MW`, `ARR Credit $ (Physical)`, `ARR Credit $ (Residual)`, `Total ARR Credit $`. 2026/27 toplam \$3,818.8 milyon. DOM \$1,482.7 milyon, 24,678.1 MW üzerinde, peak MW başına yaklaşık \$60,080 |
| PJM fatura | M28 fatura satırları | Transmission Congestion Credits, FTR Auction charge ve credit, ARR credit, Transmission Congestion (Day-ahead) charges, (Balancing) charges |
| PJM monitörü | State of the Market §13 | Table 13-47 ve 13-48: hedef, gelir, ödeme, kalan fazla ve eksik |
| PJM operasyon raporu | Market Operations Report, 2026-10-28, slayt 48 | Aylık ve yıl içi FTR funding |
| MISO | Settlement statement | `FTR_HR_ALC`, `FTR_FFG`, `FTR_GUL`. Monitör raporu Figure 28 |
| SPP | Settlement charge type'ları | `TcrFundHrlyAmt`, `TcrUpliftDlyAmt`. MMU funding tabloları |
| ISO-NE | `cong-rev-summary` | Congestion geliri özeti |
| ERCOT | Monitör raporu | Figure 43 |

"Residual" bu dosyada residual metered load'un sink bölgesi olması demektir, residual ARR demek değildir.
:::
