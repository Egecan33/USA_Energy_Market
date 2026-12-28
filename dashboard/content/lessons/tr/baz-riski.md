---
id: baz-riski
track: ftr
title: "Hub'dan düğüme baz riski"
minutes: 15
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "PJM Manual 6: Financial Transmission Rights, Rev. 35, yürürlük 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§1.1, §1.2.2, §6.1 (FTR kayba karşı korumaz), §8.3 (Target Allocation)"
  - title: "Hogan, Financial Transmission Right Formulations, 2002-03-31"
    url: "https://belfercenter.org/sites/default/files/pantheon_files/files/publication/Financial%20Transmission%20Right%20Forumulations.pdf"
    section: "s. 28 (hub üzerinden ayrıştırma)"
  - title: "MISO BPM-004 FTR and ARR, r29, yürürlük 2026-07-31"
    url: "https://cdn.misoenergy.org/BPM-004%20FTR%20and%20ARR49548.zip"
    section: "§4.3(e) (gerçek zaman tıkanıklığına karşı koruma yok)"
  - title: "MISO MS-OP-029 Market Settlements, r61, yürürlük 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "C.1, s. 140 (yalnız obligation FTR)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.2 denklem 5-12, s. 203 (hub ağırlığı), s. 40 (ARR zone'u olan Hub CPNode)"
  - title: "ISO-NE Market Rule 1, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.8 (hub, aritmetik ortalama), III.5.2.4 (FTR hedefi), III.7.3.4 (on-peak saatleri)"
  - title: "NYISO OATT, Attachment N"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "20.2.3, Formula N-4 (TCC ödemesi)"
  - title: "NYISO Market Services Tariff, damga 2026-09-16"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§17.1.1, §17.1.5 (11 zone, yük ağırlıklı ortalama), tanımlar (Trading Hub), §4.5.5"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "s. 59-60 (CRR obligation ve option, day-ahead fiyat farkı)"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "4.5.3.1 (BAA başına MEC), 4.5.4.1 (hub ağırlığı önceden belirli ve sabit)"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-18"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.6.14 (TCR, day-ahead MCC farkı)"
  - title: "SPP Markets Public Data Guide and Samples v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-LMP-SL-202601300100.csv (BAA başına MEC)"
  - title: "PJM LMP Hub Definitions, güncelleme 2026-12-16"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/lmp-model-info/lmp-hub-definitions.xlsx"
    section: "12 hub, sabit bara faktörleri"
  - title: "PJM 2026/27 yıllık FTR müzayedesi, Round 4 sonuçları"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ftr/annual-ftr-auction/2026-2027/2026-2027-annual-auction-round-4-results.xlsx"
    section: "Obligation Nodal Prices RD 4, 24H ve On Peak"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-10-30"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv"
    section: "HE18, .H.INTERNAL_HUB, UN.ALTRESCO13.8ALTR"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "HE18, INDIANA.HUB, EAI.WSTMMP.ARR"
  - title: "ICE ürün listesi"
    url: "https://www.ice.com/api/productguide/info/codes/all/csv"
    section: "Elektrik grubu, 2026-12-28'de okundu"
  - title: "ICE AEP Dayton DA Energy + Congestion (ADR)"
    url: "https://www.ice.com/products/81935217"
    section: "Ürün tanımı ve Reference Price A, 2026-12-28'de okundu"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ICE elektrik dosyası, Mid C ve Palo Verde"
  - title: "Nodal Exchange power sayfası"
    url: "https://www.nodalexchange.com/products/power/"
    section: "Hub, zone ve düğüm kontratları; LMP, Energy + Congestion ya da Energy uzlaşması"
  - title: "Norton Rose Fulbright, Corporate VPPAs: Risks and Sensitivities, 2020-06"
    url: "https://www.projectfinance.law/publications/2020/june/corporate-vppas-risks-and-sensitivities"
    section: "Hub ve düğüm fiyatı, Ağustos 2019 ERCOT örneği, ikincil kaynak"
  - title: "Bartlett, RFF WP 19-06"
    url: "https://www.rff.org/documents/2008/WP_19-06_Bartlett.pdf"
    section: "PDF s. 11-13 (bank hedge)"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "da_hrl_lmps alanları"
  - title: "ERCOT api-specs, pubapi-apim-api.json"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-190-CD (DAM Settlement Point Prices)"
  - title: "gridstatus istemci kodu"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "NYISO dosya adları, ikincil kaynak"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
quiz:
  - q: "Örnek. Bir üretici hub'da 50 $/MWh sabit fiyatla sattı. Day-ahead saatte düğüm LMP 44.00, congestion -1.50, kayıp -0.40. Hub LMP 47.00, congestion 0.50, kayıp 0.60. Elinde üretimine eşit düğümden hub'a FTR var. FTR maliyetini yok say. MWh başına geliri kaç dolar olur?"
    choices: ["47.00", "49.00", "50.00"]
    answer: 1
    why: "Basis 44 - 47 = -3.00, yani hedge'siz gelir 47.00. FTR, hub ile düğüm congestion farkını öder: 0.50 - (-1.50) = 2.00. Toplam 49.00 olur. Sağlama: F + (kayıp farkı) = 50 + (-0.40 - 0.60) = 49.00. FTR congestion'ı kapatır, 1.00 dolarlık kayıp farkı açık kalır."
  - q: "Örnek. Yük düğümde gerçek zamanda tüketiyor ve hub forward'ı da gerçek zamanda uzlaşıyor. F = 60. FTR, day-ahead congestion farkı olan 35.93'ü ödedi. Gerçek zamanda congestion farkı 50.00, kayıp farkı -4.00. FTR maliyetini yok say. MWh başına maliyet kaç dolardır?"
    choices: ["56.21", "70.07", "106.00"]
    answer: 1
    why: "Gerçek zaman basis'i 50 - 4 = 46.00. Maliyet 60 + 46 - 35.93 = 70.07 olur. FTR gerçek zaman farkını değil, day-ahead farkını öder. Açık kalan parça 50 - 35.93 = 14.07 congestion ve -4.00 kayıptır. 56.21 yalnız day-ahead uzlaşmasında doğrudur. 106.00 ise FTR gelirini unutur."
  - q: "PJM 2026/27 Round 4 müzayedesinde 24 saatlik obligation düğüm fiyatları, MW-yıl başına: WESTERN HUB 119,447.12 ve DOM 221,222.89 dolar. WESTERN HUB'dan DOM'a FTR'ın MWh başına maliyeti (P/T) kaç dolardır?"
    choices: ["11.62", "24.85", "25.25"]
    answer: 0
    why: "Yol fiyatı sink eksi source'tur: 221,222.89 - 119,447.12 = 101,775.77 dolar/MW-yıl. 24 saatlik ürün 8,760 saate yayılır: 11.62. 24.85, 24 saatlik fiyatı on-peak saatine (4,096) böler. 25.25 ise source'u çıkarmayı unutur."
  - q: "Bir analist ERCOT'ta bir CRR'ın da PJM FTR'ı gibi yalnız congestion farkı ödediğini varsayıyor. Kaynaklar neyi destekliyor?"
    choices: ["Doğru, bütün ISO'larda hak yalnız congestion bileşenini öder", "Yanlış. ERCOT CRR'ı sink ile source arasındaki day-ahead fiyat farkını, yani farkın tamamını öder", "Yanlış. ERCOT'ta CRR yalnız kayıp farkını öder"]
    answer: 1
    why: "PJM, MISO, ISO-NE, NYISO ve SPP congestion bileşeni farkını öder. ERCOT'un piyasa monitörü CRR'ı sink ile source arasındaki day-ahead fiyat farkı olarak tanımlar. Bu yüzden ayrı bir kayıp terimi açıkta kalmaz."
  - q: "Bir fiyat dosyası congestion'ı ters işaretle yayımlıyor, yani LMP = enerji + kayıp - yayımlanan congestion. Sütun düğümde -9.00, zone'da -2.00. Düğüm eksi zone basis'inin congestion parçası kaç dolardır?"
    choices: ["-7.00", "+7.00", "-11.00"]
    answer: 1
    why: "Böyle bir sütunda negatif congestion fiyatı yükseltir. Parça -(-9.00 - (-2.00)) = +7.00 olur. Sütunları doğrudan çıkaran kod işareti ters bulur. NYISO'nun yayımladığı dosyalar böyledir. Yeni bir dosyada aynı aralıkta iki lokasyonun enerjisini hesapla: yalnız doğru işaret ikisinde aynı değeri verir."
---

Basis, bir düğümün fiyatı ile bir hub'ın fiyatı arasındaki farktır. Hub, seçilmiş düğümlerin ağırlıklı ortalamasıdır. ABD'de forward kontrat çoğunlukla hub'da yazılır, ama üretici kendi düğümünde para alır, yük kendi düğümünde öder. Hub'da fiyatını sabitleyen taraf mutlak fiyat (outright) riskini devreder, yerine basis riskini alır. Bu fark gerçek saatlerde küçük de olur, büyük de. ISO-NE'de 2026-10-30 HE18 (hour ending, saat bitişi) saatinde bir düğümün farkı -\$1.90/MWh idi. MISO'da aynı gün aynı etikette bir konumun farkı +\$32.14/MWh idi. Uç örnek daha serttir: Ağustos 2019'da ERCOT North hub'ı \$9,000/MWh'a kadar çıkarken düğüm fiyatları yalnız \$1,000 idi (ikincil kaynak, Norton Rose). Bu ders basis'i iki parçaya ayırır ve FTR'ın hangi parçayı kapattığını dolarına kadar hesaplar.

## Nasıl çalışır

### Fark nereden doğar

LMP (locational marginal price) üç parçadır: enerji, congestion (tıkanıklık) ve marjinal kayıp. Enerji parçası aynı şebekede her düğümde aynıdır. Bu yüzden hub ile düğümü çıkarınca enerji gider. Geriye iki şey kalır: şebeke kısıtının iki noktaya farklı etkisi ve kaybın iki noktaya farklı etkisi. Basis bundan ibarettir.

Hub bir ortalama olduğu için kısıtları yumuşatır. Tek bir düğüm ise kısıtın etkisini tam taşır. Hub içindeki bir düğümün bile basis'i vardır, çünkü hub o düğümün değil, grubun ortalamasıdır.

### Hedge'in üç katı

Üç pozisyon üst üste konur.

1. **Fiziksel pozisyon.** Yük düğüm LMP'si öder, üretici düğüm LMP'si alır.
2. **Hub forward'ı.** Sabit fiyat $F$ üzerinden hub fiyatına karşı uzlaşır. Mutlak fiyatı kapatır, basis'i kapatmaz.
3. **FTR (financial transmission right).** Bir noktadan diğerine, day-ahead congestion farkını MW başına öden finansal haktır. Enerji teslimi gerektirmez. Hub ile düğüm arasında alınırsa basis'in congestion parçasını kapatır.

PJM kuralı nettir: FTR sahibini kayıp ödemesine karşı ("against payment for losses") korumaz (M06 §6.1). Yani FTR'lı pozisyonda kayıp farkı açık kalır. MISO da ayrı bir sınır koyar: FTR, saatlik real-time fiyatlara bağlı congestion ödemesinden korumaz (BPM-004 §4.3(e)). FTR day-ahead farkını öder. Gerçek zamanda uzlaşan miktar bu korumanın dışındadır.

### Hub neden işe yarar

FTR'lar hub üzerinden bölünebilir. Hogan bunu şöyle yazar: $(p_2-p_{HUB})+(p_{HUB}-p_1)=(p_2-p_1)$. Bunun hub'da ticareti desteklediğini söyler. Düğümden hub'a bir hak ile hub'dan başka düğüme bir hak, doğrudan düğümden düğüme hakla aynı parayı öder. Bu yüzden herkes tek düğümde ticaret yapmak zorunda kalmaz. Likidite hub'da toplanır, düğüme kalan mesafe ayrı bir hakla kapatılır.

### Üreticide durum daha zor

Bank hedge, ERCOT'ta yaygın bir rüzgâr yapısıdır. Proje düğümde para alır, swap'ı hub'da uzlaştırır ve üretse de üretmese de sabit saatlik hacim borçludur (Bartlett, RFF WP 19-06). FTR burada tam çözüm değildir. FTR MW'ı sabittir, üretim değişir, kayıp da açık kalır. Şekil ve hacim hesabı "PPA ve sanal PPA" dersindedir.

### Forward tarafında ne var

2026-12-28'de ICE elektrik grubunda hub ve zone bazında future vardı, ama adında "Basis" geçen ürün yoktu. Yine de ayrı bir konum ürünü var: ICE ADR, AEP Dayton DA Energy + Congestion. Bu kontrat Western Hub day-ahead enerjisini AEP Dayton day-ahead congestion'ı ile toplar, yani kayıp içermez. ICE'ta bu tipten 12 kontrat listeleniyordu. Nodal Exchange "commercially significant hubs, zones, and nodes" listelediğini, kontratların tam LMP, enerji artı congestion ya da yalnız enerji üzerinden uzlaşabildiğini yazar. Düğümde tam LMP üzerinden uzlaşan bir kontrat kaybı da kapsar. Tek tek kontrat şartları okunmadı.

## Hesap

::: formul
Basis, $n$ düğümü ve $H$ hub'ı için, $h$ saatinde:

$$B_{n,h}=LMP_{n,h}-LMP_{H,h}=\left(C_{n,h}-C_{H,h}\right)+\left(L_{n,h}-L_{H,h}\right)$$

Hub, düğümlerin ağırlıklı ortalamasıdır:

$$LMP_{H,h}=\sum_{i\in H}w_i\,LMP_{i,h},\qquad \sum_{i}w_i=1$$

Düğümde tüketen, hub'dan $F$ fiyatıyla alan ve miktarı kadar hub'dan düğüme FTR tutan yükün MWh maliyeti:

$$\text{Maliyet}_h=F+B_{n,h}-\left(C^{DA}_{n,h}-C^{DA}_{H,h}\right)+\frac{P}{T}=F+\left(L^{DA}_{n,h}-L^{DA}_{H,h}\right)+\frac{P}{T}$$

Düğümde üreten, hub'da $F$ fiyatıyla satan ve düğümden hub'a FTR tutan üreticinin MWh geliri aynı cebirin aynasıdır:

$$\text{Gelir}_h=F+B_{n,h}+\left(C^{DA}_{H,h}-C^{DA}_{n,h}\right)-\frac{P}{T}=F+\left(L^{DA}_{n,h}-L^{DA}_{H,h}\right)-\frac{P}{T}$$

FTR miktarı yükten farklıysa ya da hak eksik fonlanıyorsa saatlik dolar tutarı:

$$\text{Tutar}_h=Q\,(F+B_{n,h})-\rho_h\,q\left(C^{DA}_{n,h}-C^{DA}_{H,h}\right)+q\,\frac{P}{T}$$

Yük ve forward gerçek zamanda uzlaşırsa, FTR yine day-ahead farkını öder:

$$\text{Maliyet}_h=F+\left(L^{RT}_{n,h}-L^{RT}_{H,h}\right)+\Bigl[\left(C^{RT}_{n,h}-C^{RT}_{H,h}\right)-\left(C^{DA}_{n,h}-C^{DA}_{H,h}\right)\Bigr]+\frac{P}{T}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $B_{n,h}$ | Düğüm eksi hub farkı, basis | \$/MWh | Tanım |
| $LMP_{n,h}$, $LMP_{H,h}$ | Düğüm ve hub fiyatı | \$/MWh | MISO BPM-002 r27 §5.1.2, denklem 5-12 |
| $C$ | Congestion bileşeni. MISO'da MCC | \$/MWh | M06 §8.3 |
| $L$ | Marjinal kayıp bileşeni. MISO'da MLC | \$/MWh | M06 §6.1: FTR bunu kapatmaz |
| $w_i$ | Düğümün hub'daki ağırlığı | Boyutsuz | BPM-002 §5.1.2 |
| $F$ | Hub'da sabitlenen fiyat | \$/MWh | Kontrat |
| $P$ | FTR müzayede fiyatı | \$/MW, dönem için | M06 §8.3 |
| $T$ | Üründeki saat sayısı | Saat | Ürün tanımı |
| $P/T$ | FTR'ın MWh başına maliyeti | \$/MWh | Türetme |
| $Q$ | Düğümdeki yük | MW, saat için MWh | Pozisyon |
| $q$ | FTR miktarı | MW | M06 §8.3 |
| $\rho_h$ | Ödeme oranı (payout ratio). Tam fonlamada 1 | Boyutsuz | Fonlama kuralı piyasaya göre değişir |
| $DA$, $RT$ | Day-ahead ve real-time (gerçek zaman) uzlaşması | Etiket | İki aşamalı uzlaşma |

Yük denklemi, yükün hub ve düğümde day-ahead uzlaştığını varsayar. Üretici, $\text{Tutar}_h$ ve RT satırları aynı tanımlardan türetilmiştir, bir tarifede bu biçimde yazmaz.

Piyasalar hakkı farklı tanımlar (2026-12-28 itibarıyla):

| Piyasa | Hak | Öder | Kayıp | Kaynak |
|---|---|---|---|---|
| PJM | FTR, obligation ve option | DA congestion farkı | Açık | M06 §6.1, §8.3 |
| MISO | FTR, yalnız obligation | DA MCC farkı | Ödeme formülünde yok | MS-OP-029 r61 C.1 |
| ISO-NE | FTR | DA Congestion Component farkı | Açık | MR1 III.5.2.4 |
| NYISO | TCC | $(CCPOW-CCPOI)\times TCCMW$ | Formül yalnız congestion terimi içerir | OATT 20.2.3, Formula N-4 |
| ERCOT | CRR | Piyasa monitörünün anlatımıyla DA fiyat farkı, sink eksi source | Ayrı kayıp terimi açıkta kalmaz | Potomac ERCOT 2025, s. 59-60. Protocols açılmadı |
| SPP | TCR | DA MCC farkı | Ödeme formülünde yok | Settlements Guide 3.1 §2.6.14 |
| CAISO | CRR | Doğrulanmadı: caiso.com bu ağı reddetti | Doğrulanmadı | Yok |

Hub tarafı da aynı değildir:

| Piyasa | Hub ağırlığı | Basis için sonucu |
|---|---|---|
| MISO | Çoğu hub'da önceden belirli ve sabit | Sabit sepete göre fark |
| ISO-NE | Hub düğümlerinin aritmetik ortalaması | Basit ortalamaya göre fark |
| PJM | Sabit bara faktörleri. 2026-12-16 dosyasında 12 hub, `AEP GEN HUB` 25 bara | Tanım dosyası sürümlü izlenmeli |
| NYISO | "Trading Hub" bir yük zone'u içindeki sanal bir konumdur ve o zone'un LBMP'siyle fiyatlanır. 11 zone var, zone fiyatı yük ağırlıklı ortalamadır | Fark zone'a göre kurulur |
| SPP | Önceden belirli ve sabit. MEC BAA (balancing authority area) başına ayrıdır | İki BAA arasında enerji terimi sıfırlanmaz |
| ERCOT | Trading hub var, ağırlıklar doğrulanmadı | Yalnız yayımlanan fiyatlar kullanılır |
| CAISO | Doğrulanmadı | Çıkarmadan önce dosyada dördüncü bir bileşen (sera gazı) olup olmadığına bak |

SPP'nin 2026-01-30 day-ahead örnek dosyasında ilk saatin MEC'i `SPP` BAA'sında (Doğu) 26.93, `SWPW` BAA'sında (Batı) 23.45 idi. Saat bitişi 08:00'de 201.86'ya karşı 18.61 idi. Bu yüzden "enerji sadeleşir" cümlesi SPP'de aynı BAA içinde geçerlidir.

Bilateral hub'lar ayrı bir konudur. Mid C ve Palo Verde, EIA'nın yeniden yayımladığı ICE verisinde hacim ve fiyat olarak görünür, LMP ayrımı yoktur. Oradaki basis bu dersin dışındadır.

::: dikkat
**"FTR'ım var" demek "basis'im kapalı" demek değildir.** FTR yalnız congestion parçasını öder. ISO-NE örneğinde basis -\$1.90 iken FTR 0 öder. Kayıp farkı için ayrı bir görüş gerekir.

**Obligation iki yönlüdür.** Fark negatifse FTR sahibi öder. Formüldeki işaret bunu taşır. Ama $\rho_h$ yalnız pozitif hedefe uygulanır: PJM negatif hedefi her zaman tam tahsil eder (M28 §8.4). Formül $\rho_h<1$ iken negatif farkı da kısar; o saatlerde $\rho_h=1$ al. Sadece pozitif getiri hesaplama.

**Saat etiketi.** MISO dosyaları yıl boyu EST'dir. ISO-NE yerel Doğu saatidir. 2026-10-30'da iki dosyanın HE18'i aynı saat değildir. Basis aynı dosya içinde hesaplanır, bu yüzden sorun çıkmaz. İki ISO'yu saat saat karşılaştırırken sorun çıkar.
:::

## Örnek

::: ornek
**Sayıların türü.** B ve C'deki fiyatlar gerçektir, E'deki müzayede fiyatları da gerçektir, hepsi 2026-12-28'de yeniden okundu. A örnektir. $F$, $P/T$, MW miktarları ve gerçek zaman farkları da örnektir. Hesaplar Python ile çalıştırıldı.

**A. Hub'ın içi (örnek).** Hub iki düğümlü, ağırlıklar 0.6 ve 0.4. Enerji \$35.00.

| Konum | Enerji | Congestion | Kayıp | LMP |
|---|---:|---:|---:|---:|
| Düğüm 1 (0.6) | 35.00 | 3.00 | 0.50 | 38.50 |
| Düğüm 2 (0.4) | 35.00 | -2.00 | -0.50 | 32.50 |
| Hub | 35.00 | 1.00 | 0.10 | 36.10 |
| Düğüm $n$ | 35.00 | 7.00 | -1.00 | 41.00 |

1. Hub LMP: 0.6 × 38.50 + 0.4 × 32.50 = 36.10. Bileşenler aynı ağırlıkla geçer: 0.6 × 3.00 + 0.4 × (-2.00) = 1.00 ve 0.6 × 0.50 + 0.4 × (-0.50) = 0.10.
2. Basis: 41.00 - 36.10 = **+\$4.90**.
3. Ayrışma: congestion 7.00 - 1.00 = +6.00, kayıp -1.00 - 0.10 = -1.10. Toplam +4.90. Enerji farkı 0.

**B. ISO-NE, gerçek saat, day-ahead, 2026-10-30 HE18.**

| Konum | LMP | Enerji | Congestion | Kayıp |
|---|---:|---:|---:|---:|
| `.H.INTERNAL_HUB` | 40.35 | 39.97 | 0.01 | 0.37 |
| `UN.ALTRESCO13.8ALTR` | 38.45 | 39.97 | 0.01 | -1.53 |

1. Sağlama: 39.97 + 0.01 + 0.37 = 40.35 ve 39.97 + 0.01 - 1.53 = 38.45. Dosyanın 28,968 satırının hepsinde bileşen toplamı LMP'ye eşit.
2. Basis: 38.45 - 40.35 = **-\$1.90**.
3. Ayrışma: enerji 0.00, congestion 0.00, kayıp -1.53 - 0.37 = -1.90.
4. Düğümde 100 MW üreten ve hub'da \$42.00 sabitleyen üretici (F ve MW örnek): MWh başına 38.45 + 42.00 - 40.35 = \$40.10. Bu $F+B$'ye eşittir. Saatte \$4,010.00 alır, sabit fiyat \$4,200.00 ederdi. Fark -\$190.00.
5. Düğümden hub'a FTR o saat 0 öder. Fark tamamen kayıptır, hedge çalışmaz.
6. O günün on-peak ortalaması (HE08-HE23, 16 saat): hub \$38.13, düğüm \$37.10. Ortalama congestion farkı 0.000, ortalama kayıp farkı -1.0281. Aynı 100 MW için 16 saatte 100 × 16 × (-1.028125) = **-\$1,645.00**.

**C. MISO, gerçek saat, day-ahead, 2026-10-30 HE18.**

| Konum | LMP | MCC | MLC | MEC (LMP - MCC - MLC) |
|---|---:|---:|---:|---:|
| `INDIANA.HUB` | 77.34 | 6.47 | 1.14 | 69.73 |
| `EAI.WSTMMP.ARR` | 109.48 | 42.40 | -2.65 | 69.73 |

1. MEC iki satırda da 69.73. Enerji sadeleşir. Dosya `EAI.WSTMMP.ARR` satırını da hub olarak işaretler: ARR için kullanılan bir toplam noktadır, tek bir üretici düğümü değildir. Aritmetik her iki satır için aynıdır.
2. Basis: 109.48 - 77.34 = **+\$32.14**.
3. Ayrışma: congestion 42.40 - 6.47 = +35.93, kayıp -2.65 - 1.14 = -3.79. Toplam +32.14.
4. O konumda 100 MW yük, hub'dan \$60.00 alıyor (F ve MW örnek). Hedge'siz maliyet 60.00 + 32.14 = **\$92.14**, saatte \$9,214.00.
5. 100 MW hub'dan düğüme FTR 35.93 öder, saatte \$3,593.00. FTR maliyeti öncesi net **\$56.21**, saatte \$5,621.00. Sağlama: F artı kayıp farkı, 60.00 - 3.79 = 56.21.
6. Hedge fazla kapatır, çünkü kayıp farkı negatiftir. Bu saatte lehtedir. Kayıp farkı pozitif olsaydı yük o kadar öderdi.
7. $P/T$ = \$4.20/MWh olsun (örnek). Net maliyet **\$60.41**, saatte \$6,041.00, içinde \$420.00 FTR maliyeti var.

**D. Eksik hak, eksik fonlama, gerçek zaman (C'nin devamı, örnek).**

| Durum | FTR geliri | FTR maliyeti | Toplam | MWh başına |
|---|---:|---:|---:|---:|
| $Q=100$, $q=60$, $\rho=1$ | \$2,155.80 | \$252.00 | \$7,310.20 | \$73.10 |
| $Q=100$, $q=100$, $\rho=0.95$ | \$3,413.35 | \$420.00 | \$6,220.65 | \$62.21 |

1. Bu saatte miktar açığı, eksik fonlamadan çok daha pahalıya geldi. 40 MW açık kalınca MWh başına maliyet \$60.41'den \$73.10'a çıktı. %5 eksik fonlama ise \$62.21'e çıkardı.
2. Aynı spread ters dönseydi, -35.93 ile 100 MW obligation saatte \$3,593.00 öderdi.
3. Yük gerçek zamanda uzlaşsın. Gerçek zaman congestion farkı 50.00, kayıp farkı -4.00 olsun. Basis +46.00. Maliyet 60.00 + 46.00 - 35.93 + 4.20 = **\$74.27**.
4. Sağlama: 60.00 - 4.00 + (50.00 - 35.93) + 4.20 = 74.27. Açık kalan congestion \$14.07.

**E. $P/T$ gerçek sayıyla (PJM 2026/27, Round 4).** Düğüm fiyatları, \$/MW-yıl, 24 saat: `WESTERN HUB` 119,447.12, `DOM` 221,222.89.

1. Yol fiyatı sink eksi source: 221,222.89 - 119,447.12 = \$101,775.77/MW-yıl.
2. 8,760 saate bölünce **\$11.62/MWh**. Yalnız on-peak ürün 63,753.42 \$/MW-yıl, 4,096 saatte **\$15.56/MWh**.
3. Rakam, piyasanın o yolda bir yıllık congestion farkına verdiği fiyattır. Bu fiyat, hedge'in maliyetidir. Forward fiyatına eklenir.
:::

## Veride nerede görürsün

::: veri
Basis diye yayımlanmış bir alan yok. Aynı saatin iki satırını çekip çıkarırsın.

| Sistem | Rapor | Alan |
|---|---|---|
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `.H.INTERNAL_HUB` ve düğüm satırı | `Locational Marginal Price`, `Energy Component`, `Congestion Component`, `Marginal Loss Component` |
| MISO | `YYYYMMDD_da_expost_lmp.csv`, hub satırı ve düğüm satırı | `Node`, `Type`, `Value` (`LMP`, `MCC`, `MLC`), `HE 1` - `HE 24`. MEC satır olarak yok |
| PJM | Data Miner 2 `da_hrl_lmps`, `pnode_id` bazında | `congestion_price_da`, `marginal_loss_price_da`, `total_lmp_da` |
| SPP | `DA-LMP-SL-YYYYMMDDHHMM.csv` | `BAA`, `Settlement Location`, `LMP`, `MLC`, `MCC`, `MEC` |
| PJM FTR | `2026-2027-annual-auction-round-4-results.xlsx`, sayfa `Obligation Nodal Prices RD 4` | `Node`, `PNODEID`, `Period Type`, 24H, On Peak, Wknd On Peak, Daily Off Peak |
| NYISO | `damlbmp`, `realtime` | `LBMP ($/MWHr)`, `Marginal Cost Losses ($/MWHr)`, `Marginal Cost Congestion ($/MWHr)` |
| ERCOT | NP4-190-CD, DAM Settlement Point Prices | Settlement point başına tek fiyat, bileşen ayrımı yok |
| Forward | ICE ürün listesi, EIA'nın ICE dosyası, Nodal Exchange | Hub ve zone adları |

**Erişim, 2026-12-28.** ISO-NE, MISO ve PJM müzayede dosyaları ile SPP'nin örnek dosyaları açıldı. PJM `api.pjm.com` 403 döndü, alan adları PJM'in API kılavuzundan gelir. ERCOT rapor numarası ERCOT'un api-specs dosyasındandır. NYISO sitesi açılmadı, bu yüzden dosya ve sütun adları gridstatus kodundan gelir (ikincil kaynak).
:::

::: dikkat
**NYISO işaretini kontrol et.** Tarife congestion'ı fiyata diğer ISO'lar gibi ekler (MST §17.1.1). Yayımlanan dosyalar ise ters işaret taşır: NYISO'nun LBMP eğitim sunumu LBMP = Energy + Loss - Congestion yazar (s. 8, 32). EIA'in bölge fiyatı kopyası bunu doğrular. Day-ahead'de congestion, Ocak 2024 ile Haziran 2025 arasında 9,312 saatte bölgeler arasında en az 5 cent ayrıldı ve hepsinde yalnız eksi işaret her bölgeye aynı enerji fiyatını verdi. 2025'in 37,327 beş dakikalık gerçek zaman aralığında da sonuç aynıdır. Yani congestion farkının işaretini çevir. Yeni bir dosyada önce aynı aralıkta iki lokasyonun enerjisini hesapla, doğru işaret ikisinde aynı değeri verir.

**Tek saate bakıp karar verme.** B ve C iki saattir, istatistik değildir. Basis'in dağılımı için kendi düğümünün saatlik serisi gerekir.
:::
