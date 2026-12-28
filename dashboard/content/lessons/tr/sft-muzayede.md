---
id: sft-muzayede
track: ftr
title: "Fizibilite testi, FTR müzayedesi, gelir yeterliliği"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "PJM Manual 6: Financial Transmission Rights, Rev. 35, yürürlük 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§6, §6.1, §6.2, §8.3, §8.4, §8.5, §9.1, §10.1"
  - title: "Hogan, Financial Transmission Right Formulations, 2002-03-31"
    url: "https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf"
    section: "Basılı s. 28-30, denklem (13) ve (14)"
  - title: "MISO BPM-004 FTR and ARR, r29, yürürlük 2026-07-31"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§4.3, §4.10.7, §4.10.8, §4.10.8.1, §4.10.8.2, Exhibit 4-3, §10.1.3"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§8.4.2, §8.4.3, §8.4.4"
  - title: "MISO BPM-005 Market Settlements, MS-OP-029 r61, yürürlük 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "C.1, C.7, C.8"
  - title: "SPP MMU, 2025 Annual State of the Market Report"
    url: "https://www.spp.org/Documents/76798/2025_Annual_State_of_the_Market_Report.pdf"
    section: "s. 153, 181-183: TCR fonlaması"
  - title: "SPP Integrated Marketplace Protocols, Rev. 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§3 s. 48, §5.4, §5.7, Exhibit 5-2, s. 259, 275-281: TCR müzayedesi"
  - title: "SPP Settlements Calculation Guide 3.1"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.14-18: TCR uplift"
  - title: "NYISO OATT, Att. M ve Att. N"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "§19.8.4, §19.8.5 (sayfa tarihi 2026-03-16), §20.2.1, §20.2.3, §20.2.4.1, §20.2.5 (sayfa tarihi 2018-09-19)"
  - title: "ISO-NE Market Rule 1"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.5.2.5, III.5.2.6, III.7.1.1, III.7.3, III.7.3.4, III.7.3.12"
  - title: "Potomac Economics, 2025 State of the Market Report for MISO"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/07/2025-State-of-the-Market-Report.pdf"
    section: "s. 53, Şekil 28, kapasite payı önerisi"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 60, 65, 67-69, Şekil 43"
  - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "s. 960, 961, 1015, Tablo 13-47, Tablo 13-48"
  - title: "PJM 2026/27 Annual FTR Auction, Round 1-4 sonuç dosyaları; bağlantı Round 4, 2026-12-28'de okundu"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-4-results.xlsx"
    section: "Annual 2026-27 Results RD 4, Obligation Nodal Prices RD 4, Option Path Prices RD 4, Binding Constraints RD 4"
  - title: "PJM FTR sayfası"
    url: "https://www.pjm.com/markets-and-operations/ftr"
    section: "Müzayede başına model girdi dosyaları"
  - title: "Lesieutre ve Hiskens, Convexity of the Set of Feasible Injections and Revenue Adequacy in FTR Markets, IEEE Transactions on Power Systems 20(4), Kasım 2005"
    url: "https://web.eecs.umich.edu/~hiskens/publications/ps_nov05_1.pdf"
    section: "Özet, §V, §VI: AC modelde gelir yeterliliği"
  - title: "Joskow ve Tirole, Merchant Transmission Investment, NBER Working Paper 9534, Şubat 2003"
    url: "https://www.nber.org/papers/w9534"
    section: "Çıkarılmış PDF s. 16–17 (koşullu marjinal yatırım modeli), s. 23 (bölünemeyen genişleme); okunan sürüm 2003 çalışma makalesi, son 2005 dergi makalesi değil"
quiz:
  - q: "Üçgen ağda A→C hattı tam 500 MW yüklü, limit 500. D değerleri A→C hattı üzerinde: A→B yolu 1/3, C→A yolu −2/3. 300 MW A→B obligation eklemek istiyorsun. SFT'den geçmek için C→A yönünde en az kaç MW obligation gerekir?"
    choices:
      - "100 MW"
      - "150 MW"
      - "225 MW"
      - "300 MW"
    answer: 1
    why: "300 × 1/3 = 100 MW yük eklenir. C→A yolunun her MW'ı 2/3 MW siler. 100 / (2/3) = 150 MW. 100 MW şıkkı silinecek yükü MW hak sanır. Hakların MW'ı değil, D ile çarpılmış akışları toplanır."
  - q: "Aynı durumda A→C hattı 550 MW yüklü, limit 500. C→A yönünde 75 MW ekliyorsun ama obligation değil option olarak. SFT sonucu ne olur?"
    choices:
      - "Geçer, çünkü 75 × 2/3 = 50 MW ters akış yükü 500'e indirir"
      - "Geçer, çünkü option fiziksel akış yaratmaz"
      - "Kalır, çünkü option'ın ters akışı sayılmaz ve yük 550 kalır"
      - "Kalır, çünkü option iki kat yük yazar ve yük 600 olur"
    answer: 2
    why: "SFT option için yalnız pozitif yükü, [D]+ değerini sayar. C→A yolunda A→C hattı üzerinde D = −2/3, yani katkı sıfırdır. Sahibi fiyat tersse option'ı kullanmaz, bu yüzden ters akışa güvenilemez. PJM: Counterflow created by an FTR option is ignored."
  - q: "Müzayedede yalnız A→C hattı bağlıyor, μ = 45 $/MW. C→B yolunun bu hattaki D değeri −1/3. C→B obligation için −10 $/MW teklif verdin. Sonuç nedir?"
    choices:
      - "Temizlenmez, çünkü negatif teklif kabul edilmez"
      - "Temizlenir, ISO sana MW başına $10 öder"
      - "Temizlenir, ISO sana MW başına $15 öder"
      - "Temizlenir, sen ISO'ya MW başına $15 ödersin"
    answer: 2
    why: "Fiyat 45 × (−1/3) = −15. Teklifin −10, yani MW başına en az 10 almaya razısın. Fiyat bundan iyi olduğu için temizlenir. Takas tek fiyatlıdır, kendi teklifini değil yolun fiyatını alırsın. Ters akış kapasite yaratır, ISO bunun parasını öder."
  - q: "Haklar müzayedede 500 MW limitle satıldı ve hat üzerinde 500 MW akış yazıyor. Day-ahead günü aynı hatta limit 350 MW, μ = 80 $/MWh. Hedef ödemeler toplamı $40,000 ise açık ve ödeme oranı nedir?"
    choices:
      - "Açık yok, haklar SFT'den geçti"
      - "Açık $12,000, ödeme oranı %70"
      - "Açık $12,000, ödeme oranı %30"
      - "Açık $28,000, ödeme oranı %30"
    answer: 1
    why: "Tıkanıklık geliri 80 × 350 = $28,000. Açık 80 × (500 − 350) = $12,000. Oran 28,000 / 40,000 = %70. SFT müzayede şebekesinde geçti, day-ahead şebekesinde değil. Eşitsizlik yalnız aynı şebekede geçerlidir."
  - q: "İki kısıt bağlıyor: A→B ileri yönde μ = 30, A→C ileri yönde μ = 60. B→C yolunun D değerleri A→B hattında −1/3, A→C hattında +1/3. Bu yolda obligation ve option fiyatı kaçtır?"
    choices:
      - "Obligation 10, option 10"
      - "Obligation 30, option 30"
      - "Obligation 10, option 20"
      - "Obligation −10, option 0"
    answer: 2
    why: "Obligation iki terimi de toplar: 30 × (−1/3) + 60 × (1/3) = 10. Option negatif terimi atar: 60 × (1/3) = 20. Option fiyatı nodal fiyat farkından okunamaz ve obligation fiyatından düşük olamaz."
---

FTR (Financial Transmission Right), iki nokta arasındaki day-ahead tıkanıklık fiyatı farkını ödeyen finansal haktır. Hakkı ISO satar, ama kaç MW satacağını kimse elle seçmez. Bunu simultaneous feasibility test (SFT) belirler: satılan hakların hepsi aynı anda fiziksel akış olsaydı şebeke bunu taşır mıydı? Haklar müzayedede satılır. Müzayede bir doğrusal programdır, fiyatlar şebeke kısıtlarının gölge fiyatından (shadow price) çıkar. Revenue adequacy (gelir yeterliliği) zincirin sonucudur: haklar day-ahead şebekesinde de fizibilse, day-ahead tıkanıklık geliri hakların ödemesini karşılar. Şebeke değişirse karşılamayabilir. PJM'in 2026/27 yıllık FTR müzayedesi \$3,755.8 milyon net gelir üretti. Bir FTR fiyatını ya da eksik fonlama haberini okumak bu üç hesabı gerektirir.

## Nasıl çalışır

Zincir beş adımdır. Hepsi aynı şebeke modeline dayanır.

1. **ISO bir model kurar.** Model DC power flow kullanır, yani kayıpsız ve doğrusal akış hesabı yapar. Her FTR, kaynakta (source) enjeksiyon ve hedefte (sink) çekiş sayılır. PJM modele yıllık müzayedede "expected to last for 2 months or more" kesintileri, aylık müzayedede "five days or more" kesintileri koyar. FTR'lerin kapsamadığı akış için "estimates of uncompensated power flow circulation" düşer.
2. **SFT arzı sınırlar.** Tüm hakların akışı toplanır. Toplam, hiçbir hattı normal limitin üstüne çıkarmamalı. Tek eleman kaybında (contingency) da emergency limitin üstüne çıkarmamalı. PJM'in manualine göre SFT "provides revenue adequacy": şebekenin normal koşullarda tüm FTR ve ARR'leri taşıyabildiğini sınar.
3. **Müzayede arzı fiyatlar.** Katılımcılar yol (path) başına MW ve fiyat verir. Elindeki hakkı satmak isteyen offer verir. Optimizer teklif değerini en büyük yapar, SFT kısıt olarak durur. Önceki turların hakları sabit akış sayılır. Takas tek fiyatlıdır: aynı yoldaki her kazanan aynı fiyatı öder. Fiyat negatif olabilir. O zaman ISO hakkı alana öder, çünkü ters akış (counterflow) kapasite yaratır. PJM'de net gelir Auction Revenue Right (ARR) sahiplerine gider.
4. **Day-ahead piyasası parayı üretir.** Yük pahalı barada öder, üretici ucuz barada alır. Aradaki fark congestion revenue (tıkanıklık geliri) olarak ISO'da kalır. Her hak target allocation (hedef ödeme) kazanır: MW çarpı sink ile source arasındaki tıkanıklık fiyatı farkı.
5. **Gelir yeterliliği ikisini karşılaştırır.** Hedef ödemelerin toplamı tıkanıklık gelirini aşarsa hak sahipleri tam alamaz. Oran payout ratio (ödeme oranı) olarak yayımlanır. Açığı kimin taşıdığı piyasaya göre değişir. Ayrıntı ARR ve eksik fonlama dersindedir.

Üç kavram her yerde geçer.

- **Obligation (yükümlülük)** iki yönde de ödeme doğurur. Fiyat farkı ters dönerse hak sahibi öder.
- **Option** yalnız pozitif farkı öder. Negatif günde sıfırdır.
- **Distribution factor** bir yoldaki 1 MW'ın bir hatta kaç MW akış yazdığıdır. Power Transfer Distribution Factor (PTDF) diye de geçer.

İki hak türü SFT'de farklı sayılır. Bu fark her şeyi belirler. Obligation sahibi kötü günde de öder, bu yüzden ters akışı gerçek kapasitedir. Option sahibi kötü günde çekilir, bu yüzden ters akışına güvenilemez. PJM bunu tek cümleyle söyler: "Counterflow created by an FTR option is ignored". Her kısıt "worst-case scenario combination of awarded FTR options and obligations" ile izlenir.

## Hesap

### Simultaneous feasibility test

::: formul
$$D_{l,k}=H_{l,r_k}-H_{l,d_k}$$

$$\sum_{k\in\text{Obl}}q_k\,s\,D_{l,k}+\sum_{k\in\text{Opt}}q_k\,[s\,D_{l,k}]^{+}\le F_l-U_l\qquad\forall\,l,\ s=\pm1$$

$$\sum_{k\in\text{Obl}}q_k\,s\,D^{(c)}_{l,k}+\sum_{k\in\text{Opt}}q_k\,[s\,D^{(c)}_{l,k}]^{+}\le F^{E}_l-U_l\qquad\forall\,l,c,\ s=\pm1$$

$$D^{(c)}_{l,k}=D_{l,k}+\Lambda_{l,c}\,D_{c,k},\qquad\Lambda_{l,c}=\frac{D_{l,c}}{1-D_{c,c}},\qquad[z]^{+}=\max(z,0)$$
:::

İlk eşitsizlik normal şebekeyi, ikincisi kayıp sonrası şebekeyi sınar. $s$ hattın iki yönünü sırayla dener. Option terimindeki $[\cdot]^{+}$ ters akışı siler.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $k$ | Hak. Her hakkın kaynağı $r_k$, hedefi $d_k$ | | M06 §9.1 |
| $q_k$ | Hakkın büyüklüğü | MW | M06 §9.1 |
| $H_{l,n}$ | PTDF: $n$'ye enjekte edilip referans baradan çekilen 1 MW'ın $l$ hattına yazdığı akış | MW/MW | DC model, M06 §9.1 |
| $D_{l,k}$ | Hakkın her MW'ı için $l$ hattına düşen akış (yolun PTDF'i) | MW/MW | BPM-004 §4.10.7 |
| $F_l$ | Normal limit | MW | M06 §9.1 |
| $F^{E}_l$ | Emergency limit | MW | M06 §9.1 |
| $U_l$ | Varsayılan uncompensated parallel flow | MW | M06 §9.1 |
| $c$ | Tek eleman kaybı | | M06 §9.1 |
| $\Lambda_{l,c}$ | Line outage distribution factor (LODF): $c$ düşünce akışının ne kadarı $l$'ye biner | oran | Standart DC cebri |
| $D_{l,c}$, $D_{c,c}$ | Kayıp elemanın iki ucu arasındaki transferin $l$ ve $c$ üzerindeki faktörü | MW/MW | Standart DC cebri |

PJM kuralı Manual 6'da sözle verir, cebirle vermez. Fizibilite tanımı Hogan'ın (13) denklemidir. LODF satırı standart DC formudur, bir tarife metni değildir. Onu, hattı örnek şebekeden çıkarıp akışları yeniden çözerek sınadık.

### Müzayede

::: formul
$$\max_{x}\ \sum_{b}p_b\,x_b-\sum_{o}p_o\,x_o\quad\text{s.t. SFT},\quad0\le x_b\le Q_b,\quad0\le x_o\le Q_o$$

$$P_k^{\text{Obl}}=\sum_l\left(\mu^{+}_l-\mu^{-}_l\right)D_{l,k},\qquad P_k^{\text{Opt}}=\sum_l\left(\mu^{+}_l[D_{l,k}]^{+}+\mu^{-}_l[-D_{l,k}]^{+}\right)$$

$$p_k>P_k\Rightarrow x_k=Q_k,\qquad p_k<P_k\Rightarrow x_k=0,\qquad p_k=P_k\Rightarrow0\le x_k\le Q_k$$

$$R=\sum_kP_k\,x_k=\sum_l\left(\mu^{+}_l+\mu^{-}_l\right)\left(F_l-U_l\right)$$
:::

Son satır doğrusal programın dualitesidir: gelir, satılan kapasitenin dual değerine eşittir. Çünkü $\mu$ yalnız dolu hatlarda sıfırdan farklıdır. Sabit akışlar varsa $F_l-U_l$ yerine kalan kapasite yazılır. Kayıp kısıtları aynı toplamın ayrı satırlarıdır: fiyatta $D$ yerine $D^{(c)}$, gelirde $F_l$ yerine $F^{E}_l$ girer. Üçüncü satır kimin kazandığını söyler, ama eşitlikte kararı vermez.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $p_b$, $p_o$ | Alış teklifi ve satış teklifi fiyatı | \$/MW, dönem için | BPM-004 §10.1.3 |
| $x_b$, $x_o$ | Temizlenen MW | MW | BPM-004 §10.1.3 |
| $Q_b$, $Q_o$ | Teklif edilen MW | MW | BPM-004 §10.1.3 |
| $\mu^{+}_l$, $\mu^{-}_l$ | Hattın ileri ve geri limit duali | \$/MW, MW kapasite başına | BPM-004 §4.10.7 |
| $P_k$ | Yolun takas fiyatı | \$/MW, dönem için | BPM-004 §4.10.7, M06 §6.2 |
| $R$ | Müzayede geliri | \$ | Hogan 2002, s. 29-30 |

MISO'nun manuali aynı problemi yazar: amaç, bid değeri eksi offer maliyetidir. Obligation fiyatı, yolun distribution factor'ü çarpı kısıtın gölge fiyatının bütün kısıtlar üzerinden toplamıdır. Option fiyatı bu toplamın yalnız pozitif terimlerini alır. Kayıp sonrası faktöre outage transfer distribution factor (OTDF) denir.

PJM üç kural daha koyar. A'dan B'ye obligation fiyatı, B'den A'ya obligation fiyatının negatifidir. Option fiyatı "cannot be computed directly from the nodal prices" ve aynı yolun obligation fiyatından düşük olamaz. "\$0 bids will not be awarded on paths with a clearing price of \$0", 1 doların altında temizlenen option'lar da verilmez.

| Piyasa | Hakkın adı | Müzayede | Form | Kapasite payı |
|---|---|---|---|---|
| PJM | FTR | Uzun vadeli: 3 planlama yılı, 5 tur, yalnız obligation. Yıllık: 4 tur. Aylık: kalan kapasite için tek tur. Katılımcı başına dönem başına 20,000 quote | Obligation ve option. Option yalnız bir yol alt kümesinde | Uzun vadede tur başına %20, yıllıkta tur başına %25 |
| MISO | FTR | Yıllık: 3 tur, sekiz bağımsız müzayede (dört sezon, peak ve off-peak). Multi-Period Monthly Auction. Fiyat sınırı ±\$150,000/MW, 2023-04-06'dan beri | "Only obligation type FTRs are currently available" | Yıllık ARR tahsisi ve satış için %90 |
| SPP | TCR | Yıllık, mayısta: tek tur. Haziran-eylül ayları için birer, sonbahar, kış ve ilkbahar için birer müzayede, on-peak ve off-peak ayrı. Sonra aylık | Obligation. Option yalnız West DC tie'lardan geçen yolların DC kısmında | Yıllık: haziran için %100, temmuz-eylül için %90, sezonlar için %60. Aylık: %100 |
| ERCOT | CRR | Yılda iki uzun vadeli müzayede, 36 aya kadar, sonra aylık. NPRR 1288 (Kasım 2025) çok aylık blokları kaldırdı, teklifler tek aylık | Obligation ve option (piyasa izleyicisinden, Protocols §7 açılmadı) | "offering only 90% of forecasted transmission capability", sonraki müzayedelerde artan pay |
| NYISO | TCC | Her Capability Period öncesi merkezi TCC Auction. Vadeye göre sub-auction'lara ayrılır, her biri normalde en az dört tur. Her ay tek turlu reconfiguration auction. Önceden var olan TCC'ler sabit enjeksiyon ve çekiştir. Table 1 ETCNL/TCC'ler teklif eğrisiyle girer, azaltılabilir | Obligation | Her turun payını ISO belirler ve sub-auction'lardan önce duyurur |
| ISO-NE | FTR | Ayrı on-peak ve off-peak müzayede. Yıllık: takvim yılı için 2 tur. Aylık: yılın kalan her ayı için bir müzayede | Option yalnız "When the ISO has the necessary software and hardware" | Yıllık: 1. turda %25, 2. turda %50 eksi 1. turun sattığı. Bir ayın erken müzayedeleri: %50. Son müzayedesi: hâlâ fizibil olanın tamamı |

MISO'nun monitörü, yıllık müzayededeki payın "a smaller share of transmission capacity (e.g., one third)" olmasını öneriyor, çünkü o tarihte birçok kesinti bilinmiyor. Bu öneridir, kural değildir (2025 raporu). PJM Manual 6 eski off-peak ürün için "Existing off-peak FTRs will expire by June 2026" der. Yerine daily off-peak ve weekend on-peak gelir. MISO ve PJM'in ikisi de SFT'yi contingency'li DC model üzerinde çalıştırır. CAISO tabloda yok, çünkü tarife sitesi açılmadı.

### Gelir yeterliliği

::: formul
$$CR=-\pi^\top y^*=\mu^\top Hy^*=\mu^\top F$$

$$\sum_kTA_k=-\pi^\top y^f=\mu^\top Hy^f\le\mu^\top F=CR$$

$$\sum_kTA_k-CR=\sum_l\mu_l\left(Hy^f-F^{DA}\right)_l$$
:::

Üç adımlık kanıt şudur. $\pi=\lambda\mathbf 1-H^\top\mu$ olduğu için, net enjeksiyonların toplamı sıfırsa enerji terimi düşer. Geriye $\mu^\top H y$ kalır. Day-ahead çözümünde $\mu$ yalnız dolu hatlarda sıfırdan farklıdır, bu yüzden $\mu^\top Hy^*=\mu^\top F$. Haklar aynı şebekede fizibilse $Hy^f\le F$, ve $\mu\ge0$ olduğu için eşitsizlik gelir. Üçüncü satır, şebeke değiştiğinde açığın tam değeridir.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $CR$ | Day-ahead tıkanıklık geliri | \$ | Hogan 2002, s. 28 |
| $TA_k$ | Hakkın hedef ödemesi, $q_k(C_{d}-C_{r})$ | \$ | M06 §8.3 |
| $\pi$ | Kayıpsız DC modelde nodal fiyat vektörü | \$/MWh | Hogan 2002, s. 30 |
| $y^*$ | Day-ahead çözümünde net enjeksiyon, toplamı sıfır | MW | Hogan 2002, s. 28 |
| $y^f$ | Hakların ima ettiği enjeksiyon, $\sum_kq_k(e_{r_k}-e_{d_k})$ | MW | Hogan 2002, s. 28 |
| $e_n$ | $n$. barada 1, diğerlerinde 0 olan birim vektör | | Gösterim |
| $\mu_l$ | Day-ahead kısıt gölge fiyatı, $\mu\ge0$ | \$/MWh, MW başına | Hogan 2002, s. 30 |
| $F^{DA}$ | Day-ahead piyasasının kullandığı limit | MW | Bu dersin indirgemesi |

Teorem Hogan'dan gelir: denge fiyatlarında sistem operatörünün topladığı para, obligation'lara borçlu olunandan az olmaz. Hogan'ın şartı, hakların dispatch edilen ayarda değil, herhangi bir kontrol ayarında fizibil olmasıdır. Yukarıdaki üç adımlı kanıt DC model içindir. Tam AC modelde fizibil enjeksiyonların kümesi konveks değildir. Lesieutre ve Hiskens (2005), haklar fizibil olsa bile gelir yeterliliğinin o zaman bozulabildiğini küçük örneklerle gösterir.

NYISO üçüncü satırı neredeyse aynen tarifeye yazmıştır. Formula N-5:

::: formul
$$DCR_{a,h}=\text{ShadowPrice}_{a,h}\times\Bigl[\bigl(FLOW_{a,h,DAM}-FLOW_{a,h,TCC\,Auction}\bigr)+S_{a,h}\,\bigl(\text{UprateDerate}_{a,h}+\text{UnsoldCapacity}_{a,h}\bigr)\Bigr]$$
:::

İki akış da satılmış TCC'lerin akışıdır: bir kez day-ahead şebekesinde, bir kez müzayede şebekesinde. Hattın rating değişikliği $\text{UprateDerate}$ terimiyle girer (OATT §20.2.4.1). Limiti gevşetmek maliyeti düşürüyorsa NYISO'nun gölge fiyatı negatiftir ve $S_{a,h}$ −1 olur. Negatif $DCR$ açık demektir.

| Piyasa | Açığı kim taşır | Kaynak |
|---|---|---|
| PJM | FTR sahipleri. Net negatif sahipler hedefinin %100'ünü öder | M28 §8.4.2 - §8.4.4, M06 §8.4, §8.5 |
| MISO | FTR sahipleri, dönem hedeflerine orantılı | MS-OP-029 C.7, C.8 |
| ISO-NE | FTR sahipleri, orantılı | Market Rule 1 III.5.2.5, III.5.2.6 |
| SPP | TCR sahipleri, saatlik TCR tutarlarının mutlak değeri oranında günlük uplift ile. Sonraki fazla bunu önce ay içinde, sonra yıl içinde geri öder. 2025 fonlaması %85, hedef %90 - 100 | Settlements Guide §2.6.14 - §2.6.17, SPP MMU 2025 |
| NYISO | TCC tam ödenir. Açık transmission owner'lara gider. Tesis durum değişikliğinden gelen kısım sorumlu sahibe, kalanı tahsis faktörüyle | OATT §20.2.1, §20.2.5 |
| ERCOT | Önce etkilenen tesiste generator noktasında biten CRR'ler, sonra tüm pozitif CRR'ler orantılı. Fazla gelir önce eski eksik ödemelere, sonra \$10 milyon tavanlı fona, kalanı LSE'lere (load-serving entity) | ERCOT IMM s. 67-69 |

PJM'in piyasa monitörü (IMM) bu çerçeveyi reddeder. Piyasa mantığında revenue inadequacy diye bir şey olmadığını söyler, çünkü "Target allocations are not congestion" (Q2 2026, s. 961, 1015). MISO'nun monitörü ise standart çerçeveyi kullanır: haklar fiziksel olarak fizibilse MISO onları tam fonlamak için "will always collect enough congestion revenue" (2025, s. 53). Aritmetik iki okumada da aynıdır. Tartışma, farkın bir yetersizlik sayılıp sayılmayacağıdır.

## Örnek

::: ornek
**Örnek, rakamlar temsilîdir.** Tüm kısımlarda ağ aynıdır. Üç bara, eşit reaktanslı üç hat. Limitler A→B 400, A→C 500, B→C 500 MW. $U_l=0$. Kodda HiGHS ile çözüldü.

**Adım 1, dağılım faktörleri.** Referans bara C.

| Hat | $H$ A | $H$ B | A→C yolu | B→C yolu | A→B yolu | C→A yolu | C→B yolu |
|---|---:|---:|---:|---:|---:|---:|---:|
| A→B | 0.3333 | −0.3333 | 0.3333 | −0.3333 | 0.6667 | −0.3333 | 0.3333 |
| A→C | 0.6667 | 0.3333 | 0.6667 | 0.3333 | 0.3333 | −0.6667 | −0.3333 |
| B→C | 0.3333 | 0.6667 | 0.3333 | 0.6667 | −0.3333 | −0.3333 | −0.6667 |

**Adım 2, SFT, normal şebeke.** Her satırda akışı $\sum q_kD_{l,k}$ ile topluyoruz.

| Set | Haklar | A→B | A→C | B→C | Sonuç |
|---|---|---:|---:|---:|---|
| 1 | A→C 600, B→C 300 | 100 | 500 | 400 | Geçer, limitte |
| 2 | Set 1 + A→B 150 | 200 | 550 | 350 | Kalır, 50 MW aşım |
| 3 | Set 2 + C→A 75 obligation | 175 | 500 | 325 | Geçer |
| 3b | Set 2 + C→A 75 option | 200 | 550 | 350 | Kalır |

Set 2: $150\times\tfrac13=50$ MW eklenir. Set 3: $75\times(-\tfrac23)=-50$ MW silinir. Set 3b'de option aynı 75 MW'tır, ama $[-\tfrac23]^{+}=0$ olduğu için hiçbir şey silmez.

**Adım 3, SFT, tek eleman kaybı.** B→C düşsün, A→C izlensin. Emergency limit 800 MW olsun.

$$\Lambda_{AC,BC}=\frac{1/3}{1-2/3}=1$$

A→C yolu için $D^{(c)}=\tfrac23+1\cdot\tfrac13=1$. B→C yolu için $D^{(c)}=\tfrac13+1\cdot\tfrac23=1$. B→C hattı yoksa C'ye giden her şey A→C'den geçer. Set 1 bu hatta $600+300=900$ MW yazar, 800'ü 100 MW aşar. Set 1 normal testten geçti, kayıp testinden kaldı. Kapasiteyi çoğu zaman hattın normal limiti değil, bir kayıp sonrası kısıt belirler.

**Adım 4, müzayede.** Bu adımda yalnız normal limitler var. Teklifler bir saat için \$/MW.

| Teklif | Yol | Azami MW | Teklif | Temizlenen | Takas fiyatı | Ödeme |
|---|---|---:|---:|---:|---:|---:|
| b1 | Obligation A→C | 800 | 38 | 650 | 38 | 24,700 |
| b2 | Obligation B→C | 500 | 19 | 0 | 19 | 0 |
| b3 | Obligation A→B | 300 | 15 | 0 | 19 | 0 |
| b4 | Obligation C→B | 200 | −16 | 200 | −19 | −3,800 |
| b5 | Option A→C | 200 | 39 | 200 | 38 | 7,600 |

Yalnız A→C ileri limiti bağlar, $\mu=57$. Çözüm elle de okunur. Teklifi A→C faktörüne böl, her MW kapasitenin değerini bulursun:

| Teklif | Hesap | Kapasite MW başına |
|---|---|---:|
| b5 | $39/(2/3)$ | 58.5 |
| b1 | $38/(2/3)$ | 57 |
| b2 | $19/(1/3)$ | 57 |
| b4 | $16/(1/3)$, kapasite yaratmanın maliyeti | 48 |
| b3 | $15/(1/3)$ | 45 |

b5 önce dolar. b4'ün yarattığı kapasite 48 dolara mal olur, 57'den ucuzdur, bu yüzden o da temizlenir. Kalanı b1 alır: $650\cdot\tfrac23-200\cdot\tfrac13+200\cdot\tfrac23=500$ MW. b3 45 değerindedir, dışarıda kalır.

Fiyatlar: A→C $57\cdot\tfrac23=38$. B→C $57\cdot\tfrac13=19$. A→B $57\cdot\tfrac13=19$. C→B $57\cdot(-\tfrac13)=-19$. Option A→C 38. b5 ve b1 aynı fiyatı öder, çünkü tek kısıt bağlıyken bu yolda option ile obligation ayrışmaz.

Gelir: $24{,}700-3{,}800+7{,}600=\$28{,}500$. Dual değeri: $57\times500=\$28{,}500$. Amaç fonksiyonu \$29,300 çıkar. Aradaki \$800, teklif sahiplerinin artığıdır: b5 $(39-38)\times200=200$, b4 $(-16+19)\times200=600$.

Aynı dualla C→B yolunun option fiyatı 0'dır, obligation fiyatı −19. Option'ın negatif ödemesi olmadığı için ters akış fiyatı almaz.

**Adım 5, eşitlik.** b2'nin teklifi fiyatına eşittir. Ödüller bu yüzden tek değildir. Kod, optimumda b1 için [400, 650], b2 için [0, 500] aralığını verir. b1 400 ve b2 500 de aynı \$29,300 değeri, aynı \$28,500 geliri, aynı fiyatları verir. Fiyatlar sabittir, ödüller değildir. Kayıp testi bu eşitliği ayırır: 650 ve 0 ikilisi kayıp sonrası A→C'ye 650 MW, 400 ve 500 ikilisi 900 MW yazar.

**Adım 6, kayıp kısıtı fiyata girer.** Müzayedeye Adım 3'teki kısıtı $F^{E}=620$ MW ile ekleyelim. Bu sefer iki kısıt bağlar, ödüller tektir. Dualleri b3 ve b1 belirler. A→B yolunun kayıp sonrası faktörü 0'dır:

$$15=\tfrac13\mu\Rightarrow\mu=45,\qquad38=\tfrac23\mu+\nu\Rightarrow\nu=8$$

| Teklif | Yol | Temizlenen | Fiyat | Fiyat, Adım 4 |
|---|---|---:|---:|---:|
| b1 | Obligation A→C | 620 | 38 | 38 |
| b2 | Obligation B→C | 0 | 23 | 19 |
| b3 | Obligation A→B | 60 | 15 | 19 |
| b4 | Obligation C→B | 200 | −23 | −19 |
| b5 | Option A→C | 200 | 38 | 38 |

Gelir \$27,460 olur, $45\times500+8\times620$ ile aynı. A→C fiyatı değişmedi, ama B→C ile A→B arasındaki denge değişti. Kayıp kısıtı B→C'yi yükler, A→B'yi yüklemez.

**Adım 7, iki kısıt, option ile obligation ayrılır.** Yeni bir müzayede: A→C obligation 2,000 MW için \$48, A→B obligation 2,000 MW için \$39. Ödüller 600 ve 300 MW. Hem A→B hem A→C dolar, $\mu_{AB}=30$, $\mu_{AC}=57$. Gelir $600\times48+300\times39=\$40{,}500=30\times400+57\times500$.

| Yol | Faktörler (A→B, A→C) | Obligation | Option |
|---|---|---:|---:|
| A→C | 1/3, 2/3 | 48 | 48 |
| A→B | 2/3, 1/3 | 39 | 39 |
| B→C | −1/3, 1/3 | 9 | 19 |
| C→B | 1/3, −1/3 | −9 | 10 |
| B→A | −2/3, −1/3 | −39 | 0 |

B→C yolunda obligation: $30(-\tfrac13)+57(\tfrac13)=9$. Option negatif terimi atar: $57(\tfrac13)=19$. Nodal farktan 9 çıkar, yani 48 − 39. 19 buradan okunamaz.

**Adım 8, normal day-ahead günü.** G1 A'da \$20, G2 B'de \$40, ikisi de 1,000 MW. C'de 900 MW yük. A→C limiti 500.

| Kalem | Değer |
|---|---:|
| Üretim | $g_1=600$, $g_2=300$ |
| LMP A, B, C | 20, 40, 60 |
| $\mu_{AC}$ | 60 |
| Yük öder | $900\times60=54{,}000$ |
| Üretici alır | $600\times20+300\times40=24{,}000$ |
| Tıkanıklık geliri | $54{,}000-24{,}000=30{,}000=60\times500$ |
| Set 1 hedef ödemesi | $600\times40+300\times20=30{,}000$ |

Tam fonlanır. Adım 4'ün ödülleri de aynı parayı ister: $650\times40+200\times(-20)+200\times40=30{,}000$. 400 ve 500 ikilisi de 30,000 ister, çünkü ikisi de A→C'ye 500 MW yazar. Hak sahipleri 28,500 ödedi, 30,000 aldı. Toplam kâr \$1,500, yani bu örnekte $(60-57)\times500$. 28,500 ise ARR sahiplerine gitti.

**Adım 9, kesinti günü.** Haklar 500 MW limitle satıldı. Day-ahead günü limit 400 MW.

| Kalem | Değer |
|---|---:|
| Üretim | $g_1=300$, $g_2=600$ |
| A→C akışı | $\tfrac23\cdot300+\tfrac13\cdot600=400$ |
| LMP A, B, C | 20, 40, 60, aynı üniteler marjinal |
| Yük öder | 54,000 |
| Üretici alır | $300\times20+600\times40=30{,}000$ |
| Tıkanıklık geliri | $24{,}000=60\times400$ |
| Set 1 hedef ödemesi | 30,000 |
| Açık | \$6,000 |
| Ödeme oranı | $24{,}000/30{,}000=$ %80 |

Formül aynı sonucu verir: $60\times(500-400)=\$6{,}000$. NYISO'nun N-5 formülü aynı tutarı eksi işaretle verir: $-60\times[0+100]=-6{,}000$, yani düşen rating'den sorumlu sahibe yazılan bir bedel. Bu örnekte yük aynı parayı ödedi, LMP'ler değişmedi, hakların hedefi değişmedi. Para tarafında değişen tek kalem üreticiye gidendir. Fiyat ekranında kesintinin izi görünmez. Adım 4'ün ödülleri için toplamda hak sahipleri 24,000 alır ve 28,500 ödemiştir, yani \$4,500 kaybeder. Kaybı hak hak bölüştürme kuralı ARR ve eksik fonlama dersindedir.

**Adım 10, ters yön.** Yalnız A→C 450 MW hak satılmış olsun. Normal günde bu hat üzerinde $450\cdot\tfrac23=300$ MW yazar. Hedef ödeme $450\times40=18{,}000$, tıkanıklık geliri 30,000, fazla \$12,000. Formül: $60\times(300-500)=-12{,}000$. Açık da fazla da aynı denklemdendir.
:::

::: dikkat
**SFT'den geçmek ödemeyi garanti etmez.** Eşitsizlik yalnız aynı şebekede geçerlidir. Müzayede bir şebeke varsayar, day-ahead başka bir şebekede çalışır. Adım 9 açığın saat başına kaynağını verir: gölge fiyat çarpı akış farkı. Bu yüzden bir yolun beklenen ödeme oranı kesinti takvimine bağlıdır.
:::

::: dikkat
**Gelir yeterliliği, yatırımın verimli olacağını göstermez.** Aynı şebeke modelinde hak ödemelerinin tıkanıklık gelirinden karşılanabilmesi, yeni bir iletim yatırımının toplumsal açıdan verimli ölçekte yapılacağını veya maliyetini geri kazanacağını kanıtlamaz. Joskow ve Tirole'nin Şubat 2003 tarihli NBER WP9534 modelinde, marjinal yatırımın özel getirisi ile toplumsal faydası sıkı koşullara bağlıdır: rekabetçi düğümsel fiyatlar, artan ölçek getirilerinin bulunmaması ve iyi tanımlanmış haklar gibi.

Büyük ve bölünemeyen bir genişlemede yatırımcının genişleme sonrası fiyat farkından kazandığı gelir, toplam tıkanıklık maliyeti tasarrufunun altında kalabilir. Bu modelde yeni haklar genişlemenin ardından daralan fiyat farkıyla değerlenir; tasarruf ise genişleme boyunca sağlanan kazancı kapsar. Bu tarihsel teorik ayrım, güncel bir PJM ödeme kuralı değildir ([Joskow ve Tirole, 2003 çalışma makalesi, çıkarılmış PDF s. 16–17 ve 23](https://www.nber.org/papers/w9534)).
:::

::: dikkat
**Dejenere müzayedede ödülü değil fiyatı raporla.** Adım 4 ve 5'te iki ayrı ödül seti aynı değeri verir, fiyatlar tektir. Bir çözücünün yazdığı ödül, eşit tekliflerde hangi köşeye düştüğüne bağlıdır. Tersi de olur: dolu kısıt sayısı ara değerli ödül sayısını aşarsa ödüller tektir, dualler değildir. Adım 6'yı $F^{E}=600$ ile çözersen üç kısıt dolar, iki ödül ara değerde kalır. A→B limitinin değeri artış yönünde 0, azalış yönünde 22.5 çıkar. Bu yüzden örnek 620 kullanır.
:::

## Veride nerede görürsün

::: veri
| Sistem | Rapor veya feed | Alan |
|---|---|---|
| PJM FTR sayfası | `2026-2027-annual-auction-round-4-results.xlsx`, sayfa `Annual 2026-27 Results RD 4` | `FTRID`, `Period Type`, `Source Node`, `Sink Node`, `Trade Type`, `Hedge Type`, `Cleared MW`, `Obligation MCP`, `Option MCP` |
| Aynı dosya | `Obligation Nodal Prices RD 4` | `Node`, `PNODEID`, dönem başına nodal fiyat: 24H, On Peak, Wknd On Peak, Daily Off Peak |
| Aynı dosya | `Option Path Prices RD 4` | Yol başına option fiyatı |
| Aynı dosya | `Binding Constraints RD 4` | `Constraint`, `Ctg Id`, `Period Type`, `Marginal Value`, `Limit` |
| PJM FTR sayfası, SFT girdileri | `...-annual-auction-contingencies-modeled`, `...-annual-transmission-outages.xlsx`, `...-uncompensated-flow-modeled-on-historically-congested-facilities.xlsx` | Kayıplar, kesintiler, $U_l$ tahminleri |
| MISO | FTR müzayede sonuçları, BPM-004 §4.10.8.1(g) | Bidder, MW, dönem, tur, vade, noktalar, takas fiyatı |
| ISO-NE ISO Express | `/isoexpress/web/reports/auctions/-/tree/auction-results-ftr` | Müzayede sonuçları |
| ISO-NE ISO Express | `/isoexpress/web/reports/billing/-/tree/cong-rev-summary` | Tıkanıklık geliri |
| Day-ahead gölge fiyatı | MISO `YYYYMMDD_da_bc.xls`, ERCOT DAM Shadow Prices NP4-191-CD | Bağlı kısıt ve gölge fiyat |
| Fonlama | PJM IMM Tablo 13-47 ve 13-48, MISO IMM Şekil 28, ERCOT IMM Şekil 43, SPP MMU fonlama tabloları | Hedef ödeme, gelir, ödeme oranı |

**Gerçek sınama, PJM 2026/27 yıllık müzayede dosyaları, 2026-12-28'de yeniden okundu.**

| Tur | Alış, \$ milyon | Satış, \$ milyon | Net, \$ milyon |
|---|---:|---:|---:|
| 1 | 976.8 | 57.4 | 919.4 |
| 2 | 984.6 | 43.2 | 941.4 |
| 3 | 998.3 | 34.8 | 963.5 |
| 4 | 1,035.7 | 104.3 | 931.4 |

Yuvarlanmış net satırlar 3,755.7 toplar. Dosyadan tam toplam \$3,755.8 milyondur ve PJM IMM'in raporladığı net gelirle aynıdır (Q2 2026 §13, s. 960).

Round 4'te 134,067 obligation satırının hepsi Obligation MCP = sink nodal fiyatı − source nodal fiyatı eşitliğini sağlar. 5,296 option satırının hepsinde Option MCP ≥ Obligation MCP'dir. 15,538 düğümde 24H fiyatı On Peak, Wknd On Peak ve Daily Off Peak toplamına bir cent içinde eşittir.

Bir yol okuma örneği: Western Hub nodal fiyatı \$119,447.12/MW-yıl, DOM \$221,222.89/MW-yıl. 24 saatlik Western Hub → DOM obligation \$101,775.77/MW-yıl temizlendi, 8,760 saate bölününce \$11.62/MWh eder.

Round 4 dosyasında en az bir zaman bloğunda bağlayan 987 kısıt satırı var. En büyük on-peak `Marginal Value` −250,000, kısıt `Pres - Tibbs 138 kV l/o Commodore - Jord 345_kV`, limit 46 MW. Addaki `l/o` genelde "loss of" diye okunur. Yani izlenen hat Pres - Tibbs, varsayılan kayıp Commodore - Jord olur. Adım 3 ve 6'nın gerçek karşılığı budur.
:::

::: dikkat
**PJM dosyalarında `Marginal Value` işareti bu dersteki $\mu\ge0$ ile terstir.** Dört round dosyasındaki bütün marginal value'lar negatiftir. NYISO'nun tarife gölge fiyatı da genelde negatiftir. Karşılaştırmadan önce işareti çevir. Ayrıca $R=\mu F$ eşitliğini gerçek dosyaya doğrudan uygulama. Tur başına kapasite payı, sabit pozisyonlar ve dönem ölçeği işe girer, ve bu mutabakat burada yapılmadı.
:::
