---
id: kayip-firsat
track: uzlasma
title: "Kayıp fırsat maliyeti kredisi"
minutes: 15
status: taslak
as_of: 2026-11-01
updated: 2026-11-04
labs: [fast-start]
sources:
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 104, yürürlük 2026-03-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§5.2.6 (LOC), §5.2.9, PDF s. 60-61 (Dispatch Differential LOC), §5.3.2.3, PDF s. 64-65 (üretici sapması), §4.2 (regülasyon LOC), §6 (Synchronized Reserve LOC)"
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 137, yürürlük 2026-07-28"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.1 (pricing run), §2.7.1 (composite offer)"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§2.2 (Integer Relaxation, yürürlük 2022-05-01), §2.2A (fast-start, ER19-2722-005)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec4.pdf"
    section: "PDF s. 2 (2025 uplift kalemleri)"
  - title: "Monitoring Analytics, Q2 2026 State of the Market Report for PJM, Section 4"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec4.pdf"
    section: "Table 4-13, PDF s. 16 (oranlar); Table 4-14, s. 369 (kim hangi oranı öder)"
  - title: "PJM Manual 29: Billing"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "Operating Reserve fatura satırları"
  - title: "NYISO Market Services Tariff, Attachment J, yürürlük 2025-10-31, ER26-1265-000"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§25.1-25.3 (DAMAP), §4.1.3.3 (Resource-Specific Uplift Report). §25.4-25.5 okunmadı"
  - title: "Potomac Economics, 2025 NYISO State of the Market Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "Figure A-93 (uplift kategorileri)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r26"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.2"
  - title: "MISO MS-OP-029 r59, yürürlük 2026-07-01, BPM-005 r29 paketi"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.16.3, PDF s. 322 (RT_PV_MWP)"
  - title: "ISO-NE Market Rule 1, Appendix F, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_3/mr1_append_f.pdf"
    section: "§III.F.3.1.2, §III.F.4"
  - title: "ISO-NE Market Rule 1, Section III, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.7A(b) (reserve opportunity cost)"
  - title: "SPP Integrated Marketplace Protocols 120a, 2026-10-16"
    url: "https://www.spp.org/Documents/78066/Integrated%20Marketplace%20Protocols%20120a.zip"
    section: "§8.2.2.9"
  - title: "PJM Data Miner API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "prelim_or_rates, uplift_credits_by_zone, uplift_charges_by_zone, gen_specific_uplift_credit"
quiz:
  - q: "Ünite teklifi düz 28 dolar/MWh, EcoMax 150 MW. Set point 120 MW, metre de 120 MW. LMP 58 dolar. Bir 5 dakikalık aralıkta DDLOC kaç dolar olur?"
    choices: ["75", "900", "3,600", "4,500"]
    answer: 0
    why: "Desired MW 150'dir, çünkü 58 dolar teklifin üstündedir. Saatlik eşdeğer (150 - 120) × (58 - 28) = 900 eder. Aralık tutarı 900 / 12 = 75 dolardır. 900 şıkkı 12'ye bölmeyi unutur. 3,600 şıkkı RAC disp'in, 4,500 şıkkı RAC price'ın kendisidir. Kredi ikisinin farkıdır, çünkü ünite 120 MW'ın marjını zaten enerji gelirinden alır."
  - q: "Dispatch run LMP 30 dolar, pricing run LMP 65 dolar. Ünite A teklifi düz 30 dolar, Desired MW 200, set point ve metre 170 MW. Biri RAC disp için dispatch LMP'sini kullanırsa ne olur?"
    choices: ["Doğrusu budur, DDLOC 7,000 dolar olur", "DDLOC 7,000 dolar çıkar, oysa doğru tutar saatlik eşdeğerde 1,050 dolardır", "DDLOC değişmez, 1,050 dolar kalır", "DDLOC sıfır olur, çünkü dispatch LMP teklife eşittir"]
    answer: 1
    why: "Dispatch Run RAC adı fiyatı değil MW'ı anlatır. İki RAC da aynı uzlaşan LMP ile, yani 65 dolarla hesaplanır. RAC price 200 × 35 = 7,000, RAC disp 170 × 35 = 5,950, fark 1,050. Dispatch LMP'si kullanılırsa RAC disp 170 × 0 = 0 çıkar ve kredi ünitenin zaten aldığı 5,950 doları ikinci kez öder."
  - q: "Teklif düz 20 dolar, EcoMax 120 MW, LMP 60 dolar, set point 100 MW. Ünite 95 MW üretir. Saatlik eşdeğer DDLOC kaç dolar olur?"
    choices: ["800", "1,000", "700", "4,100"]
    answer: 2
    why: "RAC price 120 × 40 = 4,800. RAC disp gelirde büyük MW'ı, maliyette küçük MW'ı alır: 100 × 60 - 95 × 20 = 4,100. DDLOC 700 olur. Talimata tam uysaydı 800 alırdı. 1,000 şıkkı metreyi iki tarafta da kullanır ve eksik üretimi ödüllendirir. 4,100 RAC disp'in kendisidir, kredi değildir."
  - q: "Basamaklı teklif: 0-100 MW 25 dolar, 100-140 MW 45 dolar, 140-160 MW 70 dolar. LMP 60 dolar, set point ve metre 110 MW. Saatlik eşdeğer DDLOC kaç dolar olur?"
    choices: ["1,050", "750", "450", "1,750"]
    answer: 2
    why: "Desired MW 140'tır, çünkü 70 dolarlık dilim LMP'nin üstündedir. Fark yalnız 110-140 MW bandında oluşur: 30 × (60 - 45) = 450. Uzun yoldan RAC price 4,100, RAC disp 3,650, fark 450. 1,050 ilk dilimin 25 dolarını banda uygular. 750 bandı EcoMax'a, yani 160 MW'a uzatır. Oysa ünite 60 dolarda 70 dolarlık dilimi üretmek istemez."
  - q: "NYISO'da bir saatin 6 aralığında CDMAP +30 dolar, 6 aralığında -10 dolardır. O saatin DMAP'ı kaç dolar olur? PJM'in aralık başına sıfır tabanı uygulansaydı tutar ne olurdu?"
    choices: ["DMAP 120, aralık tabanıyla 180", "DMAP 180, aralık tabanıyla 120", "İkisi de 120", "DMAP 240, aralık tabanıyla 180"]
    answer: 0
    why: "NYISO önce saat içinde toplar, sıfır tabanını sonra uygular: max(0, 6 × 30 - 6 × 10) = 120. Negatif aralıklar pozitifleri yer. Aralık başına taban negatifleri siler: 6 × 30 = 180. Fark 60 dolar, yalnız netleme penceresinden gelir."
---

Lost opportunity cost (LOC, kayıp fırsat maliyeti), bir ünitenin LMP'de üretmek isteyeceği MW ile operatörün ona verdiği MW arasında kaçan marjdır. LOC kredisi bu marjı üniteye öder. Make-whole zararı kapatır, LOC kazanılmamış kârı kapatır. Bu yüzden ünite o saat kârda olsa bile kredi alabilir. Kredi olmasa LMP "daha çok üret" derken set point "dur" der ve ünitenin talimata uymak için parasal sebebi kalmaz. Bu ders hesabı PJM üzerinden kurar, çünkü formülü tam yazılı okunan piyasa odur. PJM'de 2025'te LOC \$43.0 milyon, Dispatch Differential LOC (DDLOC) \$2.1 milyon tuttu. Toplam energy uplift \$764.8 milyondu. Pay küçüktür, ama fatura sapma yapana yazılır: LOC oranı 2026 ilk yarısında ortalama \$0.875/MWh, en çok \$31.756/MWh oldu. Virtual trader için bu doğrudan maliyettir.

## Nasıl çalışır

### İki sinyal çatışır

Bir ünitenin kârlı çıkışı teklif eğrisinden okunur: LMP'nin teklifin üstünde kaldığı son MW. PJM buna Desired MW der. Set point ise SCED'den (security-constrained economic dispatch) gelir. Fiyat ve MW aynı çözümden çıkarsa ikisi örtüşür. İki durumda ayrışırlar.

- **Operatör üniteyi aşağı çeker.** PJM'in talimatıyla kısılan ünite LMP'de daha çok üretmek ister ama üretemez. Bunun kredisi genel LOC'tur (M28 §5.2.6).
- **Fiyat ile MW farklı çalıştırmadan gelir.** Fast-start pricing'de MW dispatch run'dan, fiyat pricing run'dan gelir. Mekanizma [pricing run dersinde](#ders-pricing-run) anlatılır. PJM kuralı 2021-09-01'de başladı (ER19-2722-005). Pricing run fiyatı yükseltir ama set point'i değiştirmez. Ucuz ünite yeni fiyatta daha çok ister, dispatch onu tutar. Bunun kredisi DDLOC'tur (M28 §5.2.9).

PJM ikinci kredinin sebebini şöyle yazar: kredi, aşağı dağıtılan kaynakların "continue to follow PJM's dispatch instructions" için vardır. Yani kredi fiyat kuralının yan ürünüdür.

### Kredinin işi: kayıtsız bırakmak

Kredi kâr garantisi değildir. Eşitleme aracıdır. Talimata uyan ünitenin marjı artı kredi, ünitenin LMP'de kendi seçeceği çıkıştaki marjına eşit olur. Hesaba gerçek maliyet değil, teklif eğrisi (final offer) girer.

| | Make-whole | LOC kredisi |
|---|---|---|
| Neyi kapatır | Teklif maliyeti eksi gelir, yani zarar | Kaçan marj |
| Referans | Dağıtılan MW'taki toplam maliyet | Desired MW'taki marj |
| Tipik alıcı | Fiyatın ödemediği blok ünite | Fiyatın altında tutulan ucuz ünite |
| Ayrıntı | [Uplift dersi](#ders-uplift-mantigi) | Bu ders |

Aynı saatte ikisi birlikte doğabilir. Fast-start pricing make-whole'u küçültür, DDLOC'u büyütür. Örnekte fiyat convex hull fiyatına denk gelir ve toplam duality gap'e eşit olur.

### Kim alır, kim öder

- **DDLOC alan.** "Only pool-scheduled or dispatchable self-scheduled resources that are dispatched for energy only by PJM" (M28 §5.2.9). Pool-scheduled, programını PJM'in yaptığı ünitedir.
- **DDLOC ödeyen.** Real-time yük artı export. Piyasa izleyicisinin (IMM, Independent Market Monitor) Table 4-14'ü bu oranın ödeyenlerini listelemez, bilgi Manual 28 okumasından gelir.
- **LOC ödeyen.** Balancing sapması (deviation) yapanlar. Virtual satış teklifi olan INC'ler LOC oranını öder: "The INCs are responsible for paying the RTO deviation rate, the regional deviation rate, the LOC rate, and the canceled resources rate". UTC'ler (up-to congestion) LOC ve canceled resources oranlarını ödemez (Table 4-14).

### Yedek ve regülasyon

Aynı kayıp yan hizmette de doğar. Ünite yedek ya da regülasyon tutmak için enerjiden kısılınca marj kaçar. Co-optimization bu marjı fiyata koyar. MISO bunu açıkça söyler: maliyet fiyattan geri alındığı için "the separate calculation of Opportunity Costs is unnecessary" (BPM-002 §5.2). Bu cümle marjinal ünite içindir. ISO-NE reserve opportunity cost'u LMP eksi yeniden dağıtılan kaynağın teklifi olarak tanımlar (III.2.7A(b)). PJM fiyatın üstüne ayrıca LOC kredisi de öder. Detay [regülasyon dersinde](#ders-regulasyon-pjm).

## Hesap

PJM iki krediyi her 5 dakikalık aralık için ayrı hesaplar.

::: formul
Genel LOC, ünite $u$, aralık $i$:

$$\text{LOC}_{u,i}=\max\Big(\frac{\text{LOC Dev}_{u,i}\times LMP_{u,i}-\text{Total LOC Offer}_{u,i}}{12},\ 0\Big)$$

Dispatch Differential LOC, saatlik eşdeğer:

$$RAC^{price}=Q^{exp}\times LMP-\int_{0}^{Q^{exp}}c(q)\,dq$$

$$RAC^{disp}=\max\big(Q^{disp}LMP,\ Q^{meter}LMP\big)-\min\Big(\int_{0}^{Q^{disp}}c(q)\,dq,\ \int_{0}^{Q^{meter}}c(q)\,dq\Big)$$

$$DDLOC=\max\big(RAC^{price}-RAC^{disp},\ 0\big),\qquad DDLOC^{aralık}=\frac{DDLOC}{12}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $\text{LOC Dev}$ | Final offer'a göre Desired MW eksi gerçek MW | MW | M28 §5.2.6 |
| $LMP_{u,i}$ | Ünitenin barasındaki real-time LMP | \$/MWh | Aynı |
| $\text{Total LOC Offer}$ | LOC Dev MW'ının teklif maliyeti | \$/saat | Aynı |
| 12 | Saatteki 5 dakikalık aralık sayısı | | Aynı |
| $Q^{exp}$ | Expected MW: LMP'de final offer'a göre Desired MW | MW | M28 §5.2.9 |
| $Q^{disp}$ | SCED set point | MW | Aynı |
| $Q^{meter}$ | 5 dakikalık revenue meter MW | MW | Aynı |
| $c(q)$ | Final offer eğrisi | \$/MWh | Aynı |
| $RAC$ | Revenue above cost, maliyet üstü gelir | \$ | Aynı |

Üç ayrıntı sonucu değiştirir.

1. **$RAC^{disp}$'teki LMP uzlaşan fiyattır.** Dispatch sözcüğü MW'ı anlatır, fiyatı değil.
2. **max ve min bilerek ters yöndedir.** Gelirde büyük MW, maliyette küçük MW alınır. Böylece $RAC^{disp}$ ünitenin gerçek marjından büyük ya da ona eşit çıkar. Set point'ten her iki yöndeki kayma krediyi düşürür.
3. **Taban aralık başınadır.** M28 formülü her 5 dakikalık aralık içindir, yani $\max(\cdot,0)$ her aralıkta ayrı uygulanır. Negatif bir aralık başka aralığın kredisini yemez.

Metre set point'e eşitse ve $Q^{disp}\le Q^{exp}$ ise formül sadeleşir. Bu özdeşlik Manual 28'de yazmaz, yukarıdaki iki RAC'tan türetildi.

::: formul
$$DDLOC=\int_{Q^{disp}}^{Q^{exp}}\big(LMP-c(q)\big)\,dq$$
:::

Yani kredi, set point ile Desired MW arasındaki bandın marjıdır. Tüm MW'ın değil, yalnız bu bandın.

### Fatura tarafı

LOC sapma tarafına yazıldığı için oran şöyle kurulur.

::: formul
$$\text{Rate}^{dev}_{r,d}=\frac{\text{Credits}^{dev}_{r,d}}{\sum_{p}\text{Dev}_{p,r,d}},\qquad \text{Charge}^{dev}_{p,r,d}=\text{Rate}^{dev}_{r,d}\times\text{Dev}_{p,r,d}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $r$, $d$, $p$ | Bölge, gün, katılımcı | | M28 §5.3.1-5.3.2.5 |
| $\text{Credits}^{dev}$ | Sapmaya yazılan krediler | \$ | Aynı |
| $\text{Dev}$ | Katılımcının sapması, konuma göre netlenir | MWh | Aynı |

Üretici sapmasının kendi kapıları vardır. Dağıtılabilir ünite ancak "% off dispatch" yüzde 10'u geçerse talimat dışı sayılır. Saatlik sapma 5 MWh'in altındaysa tahsise girmez (M28 §5.3.2.3).

### Aynı kalıp, yan hizmet

::: formul
Synchronized reserve (M28 §6):

$$\text{SR LOC Credit}=\max(\text{SR Cost}-\text{SR Credit},\ 0)$$

Regülasyon, aralık $t$ (M28 §4.2):

$$C^{LOC}_{r,t}=\max\Big(\frac{Offer+OC^{intra}+OC^{shoulder}}{12}-\big(C^{cap}_{r,t}+C^{mile}_{r,t}\big),\ 0\Big)$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $Offer$ | Regülasyon teklif maliyeti | \$/saat |
| $OC^{intra}$, $OC^{shoulder}$ | M28'in iki fırsat maliyeti terimi, burada ayrıştırılmadı | \$/saat |
| $C^{cap}$, $C^{mile}$ | Capability ve mileage kredileri | \$, 5 dakika |

Regülasyon tarafında kural yenidir. 2025-10-01'de başlayan Phase 1'den beri LOC, Tracking Ramp-Limited Desired MW'ı izler. Phase 2 2026-12-01'de yürürlüğe girdi (M11 Rev. 138, M28 Rev. 105) ve regülasyonu RegUp ile RegDn'e böldü: LOC her ürün için ayrı fiyatlanır, uzlaştırma ise ikisi için tek LOC credit hesaplar. Kaynak tek ürün taşıyorsa ve interval performance score yüzde 25'in altındaysa kredi de LOC de sıfırdır. İki üründe LOC testi MW ağırlıklı ortalama skora bakar.

### ABD piyasaları nasıl ayrışır

| Piyasa | Kalem | Hesap | Netleme penceresi | Ödeyen | Kaynak |
|---|---|---|---|---|---|
| PJM | LOC | Yukarıdaki formül | 5 dakika | Sapma | M28 §5.2.6 |
| PJM | DDLOC | RAC farkı | 5 dakika | Real-time yük + export | M28 §5.2.9 |
| NYISO | DAMAP | Day-ahead marjına göre, aşağıda | Saat | Okunmadı | MST Att. J §25.1-25.3 |
| MISO | Marjinal ünitede kalem yok, fırsat maliyeti fiyatın içinde | | | Fiyat | BPM-002 §5.2 |
| MISO | Price Volatility Make-Whole (`RT_PV_MWP`) içindeki DA_MAP | Performans çarpanıyla ölçeklenir | Saat | `MISO_PV_MWP_UPLIFT`, Revenue Neutrality Uplift içinde | MS-OP-029 D.16.3 |
| ISO-NE | Real-Time Dispatch LOC, rapid response pricing opportunity cost | Formül okunmadı | | Real-Time Load Obligation | App. F §III.F.3.1.2 |
| SPP | Make-whole payments | Formül türetilmedi | | | Protocols 120a §8.2.2.9 |
| ERCOT, CAISO | Okunmadı | | | | |

NYISO'nun kalemi farklı bir soruyu sorar. PJM genel LOC'u LMP'deki kârlı çıkışa bakar. NYISO'nun Day-Ahead Margin Assurance Payment'ı (DAMAP) day-ahead'de satılmış pozisyonun marjını korur. Ünite real-time'da aşağı çekilince bu marj kaybolmasın diye vardır.

::: formul
Enjeksiyon programlı ünite, saat $h$:

$$DMAP_h=\max\Big(0,\ \sum_{i\in h}CDMAP_i\Big),\qquad CDMAP_i=CDMAP^{en}_i+\sum_pCDMAP^{res}_{ip}+CDMAP^{reg}_i$$

Enerji parçası, $RTS_i<DAS$ iken:

$$CDMAP^{en}_i=\Big[(DAS-LL_i)\,RTP_i-\int_{LL_i}^{DAS}DAB\,dq\Big]\frac{S_i}{3600}$$

$RTS_i\ge DAS$ iken:

$$CDMAP^{en}_i=\min\Big\{\Big[(DAS-UL_i)\,RTP_i+\int_{DAS}^{UL_i}RTB\,dq\Big]\frac{S_i}{3600},\ 0\Big\}$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $DAS$, $RTS_i$ | Day-ahead ve real-time program | MW |
| $RTP_i$ | Real-time fiyat | \$/MWh |
| $DAB$, $RTB$ | Day-ahead ve real-time teklif eğrisi | \$/MWh |
| $S_i$ | Aralık süresi | saniye |
| $UL_i$ | $\min(RTS_i,\max(AE_i,EOP_i))$ | MW |
| $LL_i$ | $RTS_i<EOP_i$ iken $\max(\min(\max(RTS_i,\min(AE_i,EOP_i)),DAS),0)$, değilse $\max(\min(RTS_i,\max(AE_i,EOP_i),DAS),0)$ | MW |
| $EOP_i$, $AE_i$ | Economic Operating Point, gerçek enerji terimi | MW |

Kaynak MST Att. J §25.1-25.3'tür. Tarifenin metin katmanı integral işaretlerini bozuk verir, integral biçimi bu okumaya dayanır. $CDMAP$ negatif olabilir ve saat içinde pozitifleri yer. PJM'in aralık tabanından fark budur. §25.4 ve §25.5 ödemeyi sınırlar ve okunmadı.

::: dikkat
**LOC ile DDLOC iki ayrı kalemdir.** Biri operatörün kısmasını, öteki pricing run ile dispatch run ayrışmasını öder. 2025'te PJM'de LOC, DDLOC'un 20.5 katıydı. LOC toplamını fast-start'a yazma.

**Pricing run MW'ı ile Desired MW aynı şey değildir.** $Q^{exp}$ final offer ve LMP'den okunur. A ve C örneklerinde iki sayı çakışır, çünkü teklifler düzdür.

**Desired MW'ı EcoMax sanma.** Basamaklı teklifte fiyatı LMP'nin üstünde kalan dilim banda girmez. Band, teklifin LMP'yi aştığı yerde biter.
:::

## Örnek

::: ornek
**Sayıların türü.** A'dan G'ye kadar bütün sayılar örnektir, piyasa verisi değildir. H bölümü gerçek ve tarihlidir. Hesaplar Python ile çalıştırıldı, LP'ler HiGHS ile çözüldü.

**A. DDLOC, bir saat (örnek).** Yük 220 MW. A online, \$30, 0-200 MW. F fast-start, \$50, EcoMin 50, EcoMax 100, no-load \$500/saat, start-up \$1,000, minimum çalışma 1 saat.

1. **Dağıtım.** A 200 MW'la yetmez, F açılır. F 50 MW'ın altına inemez. Set point: A 170, F 50. Maliyet \$9,100.
2. **Dispatch fiyatı.** F EcoMin'de sabit, hareket eden A. **LMP \$30**.
3. **Composite offer.** 50 + 1,000 / (100 × 1) + 500 / 100 = **\$65**.
4. **Pricing run.** F 0-100 MW esnek. A 200, F 20. **LMP \$65**. Uzlaşan fiyat budur.
5. **Desired MW.** \$65, A'nın \$30'luk teklifinin üstündedir. $Q^{exp}$ = 200.
6. **$RAC^{price}$.** 200 × 65 - 200 × 30 = **\$7,000**.
7. **$RAC^{disp}$.** 170 × 65 - 170 × 30 = **\$5,950**.
8. **DDLOC.** 7,000 - 5,950 = **\$1,050** saatlik eşdeğer, aralık başına 1,050 / 12 = **\$87.50**.
9. **Sağlama.** A'nın marjı 5,950, kredi 1,050, toplam 7,000. Bu, A'nın 200 MW'ta \$65'ten alacağı marjdır: 200 × 35 = 7,000.
10. **F'nin make-whole'u.** Maliyet 4,000, gelir 50 × 65 = 3,250. Make-whole **\$750**.

| Fiyat | Yük öder | Make-whole | DDLOC | Toplam uplift |
|---|---:|---:|---:|---:|
| \$30, dispatch | 6,600 | 2,500 | 0 | 2,500 |
| \$65, pricing | 14,300 | 750 | 1,050 | **1,800** |

\$1,800, duality gap'e eşittir: 9,100 - 7,300. LMP \$30 kalsaydı DDLOC sıfırdı, çünkü fiyat A'nın teklifindedir.

**B. Yük değişince (örnek).** Aynı üniteler, F açık.

| Durum | LMP | A set point | DDLOC |
|---|---:|---:|---:|
| 220 MW, ikinci saat, start-up terimi düştü | 55 | 170 | 750 |
| 220 MW, birinci saat | 65 | 170 | 1,050 |
| 230 MW | 65 | 180 | 700 |
| 250 MW | 65 | 200 | 0 |
| 270 MW | 65 | 200 | 0 |

DDLOC iki şeye bağlıdır: fiyatın teklifi ne kadar geçtiği ve A'nın ne kadar geride tutulduğu.

**C. Üç ünite (örnek).** Yük 112 MW. A \$20, 0-60 MW. B \$35, 0-40 MW. C fast-start, \$50, EcoMin 20, EcoMax 50, no-load \$200, start-up \$1,000.

1. Set point: A 60, B 32, C 20. Dispatch LMP \$35, C'nin make-whole'u \$1,500.
2. Composite 50 + 1,000 / 50 + 200 / 50 = **\$74**. Pricing: A 60, B 40, C 12. **LMP \$74**.
3. B için $RAC^{price}$ = 40 × 39 = 1,560, $RAC^{disp}$ = 32 × 39 = 1,248. DDLOC **\$312**.
4. C'nin make-whole'u 2,200 - 1,480 = **\$720**. Uplift toplamı **\$1,032**.

**D. Basamaklı teklif (örnek).** A bölümündeki ünite düz değil basamaklı teklif versin: 0-150 MW \$30, 150-200 MW \$50. LMP \$65, set point ve metre 170.

1. Desired MW 200. $\int_0^{200}c\,dq$ = 150 × 30 + 50 × 50 = 7,000. $RAC^{price}$ = 13,000 - 7,000 = **\$6,000**.
2. $\int_0^{170}c\,dq$ = 150 × 30 + 20 × 50 = 5,500. $RAC^{disp}$ = 11,050 - 5,500 = **\$5,550**.
3. DDLOC 6,000 - 5,550 = **\$450**, aralık başına \$37.50.
4. Sağlama, integral yoluyla: (200 - 170) × (65 - 50) = **\$450**.

Bandın teklifi \$50'dir, ilk dilimin \$30'u değil. \$30 kullanılırsa kredi \$600 fazla çıkar.

**E. Metre set point'ten kayarsa (örnek).** A bölümündeki A: LMP \$65, set point 170, $Q^{exp}$ 200, teklif \$30. Metreyi değiştiriyoruz.

| Metre, MW | Set point'ten kayma | $RAC^{disp}$ | DDLOC | Gerçek marj | Marj + DDLOC |
|---:|---:|---:|---:|---:|---:|
| 160 | %5.9 | 6,250 | 750 | 5,600 | 6,350 |
| 165 | %2.9 | 6,100 | 900 | 5,775 | 6,675 |
| **170** | **0** | **5,950** | **1,050** | **5,950** | **7,000** |
| 175 | %2.9 | 6,275 | 725 | 6,125 | 6,850 |
| 185 | %8.8 | 6,925 | 75 | 6,475 | 6,550 |
| 200 | %17.6 | 7,900 | 0 | 7,000 | 7,000 |

165 MW satırı: gelir 170 × 65 = 11,050, maliyet 165 × 30 = 4,950, fark 6,100. 175 MW satırı: gelir 175 × 65 = 11,375, maliyet 170 × 30 = 5,100, fark 6,275.

Son sütun formülün tasarımını gösterir. Talimata uymak \$7,000 verir. Kısmi kayma her iki yönde kaybettirir. Yalnız tam Desired MW'a kaçmak aynı \$7,000'e ulaşır, ama yüzde 17.6 kayma yüzde 10 kapısını geçer ve o MWh'ler uplift tahsisine girer. Bu tablo M28 formülünden türetildi, PJM'in yayımladığı bir örnek değildir.

**F. Genel LOC ve fatura (örnek).** PJM bir üniteyi 40 MW kısıyor. LMP \$62, teklif \$45.

1. Saatlik oran 40 × 62 - 40 × 45 = \$680.
2. Aralık başına 680 / 12 = **\$56.67**. Bir saatte **\$680.00**.
3. LMP \$45'e inerse kredi sıfırdır. Kaçan marj kalmaz.
4. Bu kredi günün 30 MWh sapmasına yazılsın: iki load-serving entity 14 ve 6, bir INC 6, talimat dışı üretici 4. Oran 680 / 30 = **\$22.67/MWh**. Ödemeler \$317.33, \$136.00, \$136.00, \$90.67.
5. A bölümündeki \$1,050 DDLOC ise 220 MWh yüke yazılır: **\$4.77/MWh**.

Bu oranlar oyuncak hacimden gelir. Gerçek oranlar H bölümündedir.

**G. Aralık tabanı ile saat netlemesi (örnek).** NYISO, düz teklifler. Day-ahead 100 MW, \$40. Dokuz aralıkta program 70 MW, RTP \$60: (30 × 60 - 30 × 40) / 12 = **+\$50.00**. Üç aralıkta program 130 MW, RTP \$50, real-time teklif \$45: min(-30 × 50 + 30 × 45, 0) / 12 = **-\$12.50**.

Saat toplamı 450 - 37.50 = **\$412.50**. Aralık başına taban uygulansaydı \$450.00 olurdu. Fark \$37.50, yalnız pencereden gelir.

MISO'da aynı iş performans çarpanından geçer. DA_MAP -\$400, MISO işaretinde ödemedir. İki çarpan da 1 ise ödeme \$400, `PERF_FCT` 0.75 ise \$300.

PJM regülasyon örneği: 109.125 MW buhar ünitesi, teklif \$1,663.06/saat, fırsat maliyeti \$3,830.29/saat. Aralık başına (1,663.06 + 3,830.29) / 12 = \$457.78. Clearing kredisi \$535.46. LOC kredisi **\$0**, çünkü uniform fiyat bu maliyeti zaten karşılar.

**H. Gerçek sayılar, PJM.**

| Kalem | Değer | Kaynak |
|---|---:|---|
| LOC, 2025 | \$43.0 milyon, uplift'in %5.62'si | IMM 2025 §4 |
| DDLOC, 2025 | \$2.1 milyon, uplift'in %0.27'si | Aynı |
| LOC oranı, 2025 ilk yarı ortalama | \$0.114/MWh | IMM Q2 2026 Table 4-13 |
| LOC oranı, 2026 ilk yarı ortalama | \$0.875/MWh, 7.68 kat | Aynı |
| LOC oranı, 2026 ilk yarı en çok | \$31.756/MWh | Aynı |
| DDLOC oranı, 2026 ilk yarı | ortalama \$0.002, en çok \$0.064/MWh | Aynı |

Doğu bölgesinde 50 MWh INC, 2026 ilk yarı ortalamalarıyla: oran 1.288 + 0.958 + 0.875 = **\$3.121/MWh**, tutar **\$156.05**. LOC payı \$43.75, yani yüzde 28.0. LOC oranının en yüksek gününde yalnız bu kalem 50 × 31.756 = **\$1,587.80** eder. Aynı yerde biten UTC LOC ödemez, oranı \$2.246/MWh'dir.
:::

::: dikkat
**Ortalama oran bir eşik değildir.** \$0.875 günlük oranların basit ortalamasıdır ve \$31.756'lık bir tepeyi içerir. Tipik gün büyük olasılıkla bunun epey altındadır. Oran önceden bilinmez, çünkü o günün kredilerine ve sapma hacmine bağlıdır.

**Oyuncak örnekte DDLOC uplift'in yüzde 58.3'üdür, PJM'de 2025'te yüzde 0.27'dir.** Örnek mekanizmayı gösterir, ölçeği göstermez.
:::

## Laboratuvar

"Örnek, 220 MW" ayarında `A kayıp fırsat, LOC` satırını oku, sonra yükü 230 ve 250 MW yaparak A'nın set point'i yükseldikçe kredinin nasıl eridiğini izle.

{{lab:fast-start}}

## Veride nerede görürsün

::: veri
| Sistem | Rapor ya da feed | Alan | Not |
|---|---|---|---|
| PJM | IMM Q2 2026 Section 4, Table 4-13 | `Lost opportunity cost`, `Dispatch differential LOC` | \$/MWh, ortalama ve en çok |
| PJM | IMM 2025 Section 4, PDF s. 2 | Uplift kalemleri, \$ | Yıllık toplam |
| PJM | Data Miner `prelim_or_rates` | Balancing deviation oranları | Günlük oran. Sonraki ayın beşinci iş gününe kadar değişebilir. LOC oranını ayrı taşıdığı doğrulanmadı |
| PJM | Data Miner `uplift_credits_by_zone`, `uplift_charges_by_zone` | Bölgesel kredi ve charge | |
| PJM | Data Miner `gen_specific_uplift_credit` | `generator`, zone, `pnode_id`, category, credit | Aylık, bir ay gecikmeli, FERC Order 844 |
| PJM | Manual 29 fatura satırı | "Operating Reserve (Balancing) charges" | Katılımcıya özel |
| NYISO | Potomac 2025 SOM, Figure A-93 | DAMAP kategorisi | Üreticiye göre aylık toplam için Resource-Specific Uplift Report, ay sonundan en geç 90 gün sonra (MST 4.1.3.3) |
| ISO-NE | `monthlyassetncpc?month=YYYYMM` | Varlık adı, Day-Ahead ve Real-Time Credit | Günlük. Yaklaşık 4 ay gecikmeli. LOC kalemi ayrı değil |
| MISO | `YYYYMMDD_Total_Uplift_by_Resource.xlsx` | CPNode adı | `RT_PV_MWP` katılımcıya özel, toplamı `MISO_PV_MWP_UPLIFT` içinde |
| SPP | Settlements public reports | Make Whole Payment, Zonal and Resource Uplift | |

5 dakikalık ünite hesabı dışarıdan yeniden kurulamaz. Set point, metre ve final offer kamuya aynı anda açılmaz. Dışarıdan görülen, oran ve toplamdır. PJM alanları API belgesinden okundu, API anahtarsız 403 verdi, bu yüzden `category` değerlerinin LOC'u ayrı yazıp yazmadığı test edilmedi. Table 4-13'ün en çok sütununda RTO deviation satırı baskı hatasıdır, değer canceled resources satırını tekrarlar. \$31.756 değerini de bu kayıtla oku.
:::
