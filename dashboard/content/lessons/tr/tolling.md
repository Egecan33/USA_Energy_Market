---
id: tolling
track: gaz
title: "Santrali değerlemek: tolling ve spread opsiyonu"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: [spark-spread]
sources:
  - title: "EIA, Today in Energy: spark spread tanımı (2013-02-08)"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=9911"
    section: "Spark spread formülü, 7,000 Btu/kWh referansı, 3,412 Btu/kWh"
  - title: "EIA Electric Power Annual, Table 8.2: tested heat rates (2025 verisi)"
    url: "https://www.eia.gov/electricity/annual/html/epa_08_02.html"
    section: "Table 8.2"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ice_electric-2026.xlsx, next-day ICE fiyatları; hub listesi (2026-12-28'de okundu)"
  - title: "MISO day-ahead ex-post LMP dosyası, market date 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB ve EAI.WSTMMP.ARR, LMP satırları, HE 1-24 (EST)"
  - title: "PJM Open Access Transmission Tariff"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf"
    section: "Definitions L-M-N, No-load Cost, PDF s. 102 (2026-06-27'den geçerli, ER26-2319-000)"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105 (2026-12-01'den geçerli)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§5.2.1, PDF s. 47-49"
  - title: "ICE PMI, PJM Western Hub Real-Time Peak (2026-12-28'de okundu)"
    url: "https://www.ice.com/products/6590369"
    section: "Reference Price, peak saatleri HE0800-2300 EPT, NERC tatilleri hariç"
  - title: "ICE ERN, ERCOT North 345kV Real-Time Peak (2026-12-28'de okundu)"
    url: "https://www.ice.com/products/6590337"
    section: "Peak saatleri HE07-22 CPT"
  - title: "MISO BPM-004: FTR and ARR, r29 (2026-07-31'den geçerli)"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§4.10.8.1(c), PDF s. 146: peak saatleri ve tatil listesi"
  - title: "PJM 2026 Business Calendar"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/settlements/2026-business-calendar.pdf"
    section: "NERC 2026 Off-Peak Days"
  - title: "PJM IMM, Q3 2026 State of the Market, Section 7"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec7.pdf"
    section: "Table 7-6, PDF s. 9; teorik net gelir tanımı, PDF s. 5"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "Resource Adequacy, energy-only piyasa, PDF s. 120-121"
  - title: "Abudurexiti, He, Hu ve Sayit, A note on closed-form spread option valuation under log-normal models (arXiv 2109.05431v3, 2024-02-01)"
    url: "https://arxiv.org/pdf/2109.05431"
    section: "Appendix A, denklem 67-68, PDF s. 22-23"
  - title: "Alòs ve León, On the closed-form approximation of short-time random strike options (UPF Working Paper 1347)"
    url: "https://econ-papers.upf.edu/papers/1347.pdf"
    section: "§1 ve §6.1.1, PDF s. 2 ve 24"
  - title: "ISO-NE Day-Ahead Energy Market Historical Offer Report, 2026-08-31"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-energy-offer/hbdayaheadenergyoffer_20260831.csv"
    section: "Başlık satırı: No Load Price, Cold/Intermediate/Hot Startup Price"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§1.10.8(f), PDF s. 304: teklif verisi yaklaşık dört ay sonra yayımlanır"
  - title: "EIA Form EIA-860 Instructions"
    url: "https://www.eia.gov/survey/form/eia_860/instructions.pdf"
    section: "Disclosure of Information: Tested Heat Rate gizlidir"
  - title: "Nodal Exchange, Market Data (2026-12-28'de okundu)"
    url: "https://www.nodalexchange.com/market-data/"
    section: "End-of-Day Futures Report"
  - title: "ICE Report Center (2026-12-28'de okundu)"
    url: "https://www.ice.com/report-center"
    section: "End of day, ICE Futures U.S. energy division: Futures (142), Options (143)"
  - title: "Modo Energy, The state of battery offtake and tolling agreements in ERCOT, part one (2025-09-04)"
    url: "https://modoenergy.com/research/en/battery-bess-offtake-tolling-agreements-route-market-contracts-ercot-explainer-part-one"
    section: "Physical toll, virtual toll, floor, revenue share"
  - title: "Modo Energy, How to price a BESS tolling agreement, part two (2025-09-05)"
    url: "https://modoenergy.com/research/en/pricing-tolling-agreements-guide-ercot-part-two-futures-revenue-forecast-irr"
    section: "ERCOT'ta açıklanan 10 toll, 1.6 GW"
  - title: "Modo Energy, Swaps, Tolls, and Resource Adequacy: battery offtakes in California (2026-09-23)"
    url: "https://modoenergy.com/research/en/caiso-offtake-resource-adequacy-swaps-tolls"
    section: "Kapasite sözleşmelerinin BESS geliri içindeki payı, Eylül 2026"
  - title: "Norton Rose Fulbright, Battery gold rush (2026-08-26)"
    url: "https://www.projectfinance.law/publications/battery-gold-rush"
    section: "Haziran 2026 ortasındaki panel, Brian Hayes (Key Capture Energy): toll süresi ve hyperscaler'lar"
  - title: "Utility Dive, NRG nears 1.2 GW hyperscaler deal (2026-08-06)"
    url: "https://www.utilitydive.com/news/nrg-nears-12-gw-hyperscaler-deal-amid-texas-data-center-pause/827212/"
    section: "Kapasite ödemesine dayalı anlaşma yapısı"
quiz:
  - q: "Örnekteki aralık ayı toll'unda gaz $6.00/MMBtu'ya çıkıyor. Peak $68, off-peak $42, heat rate 7.0, VOM $3, 352 ve 392 saat, 500 MW. Doğru block intrinsic değer hangisidir?"
    choices: ["$3,460,000", "$4,048,000", "$4,500,000", "$9,839,800"]
    answer: 1
    why: "Maliyet 7.0 × 6.00 + 3 = $45/MWh. Peak spread $23, off-peak spread −$3 olur. Toller off-peak'te çalışmaz, bu yüzden off-peak katkısı sıfırdır: 500 × 352 × 23 = $4,048,000. $3,460,000, negatif block'u da toplar. Bu sonuç ATC fiyatı $54.30 ile hesaplanan sonucun aynısıdır ve çalışmama hakkını siler. Fark $588,000'dır."
  - q: "MISO örneğinde santral HE9-HE15 arasında marj negatifken neden 200 MW'ta çalışmaya devam eder?"
    choices: ["Minimum run kısıtı 4 saat olduğu için 15 saat kesintisiz çalışmak zorundadır", "HE11-HE15 köprüsü $7,986'ya mal olur, ikinci start ise $18,000", "Negatif saatlerde make-whole ödemesi aldığı için", "Marj no-load dahil pozitiftir"]
    answer: 1
    why: "Sabah run'ı minimum run gereği HE10'a kadar sürer. Sonraki beş saatte minimum yükteki kayıp $5,736, no-load $2,250'dir, toplam $7,986. Kapatıp akşam yeniden başlatmak $18,000 start ister. Köprü $10,014 daha ucuzdur. Dört saatlik minimum run tek başına bu kararı açıklamaz."
  - q: "Aynı örnekte start cost $18,000'dan $40,000'a çıkıyor. Programa ve değere ne olur?"
    choices: ["Program HE7-HE21 kalır, değer tam $22,000 düşerek $3,303 olur", "Santral akşam run'ına geçer, çünkü start pahalılaştı", "Santral o gün hiç çalışmaz", "Değer değişmez, çünkü start batık maliyettir"]
    answer: 0
    why: "Optimum program da akşam programı da tek start kullanır. Start cost ikisini eşit düşürür, aralarındaki $788'lik fark değişmez. Değer 25,303 − 22,000 = $3,303 olur ve hâlâ pozitiftir. Oysa gazın yalnızca $0.05 artması programı değiştirir, çünkü gaz iki programın MWh farkına etki eder."
  - q: "Kirk örneğinde C = $6.37, block intrinsic $3.70, e^(−rT) = 0.9802. Bugünkü değerle extrinsic kaç dolardır?"
    choices: ["$2.67", "$2.74", "$2.80", "$6.37"]
    answer: 1
    why: "C iskontoludur, $3.70 değildir. Önce aynı temele getir: 3.70 × 0.9802 = $3.63, sonra 6.37 − 3.63 = $2.74. $2.67, iskontolu değerden iskontosuz intrinsic çıkarır. $2.80 da doğru bir sayıdır ama iskontosuz temeldedir: 6.50 − 3.70."
  - q: "Kirk örneğinde elektrik ve gaz korelasyonu ρ 0.6'dan 0.9'a çıkıyor. Opsiyon değeri ne olur?"
    choices: ["Artar, çünkü piyasalar daha sıkı bağlıdır", "Düşer, spread volatilitesi 48.9%'dan 27.6%'ya iner, C $4.68 olur", "Değişmez, çünkü ρ yalnızca gaz bacağını etkiler", "Sıfır olur"]
    answer: 1
    why: "Opsiyon iki fiyatın farkına yazılıdır. İki fiyat birlikte hareket ederse fark az oynar. Formüldeki −2ρσ₁σ₂a terimi tam bunu yapar. ρ 0.3'te σ 63.3% ve C $7.58 olur, ρ 0.9'da σ 27.6% ve C $4.68 olur."
---

Tolling, bir santralin üretim hakkını kiralamaktır. **Toller** (sözleşmeyi alan taraf) santral sahibine her ay sabit bir **capacity fee** (kapasite bedeli, $/kW-month) öder, yakıtı kendisi getirir ve elektriği kendisi alır. Karşılığında gazı elektriğe çevirme hakkını satın alır, çevirme zorunluluğunu değil. Bu hak, spark spread üzerine yazılmış bir opsiyondur. ABD'de bir gaz santralinin fiyatı, bir bataryanın gelir sözleşmesi ve bir yatırımın finansmanı bu hesaba dayanır. ERCOT'ta Eylül 2025'e kadar 1.6 GW'lik 10 batarya toll'u açıklandı ve koşulları büyük ölçüde bilinmiyordu. Haziran 2026'daki bir enerji finansmanı konferansında bir batarya geliştiricisinin CEO'su, toll'ların genellikle 15 yıl veya daha uzun sürdüğünü ve hyperscaler'ların önceki altı ayda toll'a daha açık hale geldiğini söyledi. Toll fiyatları nadiren kamuya açıklandığı için değeri kendin hesaplamak zorundasın.

## Nasıl çalışır

Toll, santralin iki riskini iki tarafa ayırır.

| Taraf | Ne yapar | Ne alır | Hangi riski taşır |
|---|---|---|---|
| Santral sahibi | Santrali işletir, garantileri sağlar | Sabit capacity fee | Availability (kullanılabilirlik) ve garanti sınırları içinde heat rate riski |
| Toller | Fee öder, gazı getirir, elektriği alır | Spark spread'in tamamı | Elektrik fiyatı, gaz fiyatı, baz, dağıtım kararı |

**Heat rate** (ısı oranı), bir MWh elektrik için yakılan yakıttır, MMBtu/MWh cinsindendir. **Spark spread** ise elektrik fiyatından yakıt maliyetini düşünce kalan marjdır. Hesabı [spark spread dersinde](#ders-spark-isi-orani).

Sözleşme biçimleri kontrolün kimde olduğuna göre değişir. Bu ayrım batarya piyasası için yazılmıştır, ama aynı mantık gaz santraline uyar:

- **Physical toll.** Offtaker (alıcı) santrali planlar ve piyasaya teklif verir.
- **Virtual toll.** Sahip işletir, offtaker piyasa riskini swap ile üstlenir.
- **Floor plus share.** Sahip asgari bir ödeme ve üst getiriden pay alır.
- **Revenue share.** Taban yoktur, gelir bölüşülür.

Veri merkezi anlaşmalarında yakın bir yapı görülür. NRG, Ağustos 2026'da Teksas'ta 1.2 GW'lik bir kombine çevrim anlaşması duyurdu ve anlaşma henüz kesinleşmemişti. Süre en az 15 yıl olacak, nakit akışının yüzde 95'ten fazlası kapasite ödemelerinden gelecekti (Utility Dive, 2026-08-06). Haber buna toll demez, ama sabit bedel fikri aynıdır.

Toll'un değeri üç katmanda hesaplanır. Her katman bir öncekinin görmediğini ekler.

1. **Block intrinsic.** Forward eğrisine bakar. Ay içinde peak ve off-peak block'ları ayrı ayrı sorar: bu block'ta spread pozitif mi? Bugün görünen değeri verir.
2. **Commitment kısıtlı intrinsic.** Santrali gerçek bir makine gibi ele alır. Santralin start maliyeti, no-load maliyeti ve minimum çalışma süresi vardır. Bu yüzden her pozitif saati yakalayamaz.
3. **Extrinsic.** Fiyatlar hareket edeceği için çalışmama hakkının ek değeridir. Spread sıfıra yakınken en büyüktür.

Bu ders sözleşmeyi alan tarafın değerini hesaplar. Toller'ın ödemeye razı olduğu en yüksek fee, kabaca beklediği toplam değerdir.

## Hesap

Tolling değerini tanımlayan bir tarife veya manuel yoktur. Bu formüller piyasa uygulamasıdır ve özel sözleşmelerde kalır. Spread tanımı EIA'dandır. No-load tanımı PJM OATT'tan, make-whole formülü PJM M28'dendir. Opsiyon formülü yayımlanmış makalelerden gelir. Kalanını kural değil, yöntem olarak oku.

### 1. Aylık block intrinsic

::: formul
$$V^{I}_m=K\sum_{b\in\{on,off\}}H_{b,m}\,\max\left(F_{b,m}-HR\,F^g_{m}-V,\ 0\right)$$

$$\Pi_m=V^{I}_m-1000\,K\,f$$

$$H^{on}_m=16\times N^{wd}_m,\qquad H^{off}_m=H^{tot}_m-H^{on}_m,\qquad H^{tot}_m=24\times D_m+\Delta^{DST}_m$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $V^{I}_m$ | $m$ ayının block intrinsic değeri | $ |
| $\Pi_m$ | Fee sonrası toller'ın intrinsic kazancı | $ |
| $K$ | Toll edilen kapasite | MW |
| $H_{b,m}$ | $b$ block'unun saat sayısı | saat |
| $F_{b,m}$ | Block için elektrik forward fiyatı | $/MWh |
| $F^g_m$ | Santrale teslim gaz forward fiyatı, hub artı baz | $/MMBtu |
| $HR$ | Heat rate | MMBtu/MWh |
| $V$ | Variable O&M (değişken bakım işletme) | $/MWh |
| $f$ | Capacity fee | $/kW-month |
| $N^{wd}_m$ | NERC tatili olmayan hafta içi gün sayısı | gün |
| $D_m$ | Takvim günü | gün |
| $\Delta^{DST}_m$ | Saat değişimi: geri alınan ayda +1, ileri alınan ayda −1, diğerlerinde 0 | saat |

1000 çarpanı MW'ı kW'a çevirir. $9/kW-month, 12 ay ve 365 gün üzerinden $295.89/MW-day eder. Kapasite fiyatlarıyla kıyaslarken bu çevrimi kullan.

$\max(\cdot,0)$ opsiyonu taşıyan terimdir. Spread negatifse toller çalıştırmaz ve kaybetmez. EIA'nın spark spread tanımı boru hattı maliyetini ve diğer değişken maliyetleri dışarıda bırakır. Bu nedenle $F^g$ teslim fiyatı olmalı, $V$ de ayrıca düşülmelidir. RGGI eyaletlerinde veya California'da karbon maliyeti de eklenir: $HR\times e_g\times A$. RGGI short ton ile fiyatlanır, bu yüzden 0.053 metrik ton/MMBtu değil, 0.0583 short ton/MMBtu kullan. Yoksa ek maliyet yüzde 9 düşük çıkar.

Block saati hub'a göre değişir. NERC tatilleri New Year's, Memorial Day, Fourth of July, Labor Day, Thanksgiving ve Christmas'tır. Pazara denk gelen tatil pazartesiye kayar (MISO BPM-004 §4.10.8.1(c)). Cumartesiye denk gelen kaymaz: NERC'in 2026 listesinde 4 Temmuz cumartesi günüdür.

| Hub | Peak penceresi | Kaynak |
|---|---|---|
| PJM Western Hub | HE08-HE23 EPT, pazartesi-cuma | ICE PMI |
| ERCOT North 345kV | HE07-HE22 CPT | ICE ERN |
| MISO (FTR peak tanımı) | HE07-HE22 EST, yaz saati yok | BPM-004 |

**HE** (hour ending) saatin bitişini söyler: HE08, 07:00 ile 08:00 arasıdır.

### 2. Commitment kısıtlı günlük değer

::: formul
$$\max_{p,u,v}\ \sum_{t}\left[(P_t-HR\,G-V)\,p_t-c^{nl}u_t-c^{s}v_t\right]$$

$$\text{s.t.}\quad P^{min}u_t\le p_t\le P^{max}u_t,\quad u_t-u_{t-1}\le v_t,\quad\sum_{s=t-T^{up}+1}^{t}v_s\le u_t,\quad u_t,v_t\in\{0,1\}$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $P_t$ | $t$ saatinin elektrik fiyatı | $/MWh |
| $G$ | Santrale teslim gaz fiyatı, gün içinde sabit varsayılır | $/MMBtu |
| $p_t$ | Üretim | MW |
| $u_t$ | Çalışıyor mu, 1 veya 0 | ikili |
| $v_t$ | O saatte start var mı, 1 veya 0 | ikili |
| $c^{nl}$ | No-load cost: PJM OATT'a göre senkron bir ünitenin teorik olarak sıfır MW'ta çalışmasının saatlik maliyeti | $/h |
| $c^{s}$ | Start cost | $ |
| $P^{min},P^{max}$ | Minimum ve maksimum yük | MW |
| $T^{up}$ | Minimum up time (asgari çalışma süresi) | saat |

Bu bir **MILP**'tir (mixed-integer linear program, tam sayılı doğrusal program). Küçük bir unit commitment problemidir. Örnek HiGHS çözücüsüyle sıfır boşlukla çözüldü. Üç kısıt sırasıyla şunu söyler: çalışıyorsan $P^{min}$ ile $P^{max}$ arasında üretirsin. Kapalıyken açılırsan start ödersin. Açıldıysan $T^{up}$ saat açık kalırsın. Model güne kapalı başlar ($u_0=0$). Rampa sınırı, heat rate eğrisi, arıza ve yakıt kısıtı yoktur.

Bu değer santralin kendi programını seçtiğini varsayar. ISO piyasasında santral aynı parametrelerle day-ahead teklif verebilir ve **make-whole** (zarar telafisi) alabilir. Bu da değere bir taban ekler. PJM'de operating reserve credit, MISO'da RSG, ISO-NE'de NCPC bu tabandır. PJM'in günlük formülü (M28 §5.2.1):

::: formul
$$\text{DA OR Credit}_{u,d}=\max\Bigl(\sum_{h}\text{Offer}^{DA}_{u,h}-\sum_{h}q^{DA}_{u,h}\lambda^{DA}_{u,h},\ 0\Bigr)$$
:::

$\text{Offer}$ start, no-load ve enerji teklifinin toplamıdır, $q$ MWh'tir, $\lambda$ LMP'dir. M28 ardından bir offset düşer: sıfır ile day-ahead target eksi balancing target'tan büyük olanı. Yani açığı real-time'da küçülen ünite daha az alır. Yukarıdaki formül bu adımı içermez. Ayrıntı [uplift dersinde](#ders-uplift-mantigi).

### 3. Spread opsiyonu: Kirk yaklaşımı

Kirk yaklaşımı $\max(F_1-F_2-V,0)$ ödemesini fiyatlar. $V$ sıfır değilse $F_2+V$ log-normal değildir ve tam bir kapalı çözüm yoktur. Kirk, $F_2+V$'yi tek bir log-normal fiyat gibi ele alır. Makaleler bu strike'ı $K$ ile yazar. Burada $K$ kapasite olduğu için aynı terime $V$ denir.

::: formul
$$C=e^{-rT}\left[F_1N(d_1)-(F_2+V)N(d_2)\right]$$

$$d_1=\frac{\ln\left(F_1/(F_2+V)\right)+\tfrac12\sigma^2T}{\sigma\sqrt T},\qquad d_2=d_1-\sigma\sqrt T$$

$$\sigma=\sqrt{\sigma_1^2-2\rho\,\sigma_1\sigma_2a+(\sigma_2a)^2},\qquad a=\frac{F_2}{F_2+V}$$

$$V^{E}=C-e^{-rT}\max(F_1-F_2-V,\ 0)$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $C$ | Opsiyon değeri, bugünkü para | $/MWh |
| $V^{E}$ | Extrinsic değer, bugünkü para | $/MWh |
| $F_1$ | Elektrik forward | $/MWh |
| $F_2$ | $HR\times F^g$, yakıt bacağı | $/MWh |
| $\sigma_1,\sigma_2$ | Elektrik ve gazın yıllık volatilitesi | yıllık oran |
| $\rho$ | Elektrik ile gaz korelasyonu | oran |
| $a$ | Yakıtın toplam maliyet içindeki payı | oran |
| $T$ | Vadeye kalan süre | yıl |
| $r$ | İskonto oranı | yıllık |
| $N$ | Standart normal dağılım fonksiyonu | |

$V=0$ olursa formül Margrabe'in exchange option'ına (değişim opsiyonu) iner ve o çözüm tamdır. Formül iki açık makaleyle karşılaştırıldı: Abudurexiti ve diğerleri (2024), Appendix A, ile Alòs ve León, §6.1.1. İlki fiyatın ikinci teriminin önüne artı işareti basmıştır. Bu bir baskı hatasıdır, çünkü ödeme o terimi çıkarır. Kirk (1995) ve Margrabe (1978) makalelerinin özgün metinleri okunmadı. $\rho$ 1'e yaklaştıkça Kirk'ün daha az doğru olması beklenir (Alòs ve León, PDF s. 24).

### Piyasalar nerede ayrılır

| Piyasa | Fark | Değere etkisi |
|---|---|---|
| PJM | RPM kapasite geliri vardır | Sahip fixed cost'un bir kısmını kapasiteden geri alabilir |
| ERCOT | Energy-only, kapasite piyasası yoktur | Toll sabit maliyeti spread ve ancillary services ile geri almalıdır. Kıtlık fiyatı kuyruğu kalınlaştırır, bu yüzden log-normal model değeri düşük gösterir. Bu son cümle yorumdur, kaynaklı bir sonuç değildir |
| CAISO | Modo'nun 292 BESS'in 193'ünü kapsayan verisine göre Eylül 2026'da RA ve offtake sözleşmeleri batarya gelirinin yüzde 80'idir | Kapasite tipi sözleşmeler ana gelirdir |
| PJM, MISO, ISO-NE | Make-whole sırasıyla operating reserve credit, RSG, NCPC | Teklif verilen santrale taban ekler |

Kirk yöntemi piyasadan bağımsızdır. Değişen girdilerdir.

::: dikkat
**ATC fiyatıyla değerleme opsiyonu siler.** Tek bir around-the-clock ortalama iki block'u birleştirir. Gaz $6.00 iken off-peak spread −$3 olur. ATC $54.30 ile değer $3,460,000 çıkar. Block'larla değer $4,048,000'dır. Aradaki $588,000, off-peak'te çalışmama hakkıdır.

**Block intrinsic santral değeri değildir.** Şekli görmez, ama sürtünmeyi de görmez. Aşağıdaki MISO gününde block $35,665, sürtünmesiz saatlik $59,105, commitment kısıtlı $25,303 verir. Oran bu güne ve bu girdilere özgüdür, yönü geneldir.

**Hub fiyatı santralin fiyatı değildir.** Forward hub'da, santral node'da fiyatlanır. Örnekteki toll'da $1/MWh'lik peak bazı ayda $176,000 eder. Aynı MISO gününde HE18'de hub $77.34, EAI.WSTMMP.ARR $109.48'di: fark +$32.14. Ayrıntı [baz riski dersinde](#ders-baz-riski).

**İskontolu ile iskontosuzu karıştırma.** $6.37 iskontoludur, $3.70 değildir. Doğrudan çıkarmak $2.67 verir ve yanlıştır. Bugünkü değerle $2.74, iskontosuz $2.80 bulursun.

**Kirk örneği ayı tek karar sayar.** Gerçek toller günlük karar verir, ama her start'ı da öder. Bu ders iki etkiyi birlikte fiyatlamaz. $C$'yi kesin santral değeri diye okuma.
:::

## Örnek

::: ornek
**Bölüm A, temsilî: aralık 2026 block intrinsic.** 500 MW, peak forward $68, off-peak forward $42, santrale teslim gaz $3.55, heat rate 7.0, VOM $3, fee $9/kW-month. Fiyatlar örnektir. Python ile çalıştırıldı.

1. Saatler: aralıkta 23 hafta içi gün var, Christmas cuma günü. $N^{wd}=22$, $H^{on}=22\times16=352$, $H^{off}=744-352=392$.
2. Yakıt: $7.0\times3.55=24.85$. Maliyet: $24.85+3=27.85$ dolar/MWh.
3. Peak spread: $68-27.85=40.15$. Off-peak spread: $42-27.85=14.15$.
4. Peak katkısı: $500\times352\times40.15=$ $7,066,400. Off-peak katkısı: $500\times392\times14.15=$ $2,773,400.
5. $V^{I}=$ $9,839,800. Birim olarak $9,839,800 / 500,000 = $19.68/kW-month.
6. Fee: $1000\times500\times9=$ $4,500,000. Toller'a kalan intrinsic **$5,339,800**.

Off-peak spread gaz $5.57/MMBtu'da, peak spread gaz $9.29/MMBtu'da sıfır olur. Gaz $5.00'de $V^{I}$ $6,064,000, fee sonrası +$1,564,000 olur. Gaz $6.00'da $4,048,000 ve −$452,000 olur. EIA'nın 2025 kombine çevrim tested heat rate'i 7.535 kullanılırsa $V^{I}$ $9,133,279'a iner, yani $706,521 azalır.

**Bölüm B, gerçek fiyat, temsilî santral: bir günlük commitment.** MISO INDIANA.HUB day-ahead LMP'leri, 2026-10-30 cuma. Fiyatlar dosyadan yeniden okundu. Santral: 500 MW, $P^{min}$ 200 MW, heat rate 7.0, VOM $3, no-load $450/h, start $18,000, minimum run 4 saat. Gaz $5.10'dur ve o da temsilîdir. Marjinal maliyet $7.0\times5.10+3=38.70$ dolar/MWh. HE değerleri EST'dir.

| HE | LMP | Marj | Optimum MW |
|---|---:|---:|---:|
| 1 | 31.96 | −6.74 | 0 |
| 2 | 31.24 | −7.46 | 0 |
| 3 | 30.30 | −8.40 | 0 |
| 4 | 30.41 | −8.29 | 0 |
| 5 | 32.39 | −6.31 | 0 |
| 6 | 38.27 | −0.43 | 0 |
| 7 | 54.60 | 15.90 | 500 |
| 8 | 50.58 | 11.88 | 500 |
| 9 | 32.01 | −6.69 | 200 |
| 10 | 28.81 | −9.89 | 200 |
| 11 | 30.56 | −8.14 | 200 |
| 12 | 31.00 | −7.70 | 200 |
| 13 | 32.92 | −5.78 | 200 |
| 14 | 34.85 | −3.85 | 200 |
| 15 | 35.49 | −3.21 | 200 |
| 16 | 39.73 | 1.03 | 500 |
| 17 | 48.86 | 10.16 | 500 |
| 18 | 77.34 | 38.64 | 500 |
| 19 | 64.24 | 25.54 | 500 |
| 20 | 51.49 | 12.79 | 500 |
| 21 | 40.97 | 2.27 | 500 |
| 22 | 37.08 | −1.62 | 0 |
| 23 | 35.29 | −3.41 | 0 |
| 24 | 35.83 | −2.87 | 0 |

Değerin dökümü:

| Kalem | Hesap | $ |
|---|---|---:|
| HE7-HE8, 500 MW | $500\times(15.90+11.88)$ | 13,890 |
| HE9-HE15, 200 MW | 200 × saatlik marjların toplamı | −9,052 |
| HE16-HE21, 500 MW | 500 × saatlik marjların toplamı | 45,215 |
| No-load, 15 saat | $15\times450$ | −6,750 |
| Bir start | | −18,000 |
| **Toplam** | | **25,303** |

Kararların nedeni:

| Program | Değer $ | Neden |
|---|---:|---|
| Sürtünmesiz, 8 pozitif saatte 500 MW | 59,105 | Fiziksel olarak mümkün değildir |
| Block intrinsic, HE7-HE22 ortalama marj $4.46 | 35,665 | Off-peak ortalaması −$5.49, block çalışmaz |
| Yalnızca sabah, HE7-HE10 | −9,226 | Start'ı tek başına geri kazanamaz |
| İki ayrı run, HE7-HE10 ve HE16-HE21 | 15,289 | İki start |
| Yalnızca akşam, HE16-HE21 | 24,515 | Tek start, sabah yok |
| **Tek run, HE7-HE21** | **25,303** | Optimum |

Sürtünme naif değerin yüzde 57.19'unu alır. Sabah tek başına zarar eder, ama start akşam için zaten ödeniyorsa eklemek kârlıdır. Optimum, akşam programını yalnızca **$788** geçer: $13,890-9,052-9\times450$. İki program da tek start kullandığı için bu fark start cost'a bağlı değildir. Start $40,000 olsa program aynı kalır, değer $3,303 olur.

Fark gaza karşı çok hassastır. HE7-HE15 arası 2,400 MWh üretir ve gazdaki her dolar $2,400\times7=16,800$ dolar eder. Sabit bir HE16-HE21 akşam run'ına karşı başabaş artış $788/16,800=$ $0.047/MMBtu'dur. Gerçek geçiş daha erken gelir, çünkü akşam run'ı da değişir. Gaz arttıkça HE16 $450'lık no-load'unu karşılayamaz olur. Rakip program böylece HE17-HE21'dir ve gaz $5.10'da $24,450 eder. Ona olan fark $853 ve 2,900 MWh'tir, yani başabaş $853/(2,900\times7)=$ $0.042/MMBtu'dur. MILP'i yeniden çözmek bunu doğrular. Gaz $5.14'te program aynı kalır ve değer $23,791 olur. Gaz $5.15'te start HE17'ye kayar ve değer $23,575 olur. HE16'nın marjı o zaman 0.68'dir ve $500\times0.68=340$ dolar no-load'u karşılamaz.

Köprü hesabı: sabah run'ı minimum run gereği HE10'a kadar sürer. HE11-HE15 köprüsü $5,736 minimum yük kaybı ve $2,250 no-load, toplam $7,986 tutar. İkinci start $18,000'dır. Köprü $10,014 daha ucuzdur.

Make-whole tabanı: teklifler maliyete eşit olsun ve ISO santrali yalnızca HE7-HE10 için seçsin. Teklif toplamı $73,980, gelir $64,754 olurdu. Formüldeki kredi $9,226 eder, yani tam olarak sabah run'ının zararı. ISO'nun seçtiği bu run'da santral zarar etmez. Bu satır temsilîdir.

Doğrulama: bir ve iki run'lı tüm programlar MILP olmadan tek tek sayıldı. Sonuç aynıdır: $25,303 ve HE7-HE21.

**Bölüm C, temsilî: Kirk ile extrinsic.** Yakın parada bir geçiş ayı peak block'u. $F_1=34$, gaz 3.90, heat rate 7.0, $V=3$, $\sigma_1=60\%$, $\sigma_2=50\%$, $\rho=0.60$, $T=0.5$, $r=4\%$.

1. $F_2=7\times3.90=27.30$. $F_2+V=30.30$.
2. $a=27.30/30.30=0.9010$. $\sigma_2a=0.4505$.
3. $\sigma^2=0.36-2(0.6)(0.6)(0.4505)+0.4505^2=0.2386$, $\sigma=0.4885$, $\sigma\sqrt T=0.3454$.
4. $\ln(34/30.30)=0.1152$. $d_1=0.5063$, $d_2=0.1609$. $N(d_1)=0.6937$, $N(d_2)=0.5639$.
5. Köşeli parantez: $23.5846-17.0863=6.4983$. İskonto $e^{-0.02}=0.9802$.
6. $C=$ **$6.37/MWh**. Kirk'ün kısayolu olmadan, iki log-normal fiyat üzerinden sayısal integral $6.3710 verir. Kirk $6.3696 verir.
7. Block intrinsic $34-27.30-3=3.70$ dolar, bugünkü değeri 3.63 dolar.
8. $V^{E}=6.3696-3.6267=$ **$2.74/MWh**. İskontosuz temelde $6.4983-3.70=2.80$ dolar. Değerin yüzde 43'ü extrinsic'tir.
9. 500 MW ve 352 saat için: $6.3696\times500\times352=$ $1,121,056, yani $2.24/kW-month. Bunun $638,305'i intrinsic, $482,751'i extrinsic'tir.

$2.24 yalnızca peak block'tur. Off-peak'i içermez. Bu yüzden tüm ay için ödenen $9 fee ile doğrudan kıyaslanmaz.

Extrinsic spread sıfıra yakınken en büyüktür. Yalnızca $F_1$ değişiyor:

| $F_1$ $/MWh | $C$ | Intrinsic, bugünkü değer | Extrinsic |
|---:|---:|---:|---:|
| 26 | 2.04 | 0.00 | 2.04 |
| 30 | 3.91 | 0.00 | 3.91 |
| 34 | 6.37 | 3.63 | 2.74 |
| 42 | 12.57 | 11.47 | 1.11 |
| 68 | 37.00 | 36.95 | 0.05 |

Bölüm A'nın peak block'unda gaz $3.55 ile $F_2=24.85$ olur. Aynı volatilitelerle $C=$ $39.38, bugünkü değerle intrinsic $39.35, extrinsic $0.02/MWh çıkar. Yani yaz ve kış block'ları intrinsic'i, geçiş ayları extrinsic'i taşır.

Girdi hassasiyeti, $F_1=34$ için:

| Değişen girdi | $\sigma$ | $C$ |
|---|---:|---:|
| Temel durum | 0.4885 | 6.37 |
| $\rho=0.3$ | 0.6331 | 7.58 |
| $\rho=0.9$ | 0.2764 | 4.68 |
| $\sigma_1=80\%$ | 0.6407 | 7.64 |
| $T=0.25$ | 0.4885 | 5.26 |
| $T=1$ | 0.4885 | 7.90 |

**Bölüm D, gerçek kıyas noktası.** PJM IMM, yeni bir kombine çevrim için Ocak-Eylül 2026 teorik enerji net gelirini AEP'de $170,882/MW, APS'te $253,853/MW verir (Q3 raporu, Table 7-6). Dokuz aya ve kW'a bölünce $18.99 ve $28.21/kW-month eder. 500 MW için AEP rakamı $85.44 milyon eder. IMM bunları teorik diye etiketler. Start maliyetini ve dört saatlik minimum run'ı içerir, kapasite gelirini içermez. $9 fee ise varsayımdır, çünkü toll'lar için kamuya açık bir fiyat serisi yoktur.

**Bölüm E, temsilî: toll zarar da edebilir.** 100 MW batarya, varsayılan $9/kW-month. Sahip yılda $10.8 milyon alır. Merchant gelir $70/kW-year ise toller $7 milyon toplar, $10.8 milyon öder ve $3.8 milyon kaybeder. Sahibin geliri değişmez.
:::

## Laboratuvar

Fiyatı önce 68, sonra 42 yap, G 3.10, Bg 0.45, HR 7, V 3 ve karbonu 0 bırak, 40.15 ve 14.15 marjlarını bul, sonra gazı artırıp off-peak marjın sıfırı geçtiği noktayı gör.

{{lab:spark-spread}}

## Veride nerede görürsün

::: veri
**Toll fiyatı.** Bunu yayımlayan bir ISO veya borsa kaynağı bulunamadı. Koşullar özeldir ve Modo, ERCOT toll koşullarını "largely unknown" diye tanımlar. Bazı fiyatlar şirket bildirimlerinden okunabilir; Modo California sözleşmelerini böyle fiyatladı. Bunun dışında değeri girdilerden hesaplarsın.

**Saatlik gerçek fiyat.** MISO'da `YYYYMMDD_da_expost_lmp.csv`. Satırlar `Node, Type, Value`, ardından `HE 1` ile `HE 24` gelir. `Value` sütununda `LMP`, `MCC` veya `MLC` yazar. Örnekteki satır `INDIANA.HUB`, `Hub`, `LMP`. Saatler EST'dir. PJM saatlik fiyatları Data Miner 2'dedir.

**Forward elektrik.** ICE'ın Report Center sayfası ABD enerji sözleşmeleri için gün sonu futures raporlarını listeler (rapor 142) ve CSV paketlerini abonelikle satar. Nodal Exchange, settlement fiyatlarını içeren End-of-Day Futures Report'u bir CAPTCHA'nın arkasında yayımlar. İki rapor da bu ders için açılmadı. Next-day fiyatlar için EIA `ice_electric-2026.xlsx` dosyasını yayımlar. Alanları arasında `Price hub`, `Trade date`, `Delivery start date`, `Delivery end date`, `Wtd avg price $/MWh`, `Daily volume MWh` vardır. Bu dosya next-day işlemlerdir, aylık forward değildir. Hub'lar arasında PJM WH Real Time Peak ve Indiana Hub RT Peak vardır. EIA'nın sayfası ERCOT North'u listeler, ama 2026 dosyasında ona ait satır yoktur (2026-12-28'de okundu).

**Gaz forward.** Bu derste gerçek gaz forward fiyatı kullanılmadı. Gaz girdileri temsilîdir.

**Heat rate ve santral parametreleri.** Filo ortalaması: EIA Electric Power Annual Table 8.2. 2025 değerleri kombine çevrim 7,535, gas turbine 10,975 Btu/kWh. Santral bazında EIA-923 yakılan yakıtı ve üretimi verir, yani işletme heat rate'ini hesaplayabilirsin. EIA, Form EIA-860'ta bildirilen tested heat rate'leri gizli tutar. Start ve no-load teklifleri gecikmeyle ve santral adı olmadan yayımlanır. ISO-NE'nin `hbdayaheadenergyoffer` dosyasında `No Load Price` ile cold, intermediate ve hot startup fiyatları vardır. PJM teklif verisini yaklaşık dört ay sonra yayımlar (`energy_market_offers`).

**Volatilite.** Ücretsiz bir implied volatility kaynağı bulunamadı. Opsiyon settlement fiyatlarından türetilebilir. ICE (rapor 143) ve Nodal gün sonu options raporlarını listeler; burada açılmadılar.

**Gerçekleşmiş marj.** PJM IMM State of the Market, Section 7, Table 7-6: yeni kombine çevrimin teorik net geliri, bölge bazında.
:::
