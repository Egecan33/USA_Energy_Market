---
id: artik-paralar
track: uzlasma
title: "Artan para nereye gider: rant, kayıp fazlası, nötrlük"
minutes: 30
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
sources:
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 104 (yürürlük 2026-03-01)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§8.1, §8.2.1, §8.4.2 ile §8.4.6, s. 89-97 (tıkanıklık); §9.4, s. 106 (kayıp)"
  - title: "PJM Manual 6: Financial Transmission Rights, Rev. 35 (yürürlük 2026-09-24)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§8.3 (Target Allocation), §8.4, §8.5"
  - title: "PJM Manual 29: Billing"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "Fatura satırları"
  - title: "MISO MS-OP-029 Market Settlements r59 (2026-07-01), BPM-005 r29 paketi içinde"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "C.1, C.7, C.8, D.2 (s. 194-202), D.13 (s. 253-261), D.13.1.5"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1 (2026-09-18)"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.14 ile §2.6.18, §2.7.20, §2.10 (s. 784)"
  - title: "NYISO OATT (PDF tarihi 2026-10-29)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "§6.1.8 Rate Schedule 1, §16.2.1.2, Att. N §20.2.1, §20.2.4.1, §20.2.5"
  - title: "ISO-NE Tariff Section III, Market Rule 1 (yürürlük 2026-11-01)"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.3.2.1(j)-(m), III.5.2.5, III.5.2.6"
  - title: "Hogan, Financial Transmission Right Formulations (2002-03-31)"
    url: "https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf"
    section: "s. 28, revenue adequacy"
  - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "Tablo 13-47, 13-48; s. 961, 1015"
  - title: "Monitoring Analytics, PJM State of the Market 2025, Section 11"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "Tıkanıklığın tanımı (izleme birimi görüşü)"
  - title: "D.C. Circuit, Case 17-1101, memorandum (2018-06-12)"
    url: "https://media.cadc.uscourts.gov/judgments/docs/2018/06/17-1101-1735492.pdf"
    section: "Balancing congestion'ın FTR fonundan çıkarılması"
  - title: "MISO IMM, 2025 State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. 53, FTR fonlaması"
  - title: "NYISO IMM, 2025 State of the Market Report (2026-05)"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "TCC fazla ve açıkları"
  - title: "ERCOT IMM, 2025 State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 67-69, CRR fonlaması (kural metni değil, izleme birimi özeti)"
  - title: "SPP MMU, 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "TCR ve ARR fonlaması; s. 15, 19 (RNU)"
  - title: "BPA EIM 101 Workshop (2018-09-13)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 77, offset kalemleri (ikincil kaynak)"
  - title: "CAISO, CRR Auction Efficiency Track 1B sunumu (yalnız arama özeti)"
    url: "https://www.caiso.com/Documents/Presentation-CongestionRevenueRightsAuctionEfficiencyTrack1B.pdf"
    section: "Kısıt bazında açık dağıtımı (ikincil kaynak)"
  - title: "gridstatus, pjm.py"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py"
    section: "PJM alan adları (istemci kodu, ikincil kaynak)"
  - title: "gridstatus, nyiso.py"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "NYISO congestion işareti (istemci kodu, ikincil kaynak)"
quiz:
  - q: "Kayıpsız bir saatte tek kısıt bağlı: gölge fiyat 40 dolar/MWh, limit 250 MW. Yük 30,000 dolar ödüyor. Üreticilere toplam ne ödenir?"
    choices: ["10,000 dolar", "20,000 dolar", "30,000 dolar", "Bilmek için tüm düğüm fiyatları gerekir"]
    answer: 1
    why: "Rant $\\mu F$ eder: 40 × 250 = 10,000 dolar. Rant, yükün ödediği ile üreticinin aldığının farkıdır, yani üreticiler 30,000 − 10,000 = 20,000 dolar alır. Kayıpsız ve kısıt limitindeyken özdeşlik tek başına yeter, düğüm fiyatlarını bilmek gerekmez."
  - q: "FTR portföyünün tek bağlı hat üzerindeki toplam akışı 150 MW, DA limiti 120 MW, gölge fiyat 75 dolar/MWh. Negatif target yok. Target'ı 4,500 dolar olan bir FTR sahibi PJM'de o saat kaç dolar kredi alır?"
    choices: ["4,500", "3,600", "3,750", "2,880"]
    answer: 1
    why: "Toplam target = 75 × 150 = 11,250 dolar. Rant = 75 × 120 = 9,000 dolar. Oran 9,000 / 11,250 = 0.80. Kredi 4,500 × 0.80 = 3,600 dolar. Açığın kaynağı nettir: 75 × (150 − 120) = 2,250 dolar, yani satılan akışın ağın taşıdığını aşan kısmı."
  - q: "PJM saati: DA congestion charge 8,000 dolar, pozitif target toplamı 12,000 dolar, negatif target toplamı −2,000 dolar. JOA yok. Pozitif target'lara ödeme oranı nedir?"
    choices: ["0.6667", "0.8000", "0.8333", "1.0000"]
    answer: 2
    why: "Negatif target'lı sahip ödeme yapar ve bu para fona girer: $A_h$ = 8,000 − (−2,000) = 10,000 dolar. Oran 10,000 / 12,000 = 0.8333. 0.6667 negatif target'ı unutur. 0.80 fonu 8,000 dolarda tutup net target'a böler, oysa kural pozitif target'ları paydada ayrı tutar."
  - q: "DA rantı 10,000 dolar, pozitif target toplamı 10,000 dolar. RT'de bir hat derate oluyor ve real-time congestion geliri −1,200 dolar çıkıyor. Bu 1,200 doları PJM'de ve ISO-NE'de kim taşır? Ayı tek saat say."
    choices: ["İkisinde de FTR sahipleri", "İkisinde de yük", "PJM'de RT yük ve ihracat, oran 1.00. ISO-NE'de FTR sahipleri, oran 0.88", "PJM'de FTR sahipleri, oran 0.88. ISO-NE'de RT yük ve ihracat, oran 1.00"]
    answer: 2
    why: "PJM balancing congestion'ı FTR fonuna sokmaz, real-time yük artı ihracata dağıtır, bu yüzden FTR'ler 1.00 ile ödenir. ISO-NE RT congestion gelirini aylık FTR havuzuna ekler: (10,000 − 1,200) / 10,000 = 0.88. Aynı sözleşmenin değeri bu yüzden ISO'lar arasında taşınamaz."
  - q: "SPP'de bir günün RNU tutarı −500,000 dolar, toplam faaliyet 25,000,000 MWh. Yükü olmayan bir üretici sahibi o gün 100,000 MWh üretti. SPP'de ne kadar öder? Aynı tutar yük oranıyla dağıtılsaydı bu şirket ne öderdi?"
    choices: ["SPP'de 0, yük oranında 2,000 dolar", "SPP'de 2,000 dolar, yük oranında 0", "İkisinde de 2,000 dolar", "SPP'de 5,000 dolar, yük oranında 0"]
    answer: 1
    why: "SPP oranı −500,000 / 25,000,000 = −0.02 dolar/MWh. Taban tüm piyasa faaliyetidir: üretim, yük, interchange ve virtual MWh pozitif sayılır. Şirket 100,000 × 0.02 = 2,000 dolar öder. MISO'nun kullandığı yük oranı tabanında yükü olmayanın payı sıfırdır. Residual'ı kimin ödediği taban seçimine bağlıdır."
---

Düğümsel fiyatlı bir ABD piyasasında ISO her megavatı kendi düğümünün LMP'si (Locational Marginal Price, düğümsel marjinal fiyat) ile uzlaştırır. Yük kendi düğümünün fiyatını öder, üretici kendi düğümünün fiyatını alır. Bir iletim kısıtı bağlıysa ya da kayıp marjinal fiyatlanıyorsa yükten toplanan para üreticiye gidenden fazladır. ISO bu parayı tutmaz. Kurala göre geri dağıtır ve dönemi sıfırda kapatır. Dört kalem vardır: day-ahead congestion rent (tıkanıklık rantı), balancing congestion (real-time farkı), marginal loss surplus (marjinal kayıp fazlası) ve residual (kalan). Tutarlar küçük değil. PJM'de 2025/26 planlama yılında saatlik congestion geliri \$5,652.3 milyon oldu. SPP'de revenue neutrality uplift 2025'te \$290 milyona çıktı. Bu dağıtım kuralları bir FTR'nin değerini, bir yükün gerçek faturasını ve bir virtual pozisyonun maliyetini doğrudan değiştirir.

## Nasıl çalışır

**Para neden artar.** Ucuz üretim kısıtın arkasında kalır. Yük, kısıtın öbür yanındaki pahalı marjinal fiyatı öder. Üretici ise kendi düğümündeki düşük fiyatı alır. PJM'in izleme birimi (IMM, Independent Market Monitor) bunu şöyle özetler: "load pays more for energy than generation is paid to produce that energy. The difference is congestion". Kayıpta da benzer bir fark doğar: her MW marjinal kayıp oranıyla fiyatlanır, oysa gerçek kayıp ortalama orandadır ve ortalama marjinalin yarısıdır.

**Her kalemin bir sahibi vardır.**

| Kalem | Ne zaman doğar | İlk sahibi | Açık çıkarsa |
|---|---|---|---|
| DA congestion rent | DA'da bağlı kısıtlar | FTR, TCC, TCR, CRR sahipleri | ISO'ya göre değişir, aşağıda tablo |
| Balancing congestion | RT akışı DA'dan sapınca | PJM'de RT yük ve ihracat. ISO-NE'de FTR havuzu | Aynı yer |
| Marginal loss surplus | Her saat, kısıt olmasa da | Yük ve ihracat, ISO'ya göre havuzlarla | Karesel kayıpta pozitiftir, açık doğmaz |
| Residual, revenue neutrality | Geri kalan her şey | Dönemin faaliyetine yayılır | Aynı taban öder |

**FTR rantın talebidir.** FTR (Financial Transmission Right), bir kaynak ve bir hedef düğüm arasında MW cinsinden finansal bir haktır. NYISO aynı ürüne TCC (Transmission Congestion Contract), SPP TCR (Transmission Congestion Right), ERCOT ve CAISO CRR (Congestion Revenue Right) der. Sahibin hakkı target allocation'dır (hedef tahsis): MW çarpı iki düğümün DA congestion bileşeni farkı. Rant bu hakları ödeyen fondur. ARR (Auction Revenue Right) ise FTR açık artırma gelirine ve kalan fazlaya hak veren ayrı bir üründür.

**Hak ağdan fazla satılırsa fon yetmez.** ISO, FTR'leri simultaneous feasibility test (SFT) ile satar: hakların hepsi birlikte akış olarak kullanılsa ağ taşımalıdır. DA ağı SFT'deki ağla aynıysa rant hakları karşılar. Bu sonuç Hogan'ın revenue adequacy özelliğidir, kanıtı DC model içindir. DA'da bir hat kesintide veya limiti düşükse ağ küçülür, haklar küçülmez ve açık doğar. Bu açığa underfunding denir.

**RT ikinci bir fark üretir.** RT'de akış DA'dan saparsa, sapan MW'lar RT congestion bileşeniyle fiyatlanır. Bir hattın limiti RT'de düşürülürse (derate) ISO pahalı üreticiyi yukarı, ucuz üreticiyi aşağı alır ve aradaki farkı öder. Bu tutar balancing congestion'dır. PJM bu farkı FTR fonundan ayırır ve yüke yazar. ISO-NE aynı havuza koyar.

**Residual kapanış kalemidir.** Diğer satırlar kapandıktan sonra bir fark kalır. ISO sıfırda bitmek için bunu dönemin katılımcılarına yayar.

**Ölçek.** Gerçek sonuçlar piyasalar arasında ayrışır:

| Piyasa, dönem | Sonuç | Kaynak |
|---|---|---|
| PJM, 2025/26 | Saatlik congestion geliri \$5,652.3 milyon. Ödeme oranı %100.0. ARR sahiplerine kalan fazla \$762.0 milyon | IMM Q2 2026 Tablo 13-47, 13-48 |
| PJM, 2024/25 | Ödeme oranı %98.8, kalan açık \$39.9 milyon | Aynı |
| PJM, aylık | Düzeltme öncesi ilk ödeme oranı Mart 2025'te %73.2, Mart 2026'da %86.2 | Aynı, Tablo 13-48 |
| MISO, 2025 | Tam fonlandı. Ocak ve Aralık açıkları diğer ayların fazlasıyla kapandı | MISO IMM s. 53 |
| NYISO, 2025 | \$62 milyon fazla ve \$31 milyon açık, TCC açık artırma gelirine göre dağıtıldı | NYISO IMM |
| ERCOT, 2025 | Yaklaşık \$293 milyon fazla, fonlama yaklaşık %99. Son eksik ödeme Kasım 2020 | ERCOT IMM s. 67-69 |
| SPP, 2025 | TCR fonlaması %85, hedef %90-100 aralığı. Açık \$358 milyon. ARR fonlaması %128 | SPP MMU 2025 |
| SPP, 2025 | Revenue neutrality uplift \$290 milyon, önceki yıl \$163 milyon. Aynı raporun 157. sayfası \$360 milyon, önceki yıl \$257 milyon verir; başka bileşenleri de katıyor olabilir | SPP MMU s. 15, 19, 156, 157 |

**Tartışma açık.** PJM'in izleme birimi "revenue inadequacy" çerçevesini reddeder: "Based on market logic, there is no such thing as surplus FTR auction revenue and there is no such thing as revenue inadequacy". Ayrıca "Target allocations are not congestion" der. Öteki görüş FTR'yi bir hedge sayar. D.C. Circuit 2018-06-12 kararında balancing congestion'ın fondan çıkarılmasını onayladı: "FERC reasonably determined that including balancing congestion 'reduces the efficacy of FTRs as a hedge'". Bu ders iki görüş arasında seçim yapmaz, kuralı anlatır.

## Hesap

### 1. Tıkanıklık rantı

::: formul
$$\text{Surplus}=\sum_i LMP_i\,(d_i-g_i)=\sum_k \mu_k F_k$$

$$CR_h=\sum_{n}\bigl(W_{n,h}-I_{n,h}\bigr)\,\pi^{C}_{n,h}=\sum_{k}\mu_{k,h}\,F^{\max}_{k}$$
:::

İkinci eşitlik LP dualitesidir. Bir kısıtın gölge fiyatı yalnız limitte sıfırdan farklıdır. Sonuç kayıpsız bir dispatch için geçerlidir ve ağ limitlerinin hepsine uyulduğunu varsayar.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $CR_h$ | Saatin congestion rent'i | \$ | PJM M28 §8.4 |
| $d_i,\ g_i$ | $i$ barasındaki çekiş ve üretim | MW | Lossless DC modeli |
| $W_{n,h},\ I_{n,h}$ | Düğümdeki withdrawal ve injection | MWh | M28 §8.2.1 |
| $\pi^{C}_{n,h}$ | DA congestion bileşeni | \$/MWh | M28 §8; M06 §8.3 |
| $\mu_{k,h}$ | Bağlı $k$ kısıtının gölge fiyatı | \$/MWh | Modelin dual değeri |
| $F^{\max}_k$ | Kısıtın limiti | MW | ISO'nun DA modeli |

### 2. FTR target'ı ve fonlama

::: formul
$$TA_{p,h}=Q_p\,\bigl(\pi^{C}_{sink,h}-\pi^{C}_{source,h}\bigr)$$

$$A_h=CR^{DA}_h+JOA^{DA}_h-\sum_{p:\,TA_{p,h}<0}TA_{p,h},\qquad \rho_h=\min\Bigl(1,\ \frac{\max(A_h,0)}{\sum_{p:\,TA_{p,h}>0}TA_{p,h}}\Bigr)$$

$$\text{Credit}_{p,h}=\begin{cases}TA_{p,h}&TA_{p,h}<0\\ \rho_h\,TA_{p,h}&TA_{p,h}>0\end{cases}\qquad \text{Deficiency}_{p,h}=TA_{p,h}-\text{Credit}_{p,h}$$

$$\text{Excess}_h=\max\Bigl(A_h-\sum_{p:\,TA_{p,h}>0}TA_{p,h},\ 0\Bigr)$$
:::

Target toplamı ağla doğrudan bağlıdır. Haklar akışa çevrilirse şu özdeşlik çıkar:

::: formul
$$\sum_p TA_p=\sum_k \mu_k\,f^{FTR}_k,\qquad \sum_p TA_p-CR=\sum_k \mu_k\bigl(f^{FTR}_k-F^{DA}_k\bigr)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Q_p$ | FTR miktarı | MW | M06 §8.3 |
| $TA_{p,h}$ | Target allocation. PJM'de katılımcının net saatlik değeri | \$ | M06 §8.3, M28 §8.4 |
| $A_h$ | Saatin FTR fonu | \$ | M28 §8.4.2 |
| $CR^{DA}_h$ | DA congestion charge'ı, implicit artı explicit | \$ | M28 §8.4 |
| $JOA^{DA}_h$ | Joint Operating Agreement: MISO ve NYISO ile market-to-market ödemesinin **day-ahead** değeri. RT değeri buraya girmez, balancing congestion'a gider | \$ | M28 §8.4.2, §8.4.5 |
| $\rho_h$ | Pozitif target'lara ödeme oranı | Boyutsuz | M28 §8.4.2-4 |
| $\text{Deficiency}_{p,h}$ | Congestion Credit Deficiency, sonraki aşamaya devreder | \$ | M28 §8.4.3 |
| $f^{FTR}_k$ | Hakların $k$ kısıtında oluşturduğu toplam akış | MW | SFT, Hogan 2002 s. 28 |
| $F^{DA}_k$ | DA piyasasının kullandığı limit | MW | NYISO Formül N-5 aynı mantıkla yazılır |

Negatif target'lı sahip öder. Bu para $A_h$'ya girer, ve M28'e göre net negatif sahipler "will always receive 100% of their FTR Target Allocations as negative Day-Ahead Transmission Congestion Credits". Saat bittikten sonra PJM'de ay ve yıl aşamaları çalışır. Diğer saatlerin fazlası ve ARR target'ını aşan FTR açık artırma geliri önce o ayın açıklarını, sonra planlama yılının önceki açıklarını kapatır, sonra devreder. Yıl sonunda ARR açıkları ödenir, kalan ARR sahiplerine gider. Yıl sonunda hâlâ kalan açık, net pozitif target oranında FTR sahiplerine uplift yazılır. Uplift, piyasa fiyatı dışında katılımcılara yayılan ücrettir. Aylık toplam fazla negatifse M28 bunu "allocated as a positive charge to Day-Ahead Operating Reserve" diye yazar. Rev. 80, 2018-06-01, fazlayı FTR sahiplerinden ARR sahiplerine kaydırdı. Aşamaların sayısal örneği "ARR ve eksik fonlama" dersindedir.

| ISO | Rantı kim alır | Açık | Fazla | Kaynak |
|---|---|---|---|---|
| PJM | FTR sahipleri, saatlik ve oransal | Saatte oransal kesinti, açık devreder, yıl sonu kalanı FTR uplift'i | Beş aşama, sonunda ARR sahipleri | M28 §8.1, §8.4.2-4 |
| MISO | `FTR_HR_ALC` ile FTR sahipleri, sonra aylık ve yıllık dağıtım | `FTR_FFG` tam fonlama garantisi, `FTR_GUL` uplift'i | Excess congestion fund, JOA ve FTR için | MS-OP-029 C.1, C.7, C.8, D.13.1.5 |
| SPP | TCR sahipleri: "TCR instruments will be fully funded in each hour" | "TCR holders are charged a pro-rata uplift amount", günlük | Ay sonu dağıtımına devreder, ARR yolu izler | Guide §2.6.14-18 |
| NYISO | TCC sahipleri tam ödenir | Net Congestion Rents negatife döner, Transmission Owner'lar (iletim hattı sahipleri) taşır | Net Congestion Rents, Transmission Owner'lara aylık | OATT Att. N §20.2.1, §20.2.5 |
| ISO-NE | FTR sahipleri, **aylık**, DA artı RT Congestion Revenue | Ay içinde oransal, ödenmeyen yıl sonunu faizle bekler | Yıl sonuna devreder, ödenmemişleri kapatır, sonra "the entities who paid Congestion Costs" | MR1 III.5.2.5-6 |
| ERCOT | CRR sahipleri | Önce etkilenen tesiste üretici düğümüne sink olan CRR'ler, sonra pozitif CRR'lere oransal | Eksik ödemeleri geri verir, fon \$10 milyonla sınırlı, kalan LSE'lere (load-serving entity, yüke enerji sağlayan şirket) | Yalnız IMM özeti, s. 67-69. Protokol okunamadı |
| CAISO | Eski tasarımda balancing account, sonra pozitif CRR'lere oransal. Track 1B kısıt bazında dağıtım önerdi | CRR'nin kısıttaki akışı | Measured demand | Yalnız arama özeti, kural doğrulanmadı |

NYISO metni açığı doğrudan DA limit değişimine bağlar: Formül N-5, gölge fiyat çarpı DAM akışı ile TCC açık artırma akışının farkıdır, artı rating ve satılmamış kapasite terimleri. Tesis durumu değişikliğinden gelen kısım sorumlu Transmission Owner'a yazılır, kalan kısım tahsis faktörüyle tüm sahiplere yayılır.

::: dikkat
**FTR, LMP farkını değil, congestion bileşeni farkını öder.** M06 formülündeki DA LMP'ler "The Day-ahead Congestion LMP" olarak tanımlıdır. İki düğümün LMP farkının kayıp kısmı hedge edilmez. Bu derste ağ kayıpsız olduğu için ikisi aynı çıkar, gerçek veride aynı çıkmaz.

**İşareti ISO'ya göre kontrol et.** $C_{sink}-C_{source}$ PJM, MISO ve ISO-NE'de doğrudan çalışır. NYISO'nun yayımladığı congestion bileşeninde işaret terstir: gridstatus koduna göre "a negative congestion number means a higher LMP". Bu bilgi istemci kodundan ve eğitim sunumundan gelir, canlı satırla test edilmedi.
:::

### 3. Balancing congestion

::: formul
$$BC_i=\sum_{n}\frac{(W^{RT}_{n,i}-W^{DA}_{n})-(I^{RT}_{n,i}-I^{DA}_{n})}{12}\,\pi^{C,RT}_{n,i}+\text{explicit}+\text{inadvertent}+\text{JOA}^{RT}+\text{pseudo-tie refund}$$

$$\text{Pay}_{p,h}=-\sum_{i=1}^{12}BC_i\times\frac{Load_{p,h}+Exports_{p,h}}{\sum_q\bigl(Load_{q,h}+Exports_{q,h}\bigr)}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $BC_i$ | Beş dakikalık $i$ aralığının balancing congestion charge'ı | \$ | M28 §8.2.1 |
| $W^{RT},\ I^{RT}$ | Aralığın RT withdrawal ve injection değeri | MW | M28 §8.2.1 |
| $W^{DA},\ I^{DA}$ | DA programı | MW | M28 §8.2.1 |
| $\pi^{C,RT}_{n,i}$ | Aralığın RT congestion bileşeni | \$/MWh | M28 §8.2.1 |
| $12$ | Saatteki beş dakikalık aralık sayısı, MW'ı MWh'a çevirir | Aralık/saat | M28 §8.2.1 |
| $Load_{p,h}$ | RT yük, iletim kaybı kadar düşürülmüş | MWh | M28 §8.4.6 |
| $Exports_{p,h}$ | RT PJM ihracatı | MWh | M28 §8.4.6 |
| $\text{Pay}_{p,h}$ | Katılımcının bu kalemden ödediği tutar. İşaret bu dersin gösterimidir | \$ | M28 §8.4.6 metninden türetildi |

PJM bu kuralı 2017/18 planlama yılından beri uygular. M28 balancing congestion'ı FTR target'larına yalnız Market Suspension durumunda gönderir.

ISO'lar burada ayrılır:

- **PJM:** FTR sahiplerini RT açığından korur. Yük ve ihracat öder.
- **ISO-NE:** Real-Time Congestion Revenue aylık FTR havuzuna girer, III.5.2.5(a)(ii). RT açığı FTR ödemesini düşürür.
- **MISO:** Real-time congestion fonu `MISO_RT_HR_CG_FND` FTR fonlamasını besler.
- **SPP:** Revenue Neutrality Uplift'in dayandığı revenue inadequacy toplamı RT tutarlarını içerir, Guide §2.10. RT congestion terimi burada tek tek izlenmedi.

### 4. Marjinal kayıp fazlası

::: formul
$$\lambda_{A}=\lambda_{B}\,(1-2rf),\qquad \text{Surplus}=d_{B}\,\lambda_{B}-\sum_{g}q_{g}\lambda_{g}=rf^{2}\lambda_{B}$$

$$\text{PJM:}\quad \text{Credit}_{p,h}=\text{TotalLossCharges}_h\times\frac{Load_{p,h}+Exports_{p,h}}{\text{TotalLoad}_h+\text{Exports}_h}$$

$$\text{MISO:}\quad \text{RT\_LOSS\_DIST\_HR}=\sum_{\text{assets}}\text{MISO\_LOSS\_SURPLUS}\times\text{LP\_FCT}\times\text{LP\_LRS\_FCT}$$

$$\text{MISO\_LOSS\_SURPLUS}=(\text{RT\_OCL}+\text{MISO\_GFAOB\_LS\_RBT}+\text{MISO\_GFACO\_LS\_RBT})\times(-1)$$

$$\text{LP\_FCT}=\frac{\text{LP\_LOSS\_MLC}}{\text{MISO\_LOSS\_MLC}},\qquad \text{LP\_LRS\_FCT}=\frac{\text{WDR\_MTR}}{\text{LP\_WDR\_MTR}}$$

$$\text{LP\_LOSS\_MLC}=\min\Bigl(\sum_{LP}\text{MLC\_ASSET}+\text{IMPORT\_LOSS\_FCT},\ 0\Bigr),\qquad \text{MLC\_ASSET}=(\text{SCLD\_GEN}-\text{WDR\_MTR})\times\text{RT\_LMP\_LS}$$
:::

İlk satır iki bara, karesel kayıp ve tıkanıklık yok varsayımıyla geçerlidir. Türetmesi "Marjinal kayıp ve kayıp bileşeni" dersindedir. Fazla, gerçek kaybın referans fiyattaki değeri kadardır. Marjinal fiyatlama bu tutarın iki katını toplar, bir katı üreticiye kayıp MW'ı olarak gider, bir katı artar.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $r$ | Hattın kayıp katsayısı | 1/MW | Model |
| $f$ | A'dan B'ye akış | MW | Model |
| $\lambda_A,\ \lambda_B$ | İki baranın LMP'si | \$/MWh | Model |
| $d_B$ | B'deki yük | MW | Model |
| $q_g,\ \lambda_g$ | Üreticinin MW'ı ve kendi LMP'si | MW, \$/MWh | Model |
| `RT_OCL` | Real-time over-collected losses | \$ | MS-OP-029 D.2 |
| `LP_FCT` | Havuzun payı, tahmini marjinal kayıp maliyetine göre | Boyutsuz | MS-OP-029 D.2 |
| `LP_LRS_FCT` | Havuz içinde asset'in çekiş payı | Boyutsuz | MS-OP-029 D.2 |
| `WDR_MTR` | Asset çekiş sayacı | MWh | MS-OP-029 D.2 |
| `RT_LMP_LS` | RT LMP kayıp bileşeni | \$/MWh | MS-OP-029 D.2 |

| ISO | Fazlayı kim alır | Kaynak |
|---|---|---|
| PJM | Tek havuz: RT yük artı iletim hizmeti ödeyen ihracat. Non-firm ihracat, non-firm ve firm tarife oranıyla sayılır | M28 §9.4 |
| MISO | Loss pool'lar, havuz içinde çekiş oranı. Hiçbir havuza pay düşmezse tutar Asset Owner'lara uplift edilir | MS-OP-029 D.2 |
| SPP | Settlement Area loss pool'ları, Hub ve External Interface için Balancing Authority Area havuzu. Pay "net RTBM Energy withdrawal" ile | Guide §2.7.20 |
| NYISO | "Residual Loss Payment". Marginal Losses Component ayrıca Rate Schedule 1 ödemelerine girer | OATT §16.2.1.2 |
| ISO-NE | Marginal Loss Revenue Load Obligation. Katılımcılar bilateral işlemleri buna seçebilir | MR1 III.3.2.1(j)-(m) |
| ERCOT, CAISO | Doğrulanmadı. BPA'nın 2018 sunumu "marginal losses offset" adlı bir EIM uplift kalemi sayar, formül vermez | BPA s. 77, ikincil |

### 5. Revenue neutrality ve residual

Formül tek değildir. Her ISO farkı kendi tabanına yayar.

::: formul
$$\text{NYISO, saatlik:}\quad \text{Residual}_{c,h}=\bigl(\text{CustomerPayments}_h-\text{ISOPayments}_h\bigr)\times\frac{\text{WithdrawalUnits}_{c,h}}{\text{TotalWithdrawalUnits}_h}$$

$$\text{SPP, günlük:}\quad \text{\#RtRnuSppDistRate}_{d}=\frac{\text{RtRnuSppDlyAmt}_{d}}{\text{RtSppDlyQty}_{d}}$$

$$\text{\#RtRnuHrlyAmt}_{a,s,h}=\Bigl(\text{Rate}_{d}\times\sum_{b}\text{RtSlHrlyQty}_{a,s,b,h}\Bigr)(-1)$$

$$\text{MISO, saatlik:}\quad \text{MISO\_DA\_RI}=\text{MISO\_DA\_EC}+\text{DA\_FIN\_LS\_HR}-\text{DA\_OCL}-\text{MISO\_DA\_CC}$$

$$\text{MISO\_RT\_RI}=\text{MISO\_RT\_EC}+\text{RT\_FIN\_LS\_HR}-\text{RT\_OCL}-\text{DA\_OCL}-\text{MISO\_RT\_CC}+\text{MISO\_NI\_HR}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $\text{Residual}_{c,h}$ | NYISO müşterisinin payı. Pozitif değer müşteriye ödemedir | \$ | OATT §6.1.8 |
| WithdrawalUnits | Withdrawal Billing Units | MWh | OATT §6.1.8 |
| `RtRnuSppDlyAmt` | SPP'nin günlük revenue neutrality tutarı | \$ | Guide §2.10 |
| `RtSppDlyQty` | Günlük toplam faaliyet | MWh | Guide §2.10 |
| `RtSlHrlyQty` | Asset Owner'ın üretim, yük, interchange, virtual offer ve virtual bid MWh'ı, hepsi pozitif | MWh | Guide §2.10 |
| `MISO_DA_RI`, `MISO_RT_RI` | Revenue inadequacy. Pozitif tutar fazladır | \$ | MS-OP-029 D.13 |
| `EC`, `CC` | Toplam enerji ve congestion charge'ı | \$ | MS-OP-029 D.13 |
| `OCL` | Over-collected losses | \$ | MS-OP-029 D.13 |
| `FIN_LS` | Financial schedule loss | \$ | MS-OP-029 D.13 |
| `NI` | Net inadvertent | \$ | MS-OP-029 D.13 |

Taban farkı sonucu değiştirir:

- **SPP:** Tüm piyasa faaliyeti. Virtual ve üretim de öder.
- **MISO:** Load ratio share. `RT_RNU` ayrıca revenue inadequacy, JOA, GFA rebate, RSG second pass, reserve failure charge, price volatility make-whole, demand response ve mileage uplift kalemlerini toplar, D.13.
- **NYISO:** Withdrawal Billing Units. Tarife cümlesi şöyle der: "Part of the difference consists of Day-Ahead Congestion Rent. The remainder comprises a residual adjustment".
- **PJM:** Genel bir residual satırı bulunamadı. M28 §15'in Market Revenue Neutrality Offset kalemi daha dardır. İşin çoğunu balancing congestion ve kayıp dağıtımları görür.
- **ISO-NE:** Loss Revenue enerji ve kayıp satırlarının toplamıdır. Notlarda genel bir residual kuralı yok.
- **ERCOT:** Real-Time Revenue Neutrality Allocation (RENA) izleme biriminin raporunda adıyla geçer. Formülü doğrulanmadı.
- **CAISO:** Doğrulanmadı.

::: dikkat
**MISO'nun OCL işareti.** RI formülü `RT_OCL`'ı çıkarır, surplus formülü ise $-1$ ile çarpar. Notlar işaretli bir örnek çalıştırmadı. Bu ders de çalıştırmaz, çünkü bir işaret kuralı uydurmak gerekir. Tutarları MISO ekstresinden yeniden kuracaksan önce bir gerçek saatin kalemleriyle işareti test et.

**Kayıp satırı surplus değildir.** Referans yük barasındaysa kayıp satırı $2\lambda L$, enerji satırı $-\lambda L$ olur, fazla ikisinin toplamıdır. PJM M28 §9.4 "transmission losses charges" toplamından söz eder. Okunan metin negatif enerji satırının PJM'de nasıl işlendiğini göstermez. Örnek E dağıtılan tutar olarak toplam fazlayı kullanır.
:::

## Örnek

Bütün değerler örnektir. Yalnız kurallar kaynaklıdır. LP'ler HiGHS ile, kayıp örneği SLSQP ve `fsolve` ile çözüldü, aritmetik Python'da çalıştırıldı.

### A. Rant nereden çıkar

::: ornek
**Ağ.** Üç bara, eşit reaktans. G1 bara 1'de \$20, en çok 400 MW. G2 bara 2'de \$45, en çok 300 MW. Yük bara 3'te 300 MW. Hat 1-3 limiti 120 MW. Bara 3'e kayma oranları: bara 1'den 2/3, bara 2'den 1/3.

1. LP dispatch: G1 60 MW, G2 240 MW. Hat akışı 120 MW, yani limitte. Gölge fiyat $\mu=75$ \$/MWh.
2. LMP: bara 1 \$20, bara 2 \$45, bara 3 \$70.
3. Yük öder: $300\times70=$ \$21,000.
4. Üreticiler alır: $60\times20+240\times45=$ \$12,000.
5. Rant: $21{,}000-12{,}000=$ **\$9,000**.
6. Kontrol: $\mu F=75\times120=$ \$9,000.

Referansı değiştir. Bara 3 referans olursa congestion bileşenleri $-50,\ -25,\ 0$ olur. Bara 1 referans olursa $0,\ 25,\ 50$ olur. Bara 2 referans olursa $-25,\ 0,\ 25$ olur. Üçünde de $\sum (W-I)\pi^C=$ \$9,000 çıkar. Bileşenin seviyesi referansa bağlıdır, rant değildir.

İkinci ağda aynı test: G1 bara 1'de \$20, G2 bara 2'de \$40, yük bara 2'de 100 MW ve bara 3'te 300 MW, hat 1-3 limiti 200 MW. Dispatch 300 ve 100 MW, LMP'ler 20, 40, 60, $\mu=60$. Yük \$22,000 öder, üreticiler \$10,000 alır. Rant \$12,000, ve $60\times200=$ \$12,000.
:::

### B. FTR portföyü fonu ne zaman aşar

::: ornek
Örnek A'nın fiyatları ve \$9,000 rant geçerli. Target'lar: 1→3 için MW başına $70-20=$ \$50, 2→3 için MW başına $70-45=$ \$25.

| Portföy | Hatta akış, MW | $\sum TA^{+}$ | $A_h$ | $\rho_h$ | Krediler | Fazla |
|---|---:|---:|---:|---:|---:|---:|
| Fizibl: 100 MW 1→3, 80 MW 2→3 | 93.3 | \$7,000 | \$9,000 | 1.0000 | \$5,000; \$2,000 | **\$2,000** |
| Fazla satılmış: 150 MW 1→3, 120 MW 2→3 | 140.0 | \$10,500 | \$9,000 | 0.8571 | \$6,428.57; \$2,571.43 | 0 |
| Aynısı artı 30 MW 3→1 | 120.0 | \$10,500 | \$10,500 | 1.0000 | \$7,500; \$3,000; −\$1,500 | 0 |

**Özdeşlik.** Fizibl portföyde $\mu f^{FTR}=75\times93.33=$ \$7,000. Rant farkı $75\times(120-93.33)=$ \$2,000 fazladır. Fazla satılmış portföyde $75\times140=$ \$10,500 target var. Açık $75\times(140-120)=$ **\$1,500**. Deficiency'ler \$1,071.43 ve \$428.57.

**Ters yön FTR.** 3→1 hakkı hattı rahatlatır: akış $-20$ MW. Target'ı $30\times(20-70)=-$\$1,500. Sahibi öder, para fona girer, $A_h=9{,}000+1{,}500=$ \$10,500. Portföy fiziksel olarak fizibl hale gelir ve pozitif target'lar tam ödenir. Net target \$9,000, yani rantın tamamı.
:::

### C. RT derate ve kapanan defter

::: ornek
**Olay.** Hat 1-3 RT'de saat boyunca 110 MW'a derate oluyor. Yük yine 300 MW. Portföy Örnek B'nin fizibl portföyü.

1. RT dispatch: G1 30 MW, G2 270 MW. Akış 110 MW. LMP'ler 20, 45, 70, $\mu=75$. Aynı üniteler marjinal kaldığı için fiyat oynamaz.
2. Üretici sapmaları: G1 $-30$ MW, G2 $+30$ MW.
3. G1 balancing: $-30\times20=-$\$600. G2 balancing: $+30\times45=+$\$1,350. Üreticilere net **\$750**.
4. M28 formülü, bara 3 referans: her aralıkta $[(0-(-30))\times(-50)+(0-30)\times(-25)]/12=-62.5$ dolar, on iki aralıkta $BC_h=-$\$750. Bara 1 referans alınınca yine $-$\$750. Sapmalar toplamı sıfır olduğu için sonuç referansa bağlı değil.
5. RT rant $75\times110=$ \$8,250, DA'dan \$750 düşük.
6. PJM bu tutarı RT yük artı ihracata yazar: $750/300=$ **\$2.50/MWh**. FTR kredileri DA değerinde kalır.

**Defter.**

| Kalem | ISO'ya giren | ISO'dan çıkan |
|---|---:|---:|
| Yük, DA | \$21,000 | |
| Yük, balancing congestion payı | \$750 | |
| G1: DA \$1,200, balancing −\$600 | | \$600 |
| G2: DA \$10,800, balancing +\$1,350 | | \$12,150 |
| FTR kredileri | | \$7,000 |
| Fazla, ARR yoluna | | \$2,000 |
| **Toplam** | **\$21,750** | **\$21,750** |

ISO'da kalan: **\$0.00**.

**Sağlama.** RT fiziksel maliyet $30\times20+270\times45=$ \$12,750. Rantın tamamı (\$9,000) FTR ve ARR yoluyla aynı yüke dönseydi, yükün neti $21{,}750-9{,}000=$ \$12,750 olurdu. Rant fiziksel maliyete eklenmez, yükten alınıp geri dağıtılan paradır. Bu sağlama, rantın tamamının aynı yüke döndüğü varsayımına dayanır.
:::

### D. Aynı açık, farklı taşıyıcı

::: ornek
**RT açığı.** Portföy 150 MW 1→3 ve 60 MW 2→3 olsun. Akış tam 120 MW, target'lar \$7,500 ve \$1,500, toplam \$9,000. RT derate Örnek C'deki gibi $-$\$750 üretir. ISO-NE için ayı tek saat sayıyoruz.

| | Havuz | $\rho$ | FTR kredileri | \$750'yi kim taşır |
|---|---:|---:|---:|---|
| PJM | \$9,000 | 1.0000 | \$7,500; \$1,500 | RT yük ve ihracat |
| ISO-NE biçimi | \$8,250 | 0.9167 | \$6,875; \$1,375 | FTR sahipleri |

**DA açığı.** Fazla satılmış portföy (\$10,500 target, \$9,000 rant).

| ISO | Saat sonucu | \$1,500 nereye gider |
|---|---|---|
| PJM | Krediler \$6,428.57 ve \$2,571.43 | Deficiency ay ve yıl aşamalarına devreder |
| MISO | `FTR_HR_ALC` aynı. `FTR_FFG` +\$1,071.43 ve +\$428.57. `FTR_GUL` tersi | Saat içinde sıfırlanır. Aylık ve yıllık uplift dönem target'ına göre yeniden dağıtılır |
| SPP | Saatlik kredi tam: \$7,500 ve \$3,000 | Günlük TCR uplift'i, toplam \$1,500 |
| NYISO | TCC tam ödenir | Net Congestion Rents −\$1,500, Transmission Owner'lara |
| ISO-NE biçimi | Krediler PJM ile aynı oranda | Yıl sonunu faizle bekler |

MISO metni uyarır: dönem dağıtımı "may result in an AO bearing a larger portion of the cost than it received". SPP'de saatlik kredinin tam görünmesi net fonlamanın tam olduğu anlamına gelmez, 2025'te izleme birimi %85 raporladı.
:::

### E. Kayıp fazlası

::: ornek
**Girdi.** İki bara. G_A maliyeti $20a+0.01a^2$. G_B maliyeti $30b+0.01b^2$. Yük B'de 1,000 MW. Kayıp $5\times10^{-5}a^2$.

1. Çözüm: G_A 698.43 MW, G_B 325.96 MW, kayıp 24.39 MWh.
2. Ortalama kayıp %3.49, marjinal kayıp %6.98. Fark iki kattır.
3. LMP: B \$36.5192, A \$33.9686. Kontrol: $36.5192\times(1-0.069843)=33.9686$.
4. Yük \$36,519.21 öder, üreticiler \$35,628.50 alır. Fazla **\$890.71**.
5. Kontrol: $rf^2\lambda_B=24.39\times36.5192=$ \$890.71.
6. Satırlar, referans B: $MLC_A=-2.5506$. Kayıp satırı \$1,781.42, enerji satırı −\$890.71, toplam \$890.71.
7. PJM biçimi, oran \$0.8907/MWh: LSE1 600 MWh \$534.43, LSE2 300 MWh \$267.21, 100 MWh ihracat \$89.07.
8. MISO biçimi, havuz payları 0.75 ve 0.25, ilk havuzda asset'ler 0.6 ve 0.4: \$400.82, \$267.21, \$222.68. Toplam yine \$890.71.

Aynı tutar. PJM'de herkese tek oran, MISO'da havuza göre farklı oran.
:::

### F. Residual

::: ornek
**NYISO saati.** Müşteriler \$4,250,000 ödedi, Supplier'lar \$4,180,000 aldı. Tarifeye göre farkın bir kısmı DA Congestion Rent'tir, bu yüzden bu rakamlar rant ayrıldıktan sonraki tutarlar sayılır. Residual \$70,000. Withdrawal payı $120{,}000/600{,}000=0.20$ olan müşteri **\$14,000** alır.

**SPP günü.** Günlük tutar −\$800,000, SPP açıkta. Faaliyet 40,000,000 MWh. Oran $-800{,}000/40{,}000{,}000=-$\$0.0200/MWh. 250,000 MWh faaliyeti olan Asset Owner **\$5,000** ücret öder. Yalnız 5,000 MWh virtual yapan bir katılımcı \$100 öder. Fiziksel varlığı olmasa da bu kalemi görür.

Gerçek ölçek: SPP'nin 2025 RNU tutarı \$290 milyon, önceki yılın 1.78 katı.
:::

## Veride nerede görürsün

::: veri
| Sonuç | Sistem | Rapor veya feed | Alan |
|---|---|---|---|
| PJM tıkanıklık | Katılımcı ekstresi, M29 | Fatura satırları | "Transmission Congestion (Day-ahead) charges", "(Balancing) charges", "(Day-ahead) credits" |
| PJM kayıp | Katılımcı ekstresi, M29 | Fatura satırları | "Transmission Losses (Day-ahead)", "(Balancing)", "Transmission Losses credits" |
| PJM fonlama, toplam | IMM | State of the Market, Section 13 | Tablo 13-47 ve 13-48: congestion revenue, target allocations, payout |
| PJM congestion bileşeni | Data Miner 2 | DA LMP feed'i | `congestion_price_da`, `marginal_loss_price_da`, `system_energy_price_da` |
| PJM bağlı kısıtlar | Data Miner 2 | `da_transconstraints` | Bağlı DA kısıtları. Ad ikincil kaynaktan, alanlar okunmadı |
| PJM FTR sonuçları | pjm.com/markets-and-operations/ftr | `2026-2027-annual-auction-round-{1..4}-results.xlsx` | Sonuç, binding constraint, nodal price sayfaları |
| MISO FTR | Settlement ekstresi | MS-OP-029 kalemleri | `FTR_HR_ALC`, `FTR_FFG`, `FTR_GUL` |
| MISO kayıp ve residual | Settlement ekstresi | MS-OP-029 kalemleri | `RT_LOSS_DIST`, `LP_FCT`, `RT_RNU` |
| MISO fiyat ve kısıt | docs.misoenergy.org | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_da_bc.xls` | `Node, Type, Value, HE 1..HE 24`. `Value` satırları LMP, MCC, MLC |
| SPP | Settlement ekstresi | Guide §2.6, §2.10 | `TcrFundHrlyAmt`, `TcrUpliftDlyAmt`, `RtRnuHrlyAmt` |
| NYISO | Fatura | Rate Schedule 1 | Residual adjustment satırı |
| ISO-NE congestion geliri | ISO Express | `/isoexpress/web/reports/billing/-/tree/cong-rev-summary` | Congestion revenue özeti, alanlar okunmadı |
| ISO-NE bileşenler | ISO Express | `/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_YYYYMMDD.csv` | Locational Marginal Price, Energy, Congestion, Marginal Loss Components |

Kalem kalem pozisyon verisi gizlidir, ekstreler katılımcıya özeldir. Kamuya açık olan fiyatlar, bileşenler, bağlı kısıtlar ve izleme birimi toplamlarıdır. Okunan kural metinlerinde residual için günlük kamuya açık bir seri bulunmadı.

Canlı test, 2026-11-01: MISO `20261030_da_expost_lmp.csv` ve `20261030_da_bc.xls` 200 döndü. ISO-NE `WW_DALMP_ISO_20261030.csv` 200 döndü, 1,207 lokasyon. PJM alan adları gridstatus istemci kodundan gelir, PJM belgesinden değil. PJM API'si `api.pjm.com` anahtarsız 403 döndü. ERCOT ve CAISO settlement satırları doğrulanmadı.
:::
