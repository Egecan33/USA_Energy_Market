---
id: vadeli-urunler
track: ftr
title: "Vadeli ürünler: 5x16, aylık future, opsiyon"
minutes: 30
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: []
sources:
  - title: "ICE PMI, PJM Western Hub Real-Time Peak Mini Fixed Price Future (2026-11-01'de okundu)"
    url: "https://www.ice.com/products/6590369"
    section: "Contract Size, Listing Cycle, Last Trading Day, Final Settlement, Reference Price, peak saatleri; kurallar Chapter 18"
  - title: "ICE OPJ, PJM Western Hub Real-Time Off-Peak"
    url: "https://www.ice.com/products/6590424"
    section: "Off-peak saatleri ve ortalama metni, 86 aya kadar listeleme"
  - title: "ICE PJC, PJM Western Hub Day-Ahead Peak"
    url: "https://www.ice.com/products/6590366"
    section: "DA LMP endeksi, 50 aya kadar listeleme"
  - title: "ICE PDQ, Daily Look Back"
    url: "https://www.ice.com/api/productguide/spec/6590473/pdf"
    section: "Spesifikasyon PDF, 2026-11-01 tarihli, 800 MWh"
  - title: "ICE ERN, ERCOT North 345kV Real-Time Peak"
    url: "https://www.ice.com/products/6590337"
    section: "SPP endeksi, HE07-22 CPT, altıncı clearing iş günü ödeme"
  - title: "ICE ADR, AEP Dayton Day-Ahead Energy + Congestion"
    url: "https://www.ice.com/products/81935217"
    section: "Endeks tanımı, son işlem günü"
  - title: "ICE option on PMI (2026-11-01'de okundu)"
    url: "https://www.ice.com/products/6590526"
    section: "Settlement, Option Style, Last Trading Day, strike aralıkları"
  - title: "ICE PJG, PJM Western Hub Real-Time Peak Average Price Option"
    url: "https://www.ice.com/products/65898926"
    section: "Option Style European, Automatic Only, RT peak LMP ortalaması"
  - title: "ICE ürün listesi"
    url: "https://www.ice.com/api/productguide/info/codes/all/csv"
    section: "PW2, PW8, PJJ, PJW, PMJ, TB4, ERCOT ancillary futures, tarihsiz liste"
  - title: "PJM Manual 06: Financial Transmission Rights, Rev. 35 (yürürlük 2026-09-24)"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§6.1, on-peak penceresi"
  - title: "MISO BPM-004: FTR and ARR"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§4.10.8.1(c), NERC tatil listesi, Pazar kuralı, HE07-22 EST"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.7.3.4, on-peak HE08-23"
  - title: "PJM Hub Definitions"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx"
    section: "WESTERN HUB, 89 bus, faktör toplamı"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "rt_hrl_lmps, da_hrl_lmps, agg_definitions"
  - title: "gridstatus pjm.py"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/pjm.py"
    section: "total_lmp_da, system_energy_price_da, congestion_price_da, marginal_loss_price_da alan adları"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ice_electric-2026.xlsx, iki haftada bir, teslimat 2026-10-28 satırı"
  - title: "CFTC Commitments of Traders, Disaggregated Futures Only"
    url: "https://publicreporting.cftc.gov/resource/72hh-3qpy.json"
    section: "Rapor tarihi 2026-10-27, open_interest_all, contract_units"
  - title: "Nodal Exchange power"
    url: "https://www.nodalexchange.com/products/power/"
    section: "Hub, zone, node; saatlik kontratlar; aylık ve takvim yılı opsiyonları"
  - title: "CME PJM Western Hub Peak Calendar-Month Real-Time LMP"
    url: "https://cmegroup.com/markets/energy/electricity/pjm-western-hub-peak-calendar-month-real-time-lmp.contractSpecs.html"
    section: "L1, yalnızca arama özetinden, sayfa 403 döndü"
  - title: "NYMEX Rulebook Chapter 1177"
    url: "https://www.cmegroup.com/rulebook/NYMEX/11/1177.pdf"
    section: "L1 opsiyonu, yalnızca arama özetinden"
quiz:
  - q: "Kasım 2026'da peak $60, off-peak $40. Peak 320 saat, off-peak 401 saat. ATC fiyatı kaçtır?"
    choices: ["$50.000", "$48.889", "$48.877", "$51.123"]
    answer: 2
    why: "ATC saat ağırlıklıdır: (60 × 320 + 40 × 401) / 721 = $48.877. $50 basit ortalamadır ve off-peak saatlerinin fazlasını görmez. $48.889, ayı 720 saat sayar ve 1 Kasım'daki geri alınan saati unutur. $51.123, iki saat sayısını ters koyar."
  - q: "Mart 2027 PMI'dan 5 lot $60.00'dan long açtın. Final settlement $57.50 geldi. Kâr veya zarar nedir?"
    choices: ["−$200", "−$4,400", "−$4,600", "+$4,600"]
    answer: 2
    why: "Mart 2027'de 23 peak gün var, yani bir lot 368 MWh'tir. 5 × 368 × (57.50 − 60.00) = −$4,600. −$4,400 aralığın 352 saatini kullanır, oysa lot her ay değişir. −$200 lotu 16 MWh sanar."
  - q: "Aralık 2026'da hafta içi off-peak ortalaması $50, hafta sonu ve tatil ortalaması $30. 22 ve 9 gün, 176 ve 216 saat. Alıcı off-peak yükünü bir OPJ lotuyla korur. OPJ'nin eşit gün ağırlıklı okunduğunu varsay. Fark nedir?"
    choices: ["Fark yok, ikisi de aynı saatlerin ortalamasıdır", "OPJ fiziksel maliyetten $5.21/MWh yüksek uzlaşır, lotta $2,043.87 fazla ödeme gelir", "OPJ fiziksel maliyetten $5.21/MWh düşük uzlaşır, lotta $2,043.87 eksik ödeme gelir", "OPJ $1.56/MWh yüksek uzlaşır"]
    answer: 1
    why: "Gün ağırlıklı: (22 × 50 + 9 × 30) / 31 = $44.19. Saat ağırlıklı: (176 × 50 + 216 × 30) / 392 = $38.98. Fark $5.21, 392 MWh'te $2,043.87. Yön, ucuz günlerin hangi bloğa düştüğüne bağlıdır: burada ucuz hafta sonu saatleri fiziksel maliyette daha ağır basar. Bu yüzden off-peak baz riski tek yönlü değildir."
  - q: "PMI call'unu $75 strike ile aldın ve bir Aralık lotu için $2,056.17 prim ödedin. Vadede future $80. Exercise ettin, satmadın ve pozisyonu ay sonuna taşıdın. Final settlement $70. Lot 352 MWh. Toplam sonuç nedir?"
    choices: ["−$2,056.17, çünkü zarar primle sınırlıdır", "−$296.17", "−$3,816.17", "+$1,760.00"]
    answer: 2
    why: "Exercise, opsiyonu $75'ten long future'a çevirir. Sonrasında zarar artık primle sınırlı değildir. 352 × (70 − 75) − 2,056.17 = −$3,816.17. Primle sınır, ancak exercise etmezsen geçerlidir. −$296.17, future'ı vadede $80'den kapatsaydın çıkan sonuçtur. Ortalama fiyat opsiyonunda böyle bir aşama yoktur, çünkü doğrudan ayın ortalamasına uzlaşır."
  - q: "Örnekte APO $8.92, aylık opsiyon $5.84. APO'yu da yüzde 45 günlük volatiliteyle hesaplarsan $6.04 çıkar. Bu ne gösterir?"
    choices: ["APO yapısı gereği aylık opsiyondan yaklaşık $3 pahalıdır", "$3.08'lik farkın $2.88'i yüzde 60 varsayımından, yalnızca $0.20'si yapıdan gelir", "Ortalama almak volatiliteyi artırır, bu yüzden APO pahalıdır", "Fark moment matching hatasıdır"]
    answer: 1
    why: "Ortalama almak aynı volatilitede değeri düşürür: yüzde 45 ile bitiş tarihinde Black-76 $6.48, APO $6.04 verir. APO yine de biraz değerlidir, çünkü vadesi 0.58 yıl, aylık opsiyonun 0.50 yıldır. Asıl fark, teslim ayı volatilitesinin daha yüksek varsayılmasından gelir. Moment matching sonucu Monte Carlo'nun örnekleme hatası içinde kalır."
---

ABD'de vadeli elektrik ürünü, bir hub'daki yayımlanmış saatlik LMP'lerin belirli bir saat bloğu üzerindeki ortalamasına yazılmış, nakit uzlaşmalı bir sözleşmedir. Kimse elektrik teslim etmez. "1 MW" denen kontrat, 1 MW çarpı o ayın block saatidir, yani her ay başka bir MWh eder. Hub, gün öncesi veya gerçek zaman, block ve vade bir kontratı tanımlar. Perakendeci, üretici ve trader fiyat riskini bu kontratlarla kapatır, forward eğrisi de bu işlemlerden çıkar. Likiditenin ölçeği için bir sayı: CFTC verisinde PJM Western Hub RT Peak Mini, 2026-10-27'de 402,808 kontrat açık pozisyonla en büyük elektrik piyasası görünüyor. Bu yüzden önce saat sayısını doğru saymak gerekir: fiyatı dolara çeviren tek şey odur.

## Nasıl çalışır

Bir kontrat dört seçimle tanımlanır.

| Seçim | Örnek | Neyi belirler |
|---|---|---|
| Hub | PJM Western Hub, ERCOT North 345kV | Hangi yayımlanmış fiyatın ortalaması alınır |
| Endeks | RT (real-time) veya DA (day-ahead) LMP | Hangi uzlaşma fiyatına bağlanır |
| Block | 5x16, 2x16, 7x8, 7x24 | Hangi saatler sayılır |
| Vade | Ay, gün, yıl | Hangi tarihler sayılır |

**Hub**, sabit faktörlerle ağırlıklanmış bir bara sepetidir. PJM Western Hub 89 baradan oluşur. Hesabı [hub dersinde](#ders-hub-bolge-fiyati).

**Block** adları gün ve saat sayısıdır. HE (hour ending), saatin bittiği andır: HE08, 07:00-08:00 saatidir.

| Block | Saatler (PJM) | Diğer adı |
|---|---|---|
| 5x16 | Pazartesi-Cuma HE08-HE23, NERC tatilleri hariç | On-peak, peak |
| 2x16 | Hafta sonu ve NERC tatilleri HE08-HE23 | Weekend on-peak |
| 7x8 | Her gün HE01-HE07 ve HE24 | Daily off-peak |
| Off-peak | 2x16 artı 7x8 | ICE OPJ bunu kullanır |
| 7x24 | Bütün saatler | ATC, around the clock |

**NERC tatilleri** altı gündür: New Year's, Memorial Day, Fourth of July, Labor Day, Thanksgiving, Christmas. Pazar'a denk gelen tatil Pazartesi'ye taşınır. Saat değişimi her zaman Pazar gününe denk gelir, yani hiçbir zaman peak saatini değiştirmez. Değişen saat off-peak bloğuna gider.

Block, hub'ın saatine göre kayar. Aynı "peak" kelimesi farklı saatler demektir.

| Hub veya ürün | Peak penceresi | Kaynak |
|---|---|---|
| PJM Western Hub, ICE | HE08-HE23 EPT | ICE PMI |
| PJM FTR on-peak | Aynı pencere | PJM M06 §6.1 |
| ERCOT North 345kV, ICE | HE07-HE22 CPT, SPP (settlement point price) üzerinden | ICE ERN |
| MISO FTR peak | HE07-HE22 EST, yaz saati yok | MISO BPM-004 |
| ISO-NE FTR on-peak | HE08-HE23 | MR1 III.7.3.4 |

Uzlaşma üç adımda ilerler.

1. **İşlem.** Bir fiyatta, örneğin $66.25'te, long veya short açarsın. Para el değiştirmez.
2. **Günlük teminat.** Clearing house, future'ı her gün yeni fiyata göre günceller. Fiyat yükselirse long kazanır, short öder. Buna variation margin denir.
3. **Final settlement.** ICE PMI'ın son işlem günü teslim ayının son iş günüdür, çünkü endeks ay boyunca oluşur. Final fiyat ayın saatlik RT peak LMP'lerinin ortalamasıdır. Ödeme son işlem gününden iki clearing iş günü sonradır. Bu tarihler ICE'ın 2026-11-01'de okunan sayfasındandır.

Ürün ailesi geniştir. Ana farklar endeks ve lot büyüklüğüdür.

| Kontrat | Endeks | Büyüklük | Not |
|---|---|---|---|
| ICE PMI, PJM WH RT Peak | RT LMP | 1 MW × peak saat | 110 aya kadar listeli |
| ICE PJC, PJM WH DA Peak | DA LMP | 1 MW × peak saat | 50 aya kadar listeli |
| ICE OPJ, PJM WH RT Off-Peak | RT LMP, önce gün ortalaması | 1 MW × off-peak saat | 86 aya kadar listeli |
| ICE PMJ | RT LMP | 50 MW | Büyük lot |
| ICE PDQ, Daily Look Back | Bir günün peak saatleri | 800 MWh | 50 MW × 16 saat |
| ICE ERN, ERCOT North RT Peak | SPP | 1 MW × peak saat | Ödeme altıncı clearing iş günü |
| ICE ADR, AEP Dayton Energy + Congestion | Western Hub DA enerji + AEP Dayton DA kongesyon | 1 MW | Son işlem dönem başlamadan önce. 12 benzer kontrat listeli |
| CME L1, PJM WH Peak Calendar-Month | RT LMP | 5 MW = peak gün başına 80 MWh | Peak gün katlarıyla clear olur. Kaynak yalnızca arama özeti |
| Nodal Exchange | Hub, zone, node | Spesifikasyon okunmadı | Aylık, günlük, saatlik. PJM ve ERCOT hub'larında 7 lokasyonda saatlik kontrat |

ICE daha ince şekiller de listeler: Western Hub'da 2x16 (PW2), 7x8 (PW8), 7x HE1000-1700 (PJJ), 7x HE1800-2200 (PJW), ERCOT Houston'da TB4 ve saat penceresi ürünleri. HE1000-1700 solar saatlerine, HE1800-2200 akşam yükselişine denk gelir. ICE listesinde ERCOT ancillary futures da var, örneğin `ERCOT Contingency Reserve Service Future`. Liste tarih taşımaz, bu yüzden bu ürünlerin ne zaman eklendiğini bilemiyoruz. 2026-11-01 itibarıyla listelidirler.

ADR gibi Energy + Congestion kontratları FTR'nin listeli akrabasıdır. Long ADR ve short Western Hub DA future, müzayede ve fonlama riski olmadan kongesyon farkını izole eder. Yanında Western Hub'ın kayıp bileşeni ve varsa enerji farkı kalır. Bu eşleştirme bir yorumdur ve fiyatlanmadı. FTR tarafı için [FTR temelleri dersine](#ders-ftr-temelleri) bak.

Opsiyonlar üç ayrı riske yazılır. Adları benzer, ödemeleri farklıdır.

| Tür | Dayanak | Stil ve bitiş | Neyi görür |
|---|---|---|---|
| Aylık opsiyon (ICE, PMI üzerine) | Aynı ayın future'ı | American. Teslim ayının ilk gününden iki iş günü önce, 14:30 EPT | Yalnızca teslimden önceki forward fiyatı |
| Average price option, APO (ICE PJG) | Ayın RT peak LMP ortalaması | European, otomatik | Teslim ayındaki gerçekleşmiş fiyat |
| Daily, daily look-back, haftalık | Gün veya hafta | ICE listesinde var | Sözleşme metinleri okunmadı |

Aylık opsiyon exercise edilince nakit gelmez. Eline strike'tan bir future geçer. O future'ın fiyat riski ay sonuna kadar sende kalır. ICE strike'ları en az on adet ve 1 dolar aralıklıdır, kullanıcı tanımlı strike'lar 0.05 dolar aralıklıdır. CME tarafında L1 opsiyonu (Chapter 1177) peak gün başına bir future'a dönüşür ve APO'lar Chapter 1392'dedir. Bu iki bilgi arama özetindendir, CME sayfaları açılmadı. Nodal Exchange sekiz lokasyonda aylık, PJM Western Hub, AEP-Dayton ve NYISO West'te takvim yılı opsiyonu listeler.

## Hesap

### Saat sayısı ve block fiyatı

Hiçbir tarife bu saati "ödeme" olarak tanımlamaz. Saat sayısı, fiyatı dolara çeviren çarpandır.

::: formul
$$H^{on}_m=16\times N^{wd}_m,\qquad H^{tot}_m=24\times D_m+\Delta^{DST}_m,\qquad H^{off}_m=H^{tot}_m-H^{on}_m$$

$$F^{ATC}_m=\frac{F^{on}_m\,H^{on}_m+F^{off}_m\,H^{off}_m}{H^{tot}_m}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $H^{on}_m$ | $m$ ayının peak saati | saat | ICE PMI, MISO BPM-004 §4.10.8.1(c) |
| $H^{off}_m$ | Off-peak saati | saat | ICE OPJ |
| $H^{tot}_m$ | Ayın toplam saati | saat | Takvim |
| $N^{wd}_m$ | NERC tatili olmayan hafta içi gün | gün | ICE PMI |
| $D_m$ | Takvim günü | gün | Takvim |
| $\Delta^{DST}_m$ | Geri alınan ayda +1, ileri alınan ayda −1, diğerlerinde 0 | saat | Takvim |
| $F^{on}_m$, $F^{off}_m$ | Block forward fiyatı | $/MWh | Piyasa |
| $F^{ATC}_m$ | Around-the-clock fiyat | $/MWh | Türetilmiş |

ATC bir ortalamadır, ama saat ağırlıklıdır. Basit ortalama değildir.

### Final settlement ve kâr

::: formul
$$FSP^{on}_m=\frac{1}{N^{wd}_m}\sum_{d}\frac{1}{16}\sum_{h=8}^{23}LMP_{d,h}$$

$$FSP^{off}_m=\frac{1}{D_m}\sum_{d}\frac{1}{n_d}\sum_{h\in\text{off}(d)}LMP_{d,h}$$

$$\Pi=L\times c\times H^{b}_m\times\left(FSP_m-F_0\right)$$

$$VM_t=L\times c\times H^{b}_m\times\left(F_t-F_{t-1}\right),\qquad \sum_{t}VM_t=\Pi$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $FSP_m$ | Final settlement price | $/MWh | ICE PMI, "Average of Reference Price A Prices" |
| $LMP_{d,h}$ | $d$ gününün $h$ saatinde hub LMP'si | $/MWh | PJM, ICE Reference Price |
| $n_d$ | Günün off-peak saati: hafta içi 8, hafta sonu veya tatil 24 | saat | ICE OPJ, okuma |
| $\Pi$ | Toplam kâr veya zarar. Long için bu işaretle, short için ters | $ | Türetilmiş |
| $L$ | Lot sayısı | lot | İşlem |
| $c$ | Kontrat büyüklüğü, ICE PMI'da 1, PMJ'de 50 | MW | ICE PMI, ürün listesi |
| $H^{b}_m$ | Block saati | saat | Yukarıdaki formül |
| $F_0$ | İşlem fiyatı | $/MWh | İşlem |
| $F_t$ | $t$ gününün settlement fiyatı. Son gün $FSP$'dir | $/MWh | ICE |
| $VM_t$ | Günlük variation margin | $ | Clearing |

Peak için iki katlı ortalama tek bir saatlik ortalamaya eşittir, çünkü her gün 16 saattir. Off-peak için eşit değildir, çünkü gün 8 veya 24 saattir. $VM$ toplamı $\Pi$'ye eşittir, çünkü aradaki günlük fiyatlar birbirini götürür.

CME'nin tarifi farklıdır. L1'de lot 5 MW, yani peak gün başına 80 MWh'tir. Ay için lot sayısı peak gün katıdır ve teslimden önce pozisyon günlük future'lara dönüşür. ERCOT ERN'de saat penceresi HE07-HE22'dir, formülün toplamı $h=7$'den 22'ye gider ve fiyat SPP'dir.

Energy + Congestion kontratının endeksi bir hub LMP'si değildir:

::: formul
$$Index^{ADR}_{h}=E^{DA}_{\text{Western Hub},h}+C^{DA}_{\text{AEP Dayton},h}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $E^{DA}$ | DA LMP'nin enerji bileşeni | $/MWh | ICE ADR |
| $C^{DA}$ | DA LMP'nin kongesyon bileşeni | $/MWh | ICE ADR |

Kayıp bileşeni bu endekste yoktur.

### Aylık opsiyon: Black-76

::: formul
$$c=e^{-rT}\left[F\,N(d_1)-K\,N(d_2)\right],\qquad p=c-e^{-rT}(F-K)$$

$$d_1=\frac{\ln(F/K)+\tfrac12\sigma^2T}{\sigma\sqrt T},\qquad d_2=d_1-\sigma\sqrt T$$

$$\text{Prim}=L\times \text{MW}_{\text{kontrat}}\times H^{b}_m\times c\quad(\$)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $c$, $p$ | Call ve put değeri | $/MWh | Black-76 |
| $F$ | Dayanak future fiyatı | $/MWh | Piyasa |
| $K$ | Strike | $/MWh | ICE option PMI |
| $T$ | Opsiyon bitişine kalan süre | yıl | ICE option PMI, Last Trading Day |
| $\sigma$ | Opsiyonun implied volatility'si | yıllık, oran | Piyasa |
| $r$ | İskonto oranı | yıllık, oran | Piyasa |
| $N(\cdot)$ | Standart normal birikimli dağılım | sayı | Matematik |

Black-76 bir tarife kuralı değil, fiyatlama modelidir. ICE'ın opsiyonu American'dır, formül European'dır. Fark Örnek bölümünde ölçülür. Formülü kaynaktan açıp okumadık. Sonuçlar bağımsız kodla ve binom ağacıyla sınandı.

### Ortalama fiyat opsiyonu: moment matching

Ödeme ortalamaya bağlıdır ve lognormal değişkenlerin ortalaması lognormal değildir. Bu yüzden kapalı formül yoktur. Pratik yol, ortalamanın ilk iki momentini eşleyip Black-76'ya tek bir volatilite vermektir. Bu yaklaşım Turnbull-Wakeman tarzıdır. Burada $F$ ay boyunca sabit alınır.

::: formul
$$\text{Payoff}=\max\left(\frac1n\sum_{i=1}^{n}S_{t_i}-K,\ 0\right)$$

$$E[A^2]=\frac{F^2}{n^2}\sum_{i=1}^{n}\sum_{j=1}^{n}e^{\sigma_d^2\min(t_i,t_j)},\qquad \sigma_A^2=\frac{1}{t_n}\ln\frac{E[A^2]}{F^2}$$

$$APO=e^{-rt_n}\left[F\,N(d_1)-K\,N(d_2)\right],\quad d_1=\frac{\ln(F/K)+\tfrac12\sigma_A^2t_n}{\sigma_A\sqrt{t_n}},\quad d_2=d_1-\sigma_A\sqrt{t_n}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $n$ | Ayın fiyatlama günü | gün | ICE PJG |
| $t_i$ | $i$. günlük fiyata kalan süre, $t_n$ sonuncusu | yıl | ICE PJG |
| $S_{t_i}$ | $i$. günün block fiyatı | $/MWh | ICE PJG |
| $A$ | Bu fiyatların ortalaması | $/MWh | ICE PJG |
| $\sigma_d$ | Günlük fiyatın yıllık volatilitesi | oran | Girdi |
| $\sigma_A$ | Eşlenen ortalama volatilitesi | oran | Hesap |

::: dikkat
Bir lot aynı büyüklükte değildir. 2027'de PMI lotu 320 MWh ile 368 MWh arasında gezer, yani yüzde 15 oynar. Lot değil MWh ile hedge et. Lot sayısını ay ay yeniden hesapla.

Hedge'in endeksi fiziksel pozisyonunla aynı olmalıdır. RT'de ödeyen bir yükü DA kontratıyla korursan DA-RT farkı açık kalır. [Sanal teklifler](#ders-sanal-islemler) bu farkı işler. Hub kontratı düğümdeki yükü de tam kapatmaz, bkz. [baz riski dersi](#ders-baz-riski).

Off-peak ortalaması saat ağırlıklı olmayabilir. OPJ metninin okunuşu eşit gün ağırlığıdır. Fiziksel off-peak pozisyon ise saat ağırlıklıdır. ICE'ın çözülmüş bir örneğini görmedik, bu yüzden bu okuma çıkarımdır. Kullanmadan önce gerçek ICE settlement'larıyla sına.
:::

## Örnek

::: ornek
Bütün fiyatlar temsilîdir. Saat sayıları takvimden hesaplandı. Sayılar Python ile üretildi.

**A. Saatler.** Aralık 2026'da 23 hafta içi gün var. Christmas cuma günüdür, bu yüzden $N^{wd}=22$ olur. $H^{on}=22\times16=352$, $H^{tot}=31\times24=744$, $H^{off}=744-352=392$.

| Ay | Peak gün | Diğer gün | Peak saat | Off-peak saat | Toplam |
|---|---:|---:|---:|---:|---:|
| Kasım 2026 | 20 | 10 | 320 | 401 | 721 |
| Aralık 2026 | 22 | 9 | 352 | 392 | 744 |
| Ocak 2027 | 20 | 11 | 320 | 424 | 744 |
| Mart 2027 | 23 | 8 | 368 | 375 | 743 |
| Temmuz 2027 | 21 | 10 | 336 | 408 | 744 |

Kasım'da Thanksgiving bir gün götürür ve 1 Kasım Pazar'daki geri alma off-peak'e bir saat ekler. Mart 2027'de ileri alma 14 Mart Pazar'dadır ve off-peak'ten bir saat götürür. Temmuz 2027'de 4 Temmuz Pazar'dır, tatil 5 Temmuz Pazartesi'ye taşınır.

2026/27 planlama yılı: 256 gün × 16 = 4,096 saat 5x16, 109 gün × 16 = 1,744 saat 2x16, 365 × 8 = 2,920 saat 7x8. Toplam 8,760.

**B. ATC.** Peak \$68, off-peak \$42.

$$F^{ATC}=\frac{68\times352+42\times392}{744}=\frac{23{,}936+16{,}464}{744}=\frac{40{,}400}{744}=54.30$$

Sonuç **\$54.30/MWh**. Basit ortalama \$55.00 olurdu, yani \$0.70 yüksek. Off-peak'te daha çok saat var.

**C. Lot.** Aralık PMI'ın bir lotu $1\times352=352$ MWh'tir. \$68'de değeri \$23,936 olur. Aynı fiyatta Kasım 2026 lotu \$21,760, Mart 2027 lotu \$25,024 eder.

Aralık peak'te 50 MW için 17,600 MWh gerekir. Bu 50 PMI lotu, 1 PMJ lotu veya CME tarzı $17{,}600/80=220$ peak gün lotudur.

**D. Kâr ve günlük teminat.** 10 lot Aralık PMI, \$66.25'ten long. Hacim $10\times1\times352=3{,}520$ MWh. Final settlement \$71.40.

$$\Pi=3{,}520\times(71.40-66.25)=18{,}128$$

Kâr **\$18,128**. Para tek seferde gelmez. Dört günlük kısaltılmış temsilî bir yol:

| Gün sonu | $F_t$ | $F_t-F_{t-1}$ | $VM_t$ |
|---|---:|---:|---:|
| 1 | 67.10 | +0.85 | +$2,992 |
| 2 | 65.80 | −1.30 | −$4,576 |
| 3 | 69.00 | +3.20 | +$11,264 |
| 4, final | 71.40 | +2.40 | +$8,448 |
| Toplam | | +5.15 | +$18,128 |

İkinci gün \$4,576 ödersin. Hedge kârlı bitse bile nakit gerekir.

**E. Fiyatı kilitlemek.** Aynı 10 lot, 3,520 MWh yükü korusun. Yük düz, baz sıfır varsayımıdır.

| Final settlement | Spot maliyet | Hedge sonucu | Net maliyet | $/MWh |
|---|---:|---:|---:|---:|
| $71.40 | $251,328 | +$18,128 | $233,200 | 66.25 |
| $58.00 | $204,160 | −$29,040 | $233,200 | 66.25 |

Fiyat ne olursa olsun maliyet \$66.25'te kalır.

**F. Off-peak ortalaması.** Hafta içi off-peak ortalaması \$30, 22 gün. Hafta sonu ve tatil ortalaması \$36, 9 gün.

- Eşit gün: $(22\times30+9\times36)/31=984/31=31.74$
- Saat ağırlıklı: $(176\times30+216\times36)/392=13{,}056/392=33.31$

Fark \$1.56/MWh. 392 MWh'lik bir lotta **\$613.16** eder. Okumamız doğruysa bu, OPJ hedge'inin kendi bazıdır.

**G. Energy + Congestion.** Bir saat için DA enerji bileşeni \$40.00, AEP Dayton kongesyonu \$3.20, kaybı −\$0.90. Enerji bileşeni iki noktada aynı alındı. AEP Dayton LMP'si \$42.30 olur, kontrat endeksi \$43.20 olur. \$0.90'lık fark hedge'in dışındadır.

**H. Black-76, aylık call.** $F=68$, $K=75$, $\sigma=0.45$, $T=0.5$, $r=0.04$.

1. $\ln(68/75)=-0.09798$
2. $\tfrac12\sigma^2T=0.050625$ ve $\sigma\sqrt T=0.31820$
3. $d_1=(-0.09798+0.050625)/0.31820=-0.1488$
4. $d_2=-0.1488-0.3182=-0.4670$
5. $N(d_1)=0.44085$, $N(d_2)=0.32024$
6. $68\times0.44085=29.978$, $75\times0.32024=24.018$, fark $5.959$
7. $e^{-rT}=0.98020$, yani $c=0.98020\times5.959=5.84$

Call **\$5.84/MWh**, bir Aralık lotunda **\$2,056.17**. Put, parity ile \$12.70/MWh çıkar. Doğrudan put formülü aynı sonucu verir.

Vadede başabaş future fiyatı $75+5.84=80.84$'tür. Future \$80 ise exercise $5\times352$ yani \$1,760 getirir, prim düşülünce −\$296.17 kalır. Exercise edip future'ı tutarsan zarar artık primle sınırlı değildir.

Erken exercise ne kadar değerli? 2,000 adımlı binom ağacı American call için \$5.859 verir, European değerden \$0.017 (yüzde 0.30) yüksek. Put için fark \$0.060'tır. Bu girdilerde Black-76 iyi bir ilk sayıdır.

**I. APO.** Aynı $F$ ve $K$, $n=22$, $\sigma_d=0.60$. Fiyatlama $t_1=0.5000$ yıldan $t_{22}=0.5822$ yıla kadar eşit aralıklı.

1. $E[A^2]=5{,}589.70$, yani $E[A^2]/F^2=1.20885$
2. $\sigma_A^2=\ln(1.20885)/0.5822=0.18967/0.5822$, yani $\sigma_A=0.5708$
3. $\sigma_A\sqrt{t_n}=0.4355$, $d_1=-0.0072$, $d_2=-0.4427$
4. $N(d_1)=0.49712$, $N(d_2)=0.32898$, $e^{-rt_n}=0.97698$
5. $APO=0.97698\times(68\times0.49712-75\times0.32898)=8.92$

Değer **\$8.92/MWh**, bir lotta \$3,139.95. Monte Carlo bunu doğrular: 200,000 yolla \$8.85, bağımsız bir çalışmada \$8.965 (standart hata \$0.046). İkisi de \$8.92'nin örnekleme hatası içindedir.

**J. Fark nereden geliyor?** APO \$8.92, aylık opsiyon \$5.84, fark \$3.08. Ama iki sayının volatilitesi farklıdır.

| Değer | $/MWh |
|---|---:|
| Aylık opsiyon, yüzde 45, $T=0.5$ | 5.84 |
| Aynı volatilite, $T=0.5822$, ortalama yok | 6.48 |
| APO, $\sigma_d$ yüzde 45 | 6.04 |
| APO, $\sigma_d$ yüzde 60 | 8.92 |

Yapıdan gelen fark yalnızca \$0.20'dir: daha uzun vade \$0.64 ekler, ortalama almak \$0.44 götürür. Kalan \$2.88 yüzde 60 varsayımından gelir. APO'nun pahalı olma nedeni, teslim ayının fiyat oynaklığını taşımasıdır. Aylık opsiyon teslimden önce biter ve bunu hiç görmez. Yüzde 60 burada bir varsayımdır, ölçülmüş bir sayı değildir.
:::

Gerçek bir ölçek için EIA'nın ICE dosyasına bak. PJM WH Real Time Peak, teslimat 2026-10-28: yüksek $65.00, düşük $63.00, ağırlıklı ortalama $63.91, 37,600 MWh, 46 işlem, 21 karşı taraf. 37,600 MWh, 800 MWh'lik 47 block'a eşittir.

## Veride nerede görürsün

::: veri
| Ne | Sistem | Rapor veya feed | Alan |
|---|---|---|---|
| Kontrat koşulları | ICE | Ürün sayfası, örneğin PMI 6590369 | Contract Size, Last Trading Day, Final Settlement, Reference Price |
| Ekran adı | ICE | `Peak Futures (1 MW)` | `PJM WH RT` |
| FSP girdisi, saatlik | PJM Data Miner 2 | `rt_hrl_lmps`, `da_hrl_lmps`, Western Hub pnode | `total_lmp_da` ve RT karşılığı; `system_energy_price_da`, `congestion_price_da`, `marginal_loss_price_da` |
| Hub tanımı | PJM | Hub Definitions, `agg_definitions` | `bus_pnode_factor` |
| Günlük bilateral işlemler | EIA | `ice_electric-2026.xlsx`, iki haftada bir | `Price hub`, `Wtd avg price $/MWh`, `Daily volume MWh`, `Number of trades`, `Number of counterparties` |
| Açık pozisyon | CFTC | `72hh-3qpy`, Salı verisi, Cuma yayını | `market_and_exchange_names`, `open_interest_all`, `contract_units` |
| Settlement eğrisi, implied volatility | ICE, Nodal Exchange | Ticari veri | Ücretsiz yol bulunmadı |

EIA dosyasında bir satır her zaman tek teslim günü değildir ve ERCOT North'un satırı yoktur, sayfa listelese de. CME sayfaları notların yazıldığı sırada 403 döndü.

CFTC satırlarında birime bak. 2026-10-27 raporunda ICE'ın PJM Western Hub DA Peak ve RT Off satırları `contract_units` alanında "Contracts of about 352 MWh" yazar, Nodal'ın PJM satırları "Megawatt Hours" yazar. Bu yüzden 402,808 (ICE RT Peak Mini) ile 260,099'u (Nodal DAP) doğrudan toplama veya karşılaştırma.
:::
