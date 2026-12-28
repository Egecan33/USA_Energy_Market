---
id: teminat-kurallari
track: ftr
title: "Teminat ve müsadere kuralları"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "PJM Open Access Transmission Tariff, Attachment Q"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf"
    section: "§VI.C (FTR credit requirement), §VI.A.2 (virtual credit exposure), damga ER27-34-000; tanımlar: FTR Historical Value, FTR Monthly Credit Requirement Contribution, Nodal Reference Price, Up-to Congestion Reference Price"
    date: "2026-03-10"
  - title: "PJM Settlement, Credit Overview and Supplement to the PJM Credit Risk Management Policy, v3.80"
    url: "https://www.pjm.com/-/media/DotCom/documents/agreements/pjm-credit-overview.pdf"
    section: "s. 22-23 (NRP, UTC referans fiyatı), s. 31-33 (FTR hesabının adımları), s. 39 (UTC örneği)"
    date: "2025-07"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "§5.2.1(b), (c) (FTR forfeiture)"
    date: "2024-06-30"
  - title: "PJM Manual 06: Financial Transmission Rights, Rev. 35"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§8.6 (forfeit tutarının sıfır tabanı)"
    date: "2026-09-24"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "s. 959 ve PDF s. 77 (temerrütler), PDF s. 78-80 ve Table 13-56 (forfeiture, kural tarihçesi)"
    date: "2026 Q2"
  - title: "Monitoring Analytics, Q3 2026 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec13.pdf"
    section: "PDF s. 7 (dokuz aylık temerrüt sayısı, 2026/27'nin ilk dört ayında forfeiture)"
    date: "2026 Q3"
  - title: "Monitoring Analytics, 2018 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2018/2018-som-pjm-sec13.pdf"
    section: "PDF s. 4, 40 (GreenHat temerrüdü)"
    date: "2018"
  - title: "Monitoring Analytics, 2020 State of the Market Report for PJM, Section 13"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2020/2020-som-pjm-sec13.pdf"
    section: "PDF s. 37 (GreenHat birikmiş tutarı)"
    date: "2020"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 13, kredi bölümü"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec13.pdf"
    section: "PDF s. 77 (Historical Simulation IM, %99 güven düzeyi, FERC 2023-09-21)"
    date: "2026 Q2"
  - title: "FERC Order 741, Credit Reforms in Organized Wholesale Electric Markets, 75 FR 65942"
    url: "https://www.govinfo.gov/content/pkg/FR-2010-10-27/html/2010-27129.htm"
    section: "P 70 (FTR piyasalarında teminatsız kredinin kaldırılması), P 116-117 (netleştirme için dört seçenek)"
    date: "2010-10-27"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "nodal_refe_prices_incdec, utc_bid_screening, da_hrl_lmps, rt_hrl_lmps veri setleri ve alanları"
    date: "2026"
  - title: "NYISO Market Services Tariff, Attachment K"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§26.4.2.4 (TCC credit), §26.4.2.6 (virtual credit); damga ER26-3586-000"
    date: "2026-10-21"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 76 (TPE, TPEA, TPES, teminat toplamı)"
    date: "2026-06"
  - title: "MISO Tariff, Attachment L, Credit Policy, 58.0.0"
    url: "https://docs.misoenergy.org/miso12-legalcontent/Attachment_L_-_Credit_Policy.pdf"
    section: "PDF s. 56-59 (Virtual MWh Limit), s. 60-61 (FTR müzayede teminatı), s. 74-75 (virtual maruziyet formülü)"
    date: "2026-05-28"
quiz:
  - q: "PJM. IM $900,000, ARR kredisi $100,000, MTA −$200,000, portföy 1,500,000 MWh, gerçekleşmiş kazanç 0. FTR credit requirement kaç dolardır?"
    choices: ["$600,000", "$800,000", "$1,000,000", "$150,000"]
    answer: 2
    why: "İç terim 900,000 − 100,000 − (−200,000) = $1,000,000. Taban 0.10 × 1,500,000 = $150,000 bağlamaz. MTA negatifse pozisyon değer kaybetmiştir ve eksi işareti gereksinimi artırır. $600,000 işareti ters çevirir, $800,000 MTA'yı atlar, $150,000 ise bağlamayan tabanı alır."
  - q: "PJM. IM $100,000, ARR kredisi $300,000, MTA 0, portföy 1,500,000 MWh, gerçekleşmiş kazanç $100,000. Gereksinim kaç dolardır?"
    choices: ["$0", "$50,000", "$150,000", "$250,000"]
    answer: 1
    why: "IM − ARR − MTA = −$200,000. Taban $150,000 bağlar. Gerçekleşmiş kazanç iç max'ın dışında düşülür: 150,000 − 100,000 = $50,000. Yani 10 sentlik taban mutlak bir alt sınır değildir. Mutlak sınır dıştaki sıfırdır. $150,000 kazancı unutur. $0 tabanı görmezden gelir. $250,000 kazancı düşmek yerine ekler."
  - q: "PJM. Aynı düğümde aynı 10 saat için 40 MW INC ve 40 MW DEC teklif ediyorsun. NRP $25/MWh. Önceki güne ait temizlenmiş işlem yok. Bu tekliflerin virtual credit exposure katkısı nedir?"
    choices: ["$0, çünkü iki yön birbirini götürür", "$10,000", "$20,000", "$5,000"]
    answer: 1
    why: "Teklif terimi toplam almaz, büyük olanı alır: max(40, 40) × 10 × 25 = $10,000. Formül iki yönü ne toplar ne netler. Netleşme ikinci terimdedir: temizlenmiş MW'lar eşitse o terim sıfırdır. $20,000 iki yönü toplar. $0 teklif terimini temizlenmiş terimle karıştırır."
  - q: "PJM. 30 MW FTR. Kısıt limiti 200 MW. Tutucunun net sanal akışı 25 MW. DA yol farkı $15, RT yol farkı $9. Gölge fiyat $50, FTR'ın faktörü 0.40, FTR'ın saatlik maliyeti $12. Saatlik forfeit kaç dolardır?"
    choices: ["$0", "$90", "$450", "$600"]
    answer: 1
    why: "Eşik max(0.1, 20) = 20 MW, 25 MW bunu aşar. 15 > 9, ikinci test de geçer. Atfedilen değer 50 × 0.40 = $20/MWh. Kâr 15 − 12 = $3/MWh. Tavan kârdır: min(20, 3) × 30 = $90. $600 kâr tavanını unutur. $450 FTR maliyetini düşmez. Kural kazancı alır, FTR'a ödenen primi almaz."
  - q: "PJM. Prevailing-flow FTR option, bir ay. Maliyet $15,000. Son üç yılın değerleri, en yeniden eskiye: $10,000, $20,000, $15,000. Bu ayın IM katkısı nedir?"
    choices: ["$1,000", "$1,500", "$2,400", "−$400"]
    answer: 2
    why: "HV = 0.5 × 10,000 + 0.3 × 20,000 + 0.2 × 15,000 = $14,000. Prevailing flow için %10 indirilir: $12,600. Katkı 15,000 − 12,600 = $2,400. $1,000 indirimi atlar. $1,500 ağırlık yerine düz ortalama alır. −$400 yönü ters çevirip %10 artırır. Yakın yıla yarı ağırlık veren yapı, son yılın zayıf değerini gereksinime taşır."
---

ABD'de RTO (bölgesel iletim ve piyasa işletmecisi), katılımcının borcunu alacağından düşer, yani netleştirir. Pozisyon sahibi batarsa zarar öteki üyelere yayılır. Bu yüzden her FTR (Financial Transmission Right, iki nokta arasındaki day-ahead congestion farkını ödeyen hak) ve her virtual (fiziksel varlık olmadan verilen finansal teklif) için önceden teminat veya kredi ister. FERC Order 741 (yürürlük 2010-11-26) FTR piyasalarında teminatsız krediyi kaldırdı. Order, her RTO'dan netleştirmesini iflas itirazına karşı korumasını da istedi ve dört seçenek verdi: merkezi karşı taraf olmak, güvence hakkı almak, eşdeğer bir yol önermek ya da krediyi brüt yükümlülüğe göre belirlemek. Teminat bir maliyet değildir, ama onu taşımanın maliyeti vardır ve pozisyonun boyutunu belirler. Bu ders PJM'in iki teminat formülünü ve üçüncü bir kuralı işler. O kural FTR forfeiture'dır: bir katılımcının kendi virtual'ları kendi FTR'ının değerini şişirirse PJM o kazancı geri alır. Neden önemli olduğunu GreenHat gösterir. Firma 2018-06-21'de \$1.2 milyonluk fatura ve \$2.8 milyonluk teminat çağrısında temerrüde düştü. FTR pozisyonu Mayıs 2021'e uzanıyordu. Birikmiş temerrüt tutarı 2020 sonunda \$179.3 milyona ulaştı ve zarar üyelere yayıldı. Olay yeni FTR kredi kurallarını getirdi.

## Nasıl çalışır

Üç kural üç ayrı zamanda ve üç ayrı biçimde çalışır. Çoğu karışıklık bunları tek şey sanmaktan doğar.

| Kural | Ne zaman işler | Biçimi | Sonucu |
|---|---|---|---|
| FTR credit requirement | Pozisyon taşındığı sürece | Yatırılan teminat, \$ | Teminat yetmezse temerrüt |
| Virtual credit exposure | Piyasa öncesinde | Kredi sınırına karşı tarama, \$ | Kredi yetmezse teklif reddedilir |
| FTR forfeiture | Uzlaştırmada, saat saat | FTR kredisinden indirim, \$ | Para katılımcıya gitmez |

**FTR credit requirement** üç şeyi birleştirir. İlki risk modelidir: geçmiş veriyle hesaplanan bir zarar kuyruğu. İkincisi mark-to-auction'dır: pozisyon son müzayede fiyatlarına göre değer kaybettiyse teminat artar. Üçüncüsü mahsuptur: elindeki ARR (Auction Revenue Right, müzayede gelirinden pay alma hakkı) kredileri ve henüz ödenmemiş kazançlar teminatı azaltır. En altta megavatsaat başına 10 sentlik bir taban durur.

**Virtual credit exposure** kuyruk fiyatıyla çalışır. PJM her düğüm için geçmişteki DA eksi RT farkının büyüklüğünün 97. yüzdeliğini saklar. Teklif ettiğin MWh bu rakamla çarpılır ve kredi sınırına karşı tartılır. Bu bir ücret değil, bir sınırdır. Ödeme çıkmaz. Yalnız kredin yetmezse teklifin reddedilir.

**Forfeiture** mekanik bir testtir. Aynı katılımcının virtual'ları bağlayıcı bir kısıta, FTR'ının değerini artıran yönde belirgin akış yüklediyse ve FTR'ın yolu day-ahead'de real-time'dan daha geniş kapandıysa, o kısıttan gelen kazanç silinir. Amaç, kendi virtual'ınla şişen FTR değerinin cebine girmesini önlemektir.

## Hesap

### 1. FTR credit requirement

::: formul
$$CR^{FTR}=\max\left\{\max\left(IM-ARR-MTA,\ 0.10\times MWh\right)-RG,\ 0\right\}$$

$$IM=IM^{\text{Obl}}+IM^{\text{Opt}},\qquad IM^{\text{Opt}}=\sum\left(\text{cost}-HV\right)$$

$$HV=(0.5\,V_1+0.3\,V_2+0.2\,V_3)\times(1\pm0.10)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $CR^{FTR}$ | RTO'ya yatırılacak teminat | \$ | OATT Att. Q §VI.C |
| $IM$ | Initial margin, başlangıç teminatı | \$ | §VI.C |
| $IM^{\text{Obl}}$ | Obligation'lar için %99 historical simulation VaR. Uzun vadeli pozisyonlarda düz toplam. Planlama yılının kalanındaki (balance of planning period) pozisyonlarda %20 düz toplam ve %80 ağırlıklı karekök toplamı | \$ | §VI.C |
| $IM^{\text{Opt}}$ | Option'lar için maliyet eksi tarihsel değer. Bir ayın option'ları toplanır, negatif çıkan aylar atılır | \$ | §VI.C, Credit Overview s. 32 |
| $ARR$ | Elde tutulan, oranlanmış ARR kredileri | \$ | §VI.C |
| $MTA$ | Mark-to-auction: kalan aylar üzerinden (son temizlenen fiyat − ilk fiyat) × miktar toplamı | \$ | §VI.C |
| $MWh$ | Portföy hacmi, temizlenmiş satışlar düşülmüş. Temizlenmemiş satış teklifleri sayılmaz | MWh | §VI.C |
| $0.10$ | Taban oranı, 10 sent | \$/MWh | §VI.C |
| $RG$ | Henüz ödenmemiş gerçekleşmiş kazanç veya zarar | \$ | §VI.C |
| $HV$ | FTR Historical Value. Karşı akışta (counterflow) %10 artırılır, prevailing flow'da %10 indirilir | \$ | OATT tanımları |
| $V_1,V_2,V_3$ | Yolun son üç yıldaki değeri, en yeni yıl önce | \$ | OATT tanımları |

Güven düzeyinin tarihi var. PJM %97 önerdi, IMM %99 ve üstünü istedi, FERC 2023-09-21'de %99'a karar verdi. $IM^{\text{Obl}}$ burada sayıya dökülmedi. Attachment Q, VaR modelinin senaryo uzunluğunu ve karekök ağırlıklarını basmaz. Örnekte bu terim hazır girdi olarak alınır.

ARR kredileri ay ay düşülür ve bir ay sıfırın altına inmez. Artan kredi yalnız negatif MTA'yı kapatabilir (Credit Overview, s. 32-33). Yukarıdaki formül tarifenin toplamıdır, örnekler de toplamlarla çalışır.

Bu metin Attachment Q'nun 2026-03-10 damgalı halidir (ER27-34-000). Damganın arkasındaki filing okunmadı.

### 2. Virtual credit exposure

::: formul
$$VCE=\sum_{n,h}\max(MWh^{bid}_{n,h},MWh^{off}_{n,h})\,NRP_n+\sum_{n,h}\left\lvert MWh^{bid,clr}_{n,h}-MWh^{off,clr}_{n,h}\right\rvert NRP_n+E^{UTC}$$

$$E^{UTC}=\sum_{u,h}\max\left(0,\ MWh^{bid}_{u,h}\,(b_{u,h}-RP_u)\right)+\sum_{u,h}\max\left(0,\ MWh^{clr}_{u,h}\,(c_{u,h}-RP_u)\right)$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $VCE$ | Virtual credit exposure | \$ | OATT Att. Q §VI.A.2 |
| $MWh^{bid}$, $MWh^{off}$ | Teklif edilen DEC (decrement bid, sanal alış) ve INC (increment offer, sanal satış) | MWh | §VI.A.2 |
| $MWh^{bid,clr}$, $MWh^{off,clr}$ | Temizlenmiş DEC ve INC | MWh | §VI.A.2 |
| $NRP_n$ | Nodal Reference Price: düğümde önceki yılın aynı iki aylık penceresinde saatlik DA eksi RT farkının mutlak değerinin 97. yüzdeliği | \$/MWh | Tanım N, Credit Overview s. 22 |
| $E^{UTC}$ | Up-to Congestion (UTC, kaynak ve varış arası fark üzerine sanal işlem) maruziyeti | \$ | §VI.A.2 |
| $b_{u,h}$ | UTC teklifi, en yüksek fark | \$/MWh | §VI.A.2 |
| $c_{u,h}$ | Temizlenen DA farkı | \$/MWh | §VI.A.2 |
| $RP_u$ | Up-to Congestion Reference Price: son iki tarihsel ay üzerinden ortalanan RT varış eksi kaynak farkının yüzdeliği. Prevailing flow 30., teklifte counterflow 20., temizlenmişte counterflow 5. yüzdelik | \$/MWh | Tanım U |

İlk toplam henüz temizlenmemiş bir sonraki piyasa günü içindir. İkincisi en son temizlenen gün içindir. Tarifede negatif saatin sıfır sayılacağı hükmü temizlenmiş terimin arkasında durur. PJM'in kendi çözümlü örneği (Credit Overview, s. 39) negatif teklif satırlarını da atar, bu yüzden formül tabanı iki terime de koyar. Tarife temizlenmiş INC ve DEC için "difference" der. Mutlak değer bizim okumamızdır.

Bir UTC teklifte şu iki değerin küçüğü negatifse counterflow sayılır: teklif fiyatı ve yolun önceki aydaki ortalama değeri. Tarife bu ortalamayı real-time diye yazar, PJM'in özet belgesi ve veri seti day-ahead kullanır. Temizlendikten sonra yalnız temizlenen day-ahead fiyatına bakılır.

NRP'nin kuyruk mantığı için ölçek: Temmuz-Ağustos penceresi 62 gündür ve 1,488 saatlik değer verir. 97. yüzdelik bunların kabaca 44. en büyüğüdür (Credit Overview, s. 22).

### 3. FTR forfeiture

Tetik, her bağlayıcı kısıt $l$ ve her saat için iki testin birlikte tutmasıdır. Virtual'ların FTR'ın değerini düşürmüş değil artırmış olması da gerekir:

::: formul
$$\left\lvert\sum_{v}q_v\,D_{l,v}\right\rvert>\max(0.1,\ 0.10\,F_l),\qquad S^{DA}_{k,h}>S^{RT}_{k,h}$$

$$\text{Forfeit}_{k,h}=\max\left(0,\ \min\left(\sum_{l\in\text{trig}}\left\lvert\mu_l\,D_{l,k}\right\rvert,\ \ \frac{TA_{k,h}}{q_k}-\frac{P_k}{H_k}\right)\right)\times q_k$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $q_v$ | Tutucunun temizlenmiş virtual'ı, net portföy | MW | OA Sch. 1 §5.2.1(c) |
| $D_{l,v}$ | Virtual'ın kısıt üzerindeki dağıtım faktörü, DA yük ağırlıklı referans baraya göre | birimsiz | §5.2.1(c) |
| $F_l$ | Kısıtın fiziksel limiti | MW | §5.2.1(c) |
| $S^{DA}_{k,h}$, $S^{RT}_{k,h}$ | FTR yolunun DA ve RT farkı | \$/MWh | §5.2.1, okuma |
| $\mu_l$ | Kısıtın DA gölge fiyatı | \$/MWh | §5.2.1(b) |
| $D_{l,k}$ | FTR'ın kısıt üzerindeki faktörü (dfax) | birimsiz | §5.2.1(b) |
| $TA_{k,h}$ | FTR'ın saatlik target allocation'ı | \$ | §5.2.1(b) |
| $q_k$ | FTR miktarı | MW | §5.2.1(b) |
| $P_k$ | FTR için ödenen fiyat | \$/MW | §5.2.1(b) |
| $H_k$ | FTR döneminin saat sayısı | saat | §5.2.1(b) |

Tarife formül basmaz, cümle yazar. Yukarıdaki biçim OA §5.2.1(b), (c) ve Manual 06 §8.6 metinlerinin okunmasıdır. "En az \$0" hükmü M06 §8.6'dadır. Tarife sözcüğü sözcüğüne okunursa limitin üstüne "the greater of 0.1 MW or ten percent" kadar çıkan bir akış ister. Monitör bunu hattın limitinin %10'unu aşan akış olarak uygular, formül de monitörü izler.

Kuralın tarihi hareketlidir:

| Tarih | Olay |
|---|---|
| 2017-01-19 | FERC kuralı onadı (158 FERC ¶ 61,038) |
| 2021-05-20 | FERC \$0.01 testini kaldırdı (175 FERC ¶ 61,137) |
| 2021-05-21 ile 2022-02-01 arası | Yürürlükte kural yoktu |
| 2022-02-01 | Kısıt temelli sürüm yürürlüğe girdi (178 FERC ¶ 61,079) |
| 2023-01-24 | D.C. Circuit, XO Energy v. FERC'te (No. 22-1096) FERC'i onadı |

### Piyasalar nasıl ayrışır

| Piyasa | FTR veya CRR teminatı | Virtual teminatı | Forfeiture |
|---|---|---|---|
| PJM | Attachment Q §VI.C, yukarıdaki formül | §VI.A.2, NRP ve UTC referans fiyatları | OA Sch. 1 §5.2.1 |
| NYISO | TCC için vadeye bağlı formüller, Att. K §26.4.2.4 | Grup bazlı, $VLCR$ ve $VSCR$, §26.4.2.6 | İki tarifede metin aramasıyla bulunmadı |
| MISO | Teklif penceresinden 5 iş günü önce güvence, Att. L | Günlük Virtual MWh Limit × MPD × 2 gün, artı ödenmemiş virtual tutarları, Att. L | Okunan metinlerde otomatik kural bulunmadı |
| ERCOT | TPES ile konumsal CRR riski | TPE ölçüleri içinde | Monitör raporunda bulunmadı. Protokoller okunmadı |
| CAISO | Doğrulanmadı | Doğrulanmadı | Doğrulanmadı |

MISO'nun MPD'si son 12 ayda day-ahead ile real-time fiyat arasındaki farkın 50. yüzdeliğidir ve en az \$12/MWh'dir. Yani MISO gönderdiğin teklifi değil, istediğin limiti teminatlandırır.

NYISO'nun formülü:

::: formul
$$VLCR=\sum VLG_{MWh}\times VLG_{CS},\qquad VSCR=\sum VSG_{MWh}\times VSG_{CS}$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $VLG_{MWh}$, $VSG_{MWh}$ | Virtual load ve virtual supply grubundaki hacim | MWh |
| $VLG_{CS}$ | Load grubu credit support: DA eksi RT farkının 97. yüzdeliği | \$/MWh |
| $VSG_{CS}$ | Supply grubu credit support: aynı farkın 98. yüzdeliği | \$/MWh |

Yüzdeliklerin ağırlığı son yıl için 1/3, son beş yıl için 2/3'tür. Mevsim, gün tipi ve gün saatine göre 33 supply ve 28 load grubu vardır. Yani NYISO düğüm değil grup kullanır ve çok yıllı veriyi harmanlar, PJM ise önceki yılın aynı iki aylık penceresine bakar.

ERCOT'ta teminat Total Potential Exposure (TPE) ile ölçülür. TPEA toptan fiyat oynaklığına, TPES CRR konumsal riskine bağlıdır. Tutulan toplam teminat 2025'te \$6.86 milyar oldu. Monitöre göre son iki yılda TPE'nin açık farkla büyük parçası TPES'ti.

::: dikkat
**MTA'nın işareti.** Formülde eksi ile girer. Pozisyon değer kaybettiyse MTA negatiftir ve teminat artar. Aynı \$150,000 büyüklükte bir hareket, yönüne göre gereksinimi \$300,000 oynatır.

**10 sentlik taban mutlak değildir.** $RG$ iç max'ın dışında düşülür. Yeterli gerçekleşmiş kazanç gereksinimi sıfıra indirebilir.

**Küçük yön exposure eklemez.** Teklif terimi INC ile DEC'in büyüğünü alır. Aynı düğümde küçük tarafı büyütmek, büyüğü geçmedikçe teklif terimini değiştirmez.

**Forfeit üst sınırı kârdır, FTR geliri değildir.** Kural FTR'a ödediğin primi korur. Tetiklendi diye tüm target allocation silinmez.

**Forfeiture net virtual akışına bakar.** Tek bir virtual'a değil, tutucunun net portföyüne bakılır.

**Exposure, zarar tahmini değildir.** Uplift ve idari ücretler bu hesapta yoktur. Virtual'ın gerçek maliyeti ayrı bir konudur.
:::

## Örnek

::: ornek
**1. FTR credit requirement. Örnek, girdiler uydurma, kural PJM Attachment Q.** Obligation IM \$1,200,000. Option IM \$100,000. ARR kredisi \$200,000. MTA −\$150,000. Hacim 2,000,000 MWh. Gerçekleşmiş kazanç \$50,000.

1. $IM=1{,}200{,}000+100{,}000=$ \$1,300,000.
2. İç terim: $1{,}300{,}000-200{,}000-(-150{,}000)=$ \$1,250,000.
3. Taban: $0.10\times2{,}000{,}000=$ \$200,000. Bağlamaz.
4. Gereksinim: $1{,}250{,}000-50{,}000=$ **\$1,200,000**.

MTA +\$150,000 olsaydı iç terim \$950,000, gereksinim **\$900,000** olurdu. Fark \$300,000'dır.

**Taban bağlarsa.** IM \$300,000, ARR \$400,000, MTA +\$50,000. İç terim −\$150,000. Taban \$200,000 devreye girer. \$50,000 kazançla gereksinim **\$150,000** olur. Kazanç \$250,000 olsaydı dıştaki sıfır bağlardı ve gereksinim **\$0** olurdu.

**Taşıma maliyeti.** Örnek %5 yıllık fırsat maliyetiyle \$1,200,000 yılda \$60,000 eder. 2,000,000 MWh'ye bölünce \$0.03/MWh yapar.
:::

::: ornek
**2. Option IM, bir ay. Örnek.** Prevailing-flow option. Maliyet \$20,000. Değerler, en yeniden eskiye: \$18,000, \$22,000, \$26,000.

1. Ağırlıklı değer: $0.5(18{,}000)+0.3(22{,}000)+0.2(26{,}000)=$ \$20,800.
2. Prevailing flow indirimi: $20{,}800\times0.90=$ \$18,720.
3. Katkı: $20{,}000-18{,}720=$ **\$1,280**.

İndirim olmasaydı terim −\$800 olurdu. Yani %10'luk ayar katkının işaretini değiştirir. Negatif terim FTR temizlenene kadar sıfır sayılır. Temizlendikten sonra aynı ayın öteki option'larını mahsup edebilir (OATT, aylık katkı tanımı).
:::

::: ornek
**3. Virtual credit exposure. Örnek.** PJM, tek düğüm, 24 saat. 50 MW INC ve 30 MW DEC teklifi. Önceki gün aynısı temizlenmiş. NRP \$38. UTC 100 MW, teklif \$20, temizlenen fark \$13.50. Yolun geçen ayki ortalaması sıfırın altında, bu yüzden teklif counterflow sayılır ve referans fiyatı (20. yüzdelik) −\$3'tür. Yol pozitif fiyatla temizlendi, bu yüzden temizlenen işlem prevailing flow'dur ve referans fiyatı (30. yüzdelik) +\$1.50'dir.

1. INC ve DEC, teklif: $\max(50,30)\times24\times38=$ \$45,600.
2. INC ve DEC, önceki temizlenen: $\lvert30-50\rvert\times24\times38=$ \$18,240.
3. UTC teklif: $100\times24\times(20-(-3))=$ \$55,200.
4. UTC temizlenen: $100\times24\times(13.50-1.50)=$ \$28,800.
5. Toplam exposure: **\$147,840**.

**Negatif saat.** Temizlenen fark \$1.00 olsaydı dördüncü terim $100\times24\times(1.00-1.50)=$ −\$1,200 çıkardı. Kural bunu sıfıra çeker. Toplam **\$119,040** olur.

**Kredi sınırı.** Örnek kredi \$150,000 ise \$2,160 boşluk kalır. 5 MW daha INC için max 55'e çıkar, $5\times24\times38=$ \$4,560 ekler, toplam \$152,400 olur ve sınırı aşar. 5 MW daha DEC ise max'ı 50'de bırakır ve teklif teriminde \$0 ekler.

**NYISO karşılığı, örnek.** Bir virtual load grubunda 16 saat 200 MW. Bir yıllık 97. yüzdelik \$36, beş yıllık \$45. Credit support $\tfrac13(36)+\tfrac23(45)=$ \$42. $VLCR=200\times16\times42=$ **\$134,400**.
:::

::: ornek
**4. FTR forfeiture. Örnek.** 50 MW FTR. Dönem 720 saat, ödenen \$3,600/MW, yani $3{,}600/720=$ \$5/MWh. Kısıt limiti 100 MW. Tutucunun iki virtual'ı var. INC'i enjeksiyon (artı), DEC'i çekiş (eksi) saydık, tarife bir işaret kuralı basmaz: 40 MW faktör 0.50, −30 MW faktör 0.20. Net akışın FTR'ın değerini artırdığı varsayılır.

1. Net akış: $40(0.50)+(-30)(0.20)=$ 14 MW.
2. Eşik: $\max(0.1,\ 10)=$ 10 MW. 14 > 10, ilk test geçer.
3. Yol farkı: DA \$22, RT \$6. 22 > 6, ikinci test geçer.
4. Atfedilen değer: gölge fiyat \$80, FTR faktörü 0.25, $80\times0.25=$ \$20/MWh.
5. Kâr: $22-5=$ \$17/MWh.
6. Forfeit: $\min(20,17)\times50=$ **\$850** o saat için.

Saatin hesabı: target \$1,100, forfeit \$850, kalan kredi \$250. Bu tam olarak \$250'lik saatlik FTR maliyetidir. Yani kâr tavanı bağlayınca FTR bu saatte sıfır kâr yazar.

| Değişiklik | Sonuç | Forfeit |
|---|---|---:|
| Gölge fiyat \$40 | Atfedilen \$10, tavan bağlamaz | \$500 |
| Saatlik maliyet \$25 | Kâr −\$3, sıfır tabanı | \$0 |
| Net akış 9 MW | İlk test geçmez | \$0 |
| Net akış tam 10 MW | Eşik aşılmadı | \$0 |
| RT yol farkı \$25 | İkinci test geçmez | \$0 |

Monitörün kendi örneği: \$5.00 ödenmiş, congestion \$7.00, forfeiture \$2.00.
:::

## Veride nerede görürsün

::: veri
**Katılımcı teminatı.** Yayımlanmaz. Ne FTR credit requirement ne virtual exposure katılımcı bazında açıktır. Kamuya çıkan toplu göstergeler:

| Sistem | Rapor | Alan |
|---|---|---|
| PJM IMM | Q2 2026 State of the Market §13, s. 959 | 2026'nın ilk altı ayında iki teminat ve dört ödeme temerrüdü. Q3 raporu dokuz ay için aynı sayıları verir |
| PJM IMM | Aynı rapor, Table 13-56 | 2025/26 forfeiture toplamı \$6,687,074, %67.2 artış, finansal katılımcı payı %86.4 |
| PJM IMM | Q3 2026 State of the Market §13, PDF s. 7 | 2026/27'nin ilk dört ayında forfeiture \$2,548,468, %94.2 artış |
| ERCOT IMM | 2025 State of the Market, PDF s. 76 | Tutulan teminat \$6.86 milyar |

**Girdiler.** MTA için temizlenen fiyatlar PJM FTR sayfasındaki `2026-2027-annual-auction-round-{1..4}-results.xlsx` dosyalarındadır. Sayfalar sonuçlar, bağlayıcı kısıtlar, obligation nodal fiyatları ve option path fiyatlarıdır. Sonuç sayfası `Participant` sütunu taşır. Yani hangi yolu kimin tuttuğunu görürsün, teminatını göremezsin.

**Referans fiyatlar yayımlanır.** NRP, Data Miner 2'nin `nodal_refe_prices_incdec` setindedir (`pnode_name`, `pnode_price`, yürürlük tarihleri). UTC referans fiyatları `utc_bid_screening` setindedir (`percentile_30th_rt_path_value`, `percentile_20th_rt_path_value`, `percentile_5th_rt_path_value`, `avg_da_path_value`). Kendin üretmek istersen `da_hrl_lmps` ve `rt_hrl_lmps` ile başla.
:::
