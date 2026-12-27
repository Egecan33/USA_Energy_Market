---
id: miso-pra
track: kapasite
title: "MISO: mevsimsel müzayede ve RBDC"
minutes: 25
status: dogrulandi
as_of: 2026-12-28
updated: 2026-12-28
labs: []
sources:
  - title: "MISO BPM-011 Resource Adequacy, r35, yürürlük 2026-10-01"
    url: "https://cdn.misoenergy.org/BPM-011%20Resource%20Adequacy110405.zip"
    section: "§2.3, §2.4, §3.2.1, §4.2.1.6, §5.1, §5.3.1, §5.3.2, §5.3.2.2, §5.4.1, §5.5.1 ila §5.5.8, §5.6, §5.8, Appendix G, Appendix K, Appendix M §1 ila §4, Appendix Y §1"
  - title: "MISO Tariff, Module E-1 Resource Adequacy (dosya tarihi 2026-12-21)"
    url: "https://docs.misoenergy.org/miso12-legalcontent/Module_E-1_-_Resource_Adequacy.pdf"
    section: "§69A.7.1 (2026-03-01), §69A.7.6 (2026-03-01), §69A.7A (2024-06-03), §69A.9.1 (2026-10-18), §69A.10 (2024-06-03)"
  - title: "MISO Tariff, Module A Common Tariff Provisions"
    url: "https://docs.misoenergy.org/miso12-legalcontent/Module_A_-_Common_Tariff_Provisions.pdf"
    section: "§1.Z tanımları: ZRC Near-Shortage Conditions (2026-10-18)"
  - title: "MISO, 2026 Planning Resource Auction Results, 2026-04-28"
    url: "https://cdn.misoenergy.org/2026%20Planning%20Resource%20Auction%20Results754649.pdf"
    section: "Key Highlights"
  - title: "MISO, Planning Year 2026-2027 Loss of Load Expectation Study Report"
    url: "https://cdn.misoenergy.org/PY%202026-2027%20LOLE%20Study%20Report728909.pdf"
    section: "Tablo ES-1, Tablo ES-2, Tablo 1-1"
  - title: "Potomac Economics, 2025 State of the Market Report for the MISO Electricity Markets"
    url: "https://cdn.misoenergy.org/20260701%20Markets%20Committee%20of%20the%20BOD%20Item%2004%20State%20of%20the%20Market%20Report765607.pdf"
    section: "Tablo 14, Tablo 15, PRA sonuçları ve Recommendations bölümü"
  - title: "MISO Resource Adequacy sayfası"
    url: "https://www.misoenergy.org/planning/resource-adequacy2/resource-adequacy/"
    section: "Planlama yılı klasörleri"
  - title: "PJM Open Access Transmission Tariff, Attachment DD (Reliability Pricing Model)"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oatt.pdf"
    section: "§5.10(a)(i) (2026-10-31, ER26-3661)"
  - title: "PJM 2029/2030 Base Residual Auction Report (2026-12-22)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf"
    section: "Table 1 notları: takvim, tavan ve taban"
  - title: "PJM 2026 ELCC/RRS raporu, LOLP Model and ELCC Class Ratings"
    url: "https://www.pjm.com/-/media/DotCom/planning/res-adeq/elcc/2026-pjm-elcc-rrs.pdf"
    section: "Tablo 25"
  - title: "NYISO Market Services Tariff"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§5.10.1, §5.10.2 (2026-06-28, ER26-1431), §5.14.1.2.1 (2026-11-30, ER26-3893)"
  - title: "FERC, 194 FERC ¶ 61,249, ER26-925-000, 2026-03-30 (ISO-NE prompt capacity market)"
    url: "https://www.iso-ne.com/static-assets/documents/100033/er26-925-000.pdf"
    section: "Annual Capacity Auction kabulü"
quiz:
  - q: "Örnek Net CONE $72,500/MW-yr. Kriterdeki MRI toplamı 0.290 MWh/MW-yr, summer LOLH 0.235, summer 92 gün. Hedef noktada RBDC summer fiyatı kaç $/MW-day olur?"
    choices:
      - "$198.63"
      - "$638.59"
      - "$58,750"
      - "$197.01"
    answer: 1
    why: "Scaling factor 72,500 / 0.290 = $250,000/MWh. Summer 250,000 × 0.235 = $58,750/MW-season, 92 güne bölününce $638.59/MW-day. $198.63, Net CONE'u 365 güne eşit yayar. Yani riskin mevsime dağılımını yok sayar. RBDC'nin amacı tam da bu dağılımı fiyata koymaktır. $58,750 doğru tutardır ama birimi gün değil mevsimdir."
  - q: "Örnek CONE $146,000/MW-yr, summer 92 gün. BPM-011'in iki 'seasonal CONE' tanımına göre summer fiyat tavanı ve 1 MW için Capacity Deficiency Charge hangisidir?"
    choices:
      - "Tavan $400.00/MW-day, CDC $4,360.96/MW"
      - "Tavan $1,586.96/MW-day, CDC $4,360.96/MW"
      - "Tavan $400.00/MW-day, CDC $101,126/MW"
      - "Tavan $1,586.96/MW-day, CDC $101,126/MW"
    answer: 3
    why: "Tavan Appendix M'den gelir: 146,000 / 92 = $1,586.96/MW-day. Mevsimin tamamı bu fiyattan ödenirse 1 × CONE eder. CDC §5.8'den gelir: 146,000 / 365 × 92 = $36,800/MW-season, 2.748 ile çarpılınca $101,126/MW. Birinci tanım yıllık CONE'u mevsim gününe böler, ikincisi yıllık CONE'un gün payını mevsim günüyle çarpar."
  - q: "South için systemBalanceSP $120, SRICSP $80, seasonal CONE tavanı örnekte $150/MW-day. Başka kısıt bağlamıyor. Ayrı bir zone'da systemBalanceSP $120 ve CELSP −$30. İki ACP nedir?"
    choices:
      - "South $200, diğer zone $150"
      - "South $150, diğer zone $90"
      - "South $150, diğer zone $120"
      - "South $200, diğer zone $90"
    answer: 1
    why: "Denklem 4.11.a gölge fiyatları toplar, sonra seasonal CONE ile sınırlar. South: min(150, 120 + 80) = $150. Diğer zone: 120 − 30 = $90. CELSP tanım gereği sıfır veya negatiftir. İhracatı sınırlı bir zone'da fazla arz değersizleştiği için fiyat sistem fiyatının altına iner."
  - q: "Termik birimin Tier 1 ortalaması 80 MW, Tier 2 ortalaması 60 MW, UCAP/ISAC oranı 1.00. SAC kaç MW olur?"
    choices:
      - "64.0 MW"
      - "70.0 MW"
      - "76.0 MW"
      - "80.0 MW"
    answer: 0
    why: "ISAC = 80 × 0.20 + 60 × 0.80 = 64.0 MW. 70.0 basit ortalamadır. 76.0 ağırlıkları ters kullanır. Sıkışık saatler %80 ağırlık taşır. Bu yüzden yılın büyük bölümünde hazır olup kritik saatte yok olan birim çok MW kaybeder."
  - q: "Bir LRZ örnekte fall ve spring mevsimlerinde LCR'nin altında kaldı (91 + 92 gün). Örnek CONE $100,000/MW-yr. Sistem ve subregion gölge fiyatları sıfır. Ex-post ACP kaç $/MW-day olur ve iki mevsimde 1 MW ne kazanır?"
    choices:
      - "$1,098.90 ve $1,086.96; toplam $200,000"
      - "$273.97; toplam $50,137"
      - "$546.45; toplam $100,000"
      - "$546.45; toplam $200,000"
    answer: 2
    why: "Denklem 4.12: 100,000 / 183 = $546.45. Denklem 4.13 daha küçük olanı alır, yani seasonal CONE tavanlarının altına iner. 546.45 × 183 = $100,000. Kural, yerel açık iki mevsime yayıldığında birimin iki kez tam CONE almasını engeller."
---

Planning Resource Auction (PRA), MISO'nun yıllık kapasite müzayedesidir. MISO, ABD'nin orta kesimini ve güneyini kapsayan bölgesel iletim operatörüdür (RTO). Load Serving Entity (LSE, tüketiciye elektrik satan kurum) rezerv yükümlülüğünü taşır. Bu yükümlülüğü sözleşme, öz kaynak veya bu müzayede ile karşılar. Müzayede dört mevsimi ayrı fiyatlar. 2025/26'dan beri talep tarafında Reliability-Based Demand Curve (RBDC) kullanır. Bu eğrinin yüksekliğini bir kapasite MW'ının kaç MWh kesintiyi önlediği belirler. Etkisi büyüktür: 2026/27 summer fiyatı \$424.30/MW-day çıktı. Bağımsız piyasa izleyicisi (Independent Market Monitor, IMM) Potomac Economics'e göre eski dikey eğri aynı arzla \$1/MW-day bulacaktı.

## Nasıl çalışır

**Takvim.** Planlama yılı 1 Haziran'da başlar. Mevsimler Summer (Haziran-Ağustos), Fall (Eylül-Kasım), Winter (Aralık-Şubat) ve Spring (Mart-Mayıs)'tir. Dört mevsimin müzayedesi aynı anda yapılır. 2026/27 için teklif penceresi 2026-03-26'da açıldı, 03-31'de kapandı, sonuçlar 04-28'de çıktı. İlk mevsim bir ay sonra başladı. Yani MISO prompt bir piyasadır: yatırımcıya birkaç yıl önceden fiyat vermez.

**Yükümlülük.** Loss of Load Expectation (LOLE) çalışması her mevsim için bir Planning Reserve Margin (PRM) bulur. 2026/27 değerleri summer %7.9, fall %11.6, winter %18.9, spring %23.4'tür. Bu oranlar Unforced Capacity (UCAP) cinsindendir, yani arıza payı düşülmüş MW üzerinden. Yük tahmini ile PRM çarpılınca Initial Planning Reserve Margin Requirement (Initial PRMR) çıkar. Müzayedede eğrinin temizlediği miktar LSE'lere paylaştırılır ve Final PRMR olur.

**Arz.** Kaynak sahibi önce Seasonal Accredited Capacity (SAC) alır. SAC, kaynağın o mevsimde güvenilir sayılan MW'ıdır. SAC, Zonal Resource Credit'e (ZRC) çevrilir. ZRC, müzayedede satılan üründür ve bulunduğu Local Resource Zone'a (LRZ) bağlıdır. MISO'da 10 LRZ vardır: 1-7 North/Central, 8-10 South. MISO dışındaki kaynaklar External Resource Zone (ERZ) içinde sayılır.

**LSE'nin beş yolu.** BPM-011 §5.1 bunları sayar:

1. ZRC'yi self-schedule eder, yani fiyat alan olarak müzayedeye koyar.
2. Fixed Resource Adequacy Plan (FRAP) verir. Belirli ZRC'leri kendi yüküne ayırır.
3. Müzayededen alır.
4. Capacity Deficiency Charge (CDC) öder ve o MW'ı müzayede dışına çıkarır.
5. RBDC Opt Out seçer. Eğriden çıkar, sabit ve daha yüksek bir yükümlülük kabul eder.

MISO'ya göre çoğu LSE kapasitesini müzayededen önce kendi sağlar. Fiyata açık kalan küçük bir paydır. Satın alanların müşterileri fiyatı en doğrudan hisseden kesimdir.

**Eğri.** Her mevsim için bir sistem eğrisi ve iki subregion eğrisi vardır, yılda 12 eğri eder. Eğrinin dayanağı olasılık modelidir. Sisteme 50 ila 250 MW'lık adımlarla kusursuz MW eklenir veya çıkarılır, her adımda beklenen kesinti saati okunur. Kesinti saati çok olan yerde eğri yüksektir. Arz bollaştıkça kesinti azalır ve fiyat dışbükey bir yolla düşer.

**Takas.** Teklifler en çok beş fiyat-miktar çiftidir, \$/MW-day ve 0.1 MW hassasiyetle. Doğrusal program toplam refahı en büyütür. Kısıtlar LRZ ve subregion sınırlarıdır. Fiyat, bu kısıtların gölge fiyatlarının toplamıdır. Her LRZ ve mevsim için tek bir Auction Clearing Price (ACP) çıkar. Satıcı ZRC'sinin bulunduğu yerin ACP'sini alır, LSE yükünün bulunduğu yerin ACP'sini öder.

**Piyasa gücü denetimi.** Varsayılan Reference Level \$0/MW-day'dir. Conduct eşiği LRZ günlük CONE'unun %10'udur. Cost of New Entry (CONE), yeni bir birimin yıllık maliyetidir. Teklif eşiği aşarsa Impact Test devreye girer. Sahibi, Going Forward Costs belgesiyle tesise özel seviye isteyebilir. Fiziksel saklamada sınır, katılımcı ve bağlı şirketleri için LRZ başına 50 MW'tır.

## Hesap

### Talep eğrisi: MRI'dan fiyata

::: formul
$$MRI_s(q)=\text{Avoided }EUE\text{ per MW}=LOLH_s(q)\times 1\text{ MW}$$

$$SF=\frac{NetCONE^{annual}}{MRI@0.1\,LOLE}$$

$$P_s(q)=\frac{SF\times MRI_s(q)}{days_s}$$

$$SF_r=\frac{NetCONE^{annual}_r}{MRI_r@0.1\,LOLE}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $q$ | Mevsimde sisteme konan kapasite | UCAP MW | BPM-011 Appendix G |
| $s$ | Mevsim | | §3.2.1 |
| $LOLH_s(q)$ | Loss of Load Hours: $q$ arzında simülasyonun verdiği kıtlık saati | saat/mevsim | Appendix G |
| $EUE$ | Expected Unserved Energy: beklenen karşılanamayan enerji | MWh/mevsim | Appendix G |
| $MRI_s(q)$ | Marginal Reliability Impact: 1 MW kusursuz kapasitenin önlediği EUE | MWh/UCAP MW | Appendix G |
| $NetCONE^{annual}$ | Yeni girişin net yıllık maliyeti, idari tahmin | \$/UCAP MW-yıl | Appendix G |
| $MRI@0.1\,LOLE$ | Sistem yılda 0.1 gün LOLE hedefindeyken yıllık MRI, bakır levha modelinde. Bu derste mevsim LOLH'lerinin toplamı olarak alınır | MWh/UCAP MW-yıl | Appendix G |
| $SF$ | System Scaling Factor: önlenen 1 MWh kesintinin parası | \$/MWh | Appendix G |
| $days_s$ | Mevsimdeki gün | gün | §3.2.1 |
| $P_s(q)$ | RBDC'nin $q$ noktasındaki fiyatı | \$/UCAP MW-day | Appendix G, M |
| $SF_r$, $MRI_r$ | Subregion katsayısı ve yalnız yerel olaylardan gelen MRI | \$/MWh, MWh/MW-yıl | Appendix G |

Üç nokta önemlidir.

- **Tek katsayı, dört eğri.** $SF$ yılda bir kez hesaplanır ve dört mevsime aynı uygulanır. Mevsim fiyatı farkını yalnız LOLH getirir.
- **Hedef nokta.** Eğri, 0.1 LOLE'ye karşılık gelen miktardan ve Net CONE'dan geçer. Yani arz tam hedefteyse dört mevsim toplamda tam Net CONE öder.
- **Gün bölmesi.** Manual MRI'ı $SF$ ile çarptığını söyler ve fiyatı \$/MW-day verir. $days_s$ bölmesi bu birim dönüşümünden gelir.

Fiyat tavanı metni de Appendix G'dedir: "Price cap at 1 × Cost of New Entry (CONE, or Gross CONE) in each season, and 4 × CONE in total across the four seasons." Tavan Net CONE değil, Gross CONE'dur.

**Subregion eğrisi.** Sistem modeli bakır levhadır, iç iletim kısıtı yoktur. Subregion modeli transfer sınırlarını ekler ve sistem olaylarının payını çıkarır. Bu yüzden subregion eğrisi yalnız bölgeye özgü kıtlığı ölçer. Metin bunu "additive" diye tanımlar. Bölgede fazla arz varsa bu MRI sıfırdır.

### Takas: iki adımlı LP

MISO takas formülasyonunu manualinde yayımlar (Appendix M). Her subregion iki yükümlülük taşır: sistem eğrisinin yük payı ve kendi subregion eğrisi. Hangisi daha çok MW istiyorsa o seçilir.

::: formul
$$\min f = \sum_{i}OFFERPRICE_i\times clearedMW_i-(SB+RB)+\sum_{k}SEASONALCONE_k\times S_k$$

$$u_r=\mathbf{1}\left\{\sum_{k\in Z_r}LRZReq^{SYS}_k\le\sum_{k\in Z_r}LRZReq^{SR}_k\right\}$$

$$-SRIC_r\le\text{subregion arzı}-\text{subregion talebi}\le SREC_r$$

$$\sum_{i\in G_k}clearedMW_i+S_k\ge LCR_k,\qquad INITIALPRMR_k-\sum_{i\in G_k}clearedMW_i-S_k\le CIL_k$$

$$\sum_{i\in G_k}clearedMW_i-LRZReq_k\le CEL_k$$

$$ACP^{EA}_k=\min\{SEASONALCONE_k,\;systemBalanceSP+SRICSP_r+SRECSP_r+LCRSP_k+CILSP_k+CELSP_k\}$$

$$SEASONALCONE_k=\frac{CONE_k}{days_s}$$

$$LCRPRICEADDER_k=\frac{CONE_k}{N^S_k}$$

$$ACP^{EP}_k=\min\{ACP^{EA}_k,\;systemBalanceSP+SRICSP_r+SRECSP_r+LCRPRICEADDER_k\}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $SB$, $RB$ | Sistem payı eğrisinin ve subregion eğrisinin altındaki alan, seçilen eğriye göre | \$/gün | App. M 4.2.c, 4.2.d |
| $S_k$ | LRZ'nin yerel şarttaki açığı. Amaçta seasonal CONE ile cezalanır | MW | App. M 4.2.e, 4.7 |
| $u_r$ | Adım 1'in seçimi: 0 sistem payı, 1 subregion eğrisi | ikili | App. M 4.1 |
| $LCR_k$ | Local Clearing Requirement: zone içinde temizlenmesi gereken asgari ZRC | MW | App. M 4.7 |
| $CIL_k$, $CEL_k$ | Capacity Import ve Export Limit | MW | App. M 4.8, 4.10 |
| $SRIC_r$, $SREC_r$ | Subregion ithalat ve ihracat sınırı | MW | App. M 4.6 |
| $systemBalanceSP$ | Sistem dengesinin gölge fiyatı, sıfır veya pozitif | \$/MW-day | App. M 4.3.1 |
| $SRICSP_r$, $LCRSP_k$, $CILSP_k$ | İthalat ve yerel kısıt gölge fiyatları, sıfır veya pozitif | \$/MW-day | App. M 4.3.1 |
| $SRECSP_r$, $CELSP_k$ | İhracat kısıtı gölge fiyatları, sıfır veya negatif | \$/MW-day | App. M 4.3.1 |
| $CONE_k$ | LRZ'nin yıllık CONE'u | \$/MW-yıl | App. M 2.2 |
| $N^S_k$ | Yılın kıtlık veya yakın kıtlık günleri, birden çok mevsimde | gün | App. M 4.3.2 |
| $ACP^{EA}_k$, $ACP^{EP}_k$ | Ex-ante ve ex-post zonal fiyat | \$/MW-day | App. M 4.11.a, 4.13 |

Adım 1 iki senaryoyu ayrı çözer ve $u_r$'yi seçer. Adım 2 seçilen eğrilerle takas eder. Sonra doğrulama yapılır: çıkan fiyatta hangi eğri daha çok MW veriyorsa, seçimle aynı olmalıdır. Değilse $u_r$ çevrilir, Adım 2 yeniden çözülür.

ERZ fiyatı aynı mantıkla kurulur, ama subregion gölge fiyatları shift factor ile ağırlanır (4.11.b). Bir not: manual kendisini bilgilendirici sayar, Tariff ile çelişirse Tariff geçerlidir.

Bir LRZ birden çok mevsimde kıtlığa veya yakın kıtlığa düşerse 4.12 ve 4.13 devreye girer. Yakın kıtlık, tekliflerin LCR'yi karşıladığı ama fiyatın günlük CONE'u (CONE/365; Tarife Module A) aştığı durumdur. Amaç, yerel açığın yıl içinde birkaç kez tam CONE ödetmesini engellemektir. Düşen fiyat takas olmuş bir teklifin maliyetini karşılamazsa satıcı ZRC Offer Revenue Sufficiency Credit alabilir, bunu o LRZ'deki LSE'ler öder (Tarife §69A.7.6). Geçmişte bu riskin somut örneği var: Zone 5, 2024/25 PRA'da spring ve fall'da açık verdi, yıllık fiyatı CONE'un %102'sine çıktı. IMM bunu verimsiz yüksek buluyor ve 1-in-100 kriterinin olduğu mevsimlerde kesinti riskinin çok düşük kaldığını söylüyor. LRZ düzeyinde eğri yoktur. IMM böyle bir eğri öneriyor (2025 State of the Market Report, s.122). IMM'nin durum notuna göre MISO kaygıya katılıyor ve RBDC'nin ilk yılından sonra eğimli zone eğrilerini değerlendirmeyi planladı.

### Akreditasyon: MW'ın kendisi

Thermal kaynaklar Schedule 53 yöntemini kullanır (Appendix Y). 2025/26'dan beri ağırlıklar 20/80'dir.

::: formul
$$ISAC=ISAC_{T1}\times0.20+ISAC_{T2}\times0.80$$

$$SAC=ISAC\times Ratio_{UCAP/ISAC}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $ISAC_{T1}$ | Tier 1: RA dışı saatlerde gerçek zamanlı teklif edilen ortalama EmerMax, üç yıl | MW | App. Y §1.2.5 |
| $ISAC_{T2}$ | Tier 2: RA Hours ortalaması. Saat eksikse Annual Average Offered Capacity ile tamamlanır | MW | App. Y §1.2.5 |
| RA Hours | MaxGen ilan saatleri ve en sıkışık saatler, mevsim başına 65 saat hedefi, marj üst sınırı %25 | saat | App. Y §1 |
| $Ratio_{UCAP/ISAC}$ | Mevsim bazında, sistem genelinde dönüşüm oranı | oran | App. Y §1.2.7 |
| $SAC$ | Mevsimin akredite kapasitesi. ZRC'ye çevrilir | MW | App. Y §1.2.7 |

Availability, GVTC ile sınırlanır. Generator Verification Test Capacity (GVTC), test edilmiş kapasitedir. Birim kesintideyse sıfır yazılır. Tier 2'de birim çevrimdışıysa, kesintide değilse ve hazırlık süresi (başlama süresi artı başlama bildirim süresi) 24 saatten uzunsa yine sıfır yazılır (App. Y §1.2.3). Muaf kesintiler hesaptan çıkar.

Diğer kaynaklar başka yol izler. Rüzgar ELCC çalışmasıyla akredite edilir. Mevcut güneş, kış dışı mevsimlerde son üç planlama yılının hour ending 15, 16 ve 17 EST ortalama üretimiyle ölçülür (§4.2.1.6). IMM'ye göre bunun ortalaması %68'dir. Bir mevsimde 30 ardışık günden az sayaç verisi olan güneş kaynağı sınıf akreditasyonu alır: summer, fall ve spring'de %50, winter'da %5.

Bu kural değişiyor. IMM'ye göre FERC 2024'te Direct Loss of Load (DLOL) yöntemini onayladı. 2028/29'da başlaması bekleniyor. BPM-011 r35 yöntemi henüz anlatmıyor. Yöntem marjinal akreditasyondur. IMM'ye göre mevcut güneşin puanı aşağı yukarı yarıya iner. IMM'nin simülasyonuna göre 2-5 pm yerine 4-7 pm saatleri kullanılsaydı akreditasyon 2.6 GW düşecek, summer fiyatı %50 yükselecekti. IMM bu değişikliği 2027/28 PRA için öneriyor.

### Yükün faturası

::: formul
$$Bedel_{LSE,s}=ACP_{load}\times FinalPRMR_{LSE}\times days_s-ACP_{ZRC}\times ZRC\times days_s$$

$$ZDC=(ACP_{load}-ACP_{ZRC})\times ZRC_{FRAP/OptOut}\times days_s$$
:::

İlk satır LSE'nin net konumudur: yükü için borç, cleared ZRC'si için alacak. $ACP_{load}$ yükün zone'unun, $ACP_{ZRC}$ ZRC'nin zone'unun fiyatıdır. Settlement günlüktür, kalemler günlük ekstrede görünür (§2.4, §5.5.8). FRAP veya Opt Out kullanan LSE, ZRC'si yükünden farklı zone'daysa aradaki farkı Zonal Deliverability Charge (ZDC) olarak öder (§5.3.1, §5.3.2.2). Bunun için ZDC Hedge alabilir.

Fiyat ayrışınca MISO yükten, satıcılara ödediğinden fazla toplar. Fazlalık önce Historical Unit Consideration ve ZDC Hedge alacaklarına gider. Kalanı Zonal Deliverability Benefit olarak yüke döner (§5.4.1). Yani net ödeme, ACP çarpı MW'dan biraz düşüktür.

### Capacity Deficiency Charge ve RBDC Opt Out

::: formul
$$CDC=MW_{def}\times2.748\times\frac{CONE^{annual}}{365}\times days_s$$

$$FinalPRMR_{LSE}=\sum_{LBA}(CPDf-FRP+FRS)\times(1+TL\%)\times(1+PRM_{RTO}+Adder_{OptOut})$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $MW_{def}$ | MECT'te elle girilen `Capacity Deficient Amount (MW)` | MW | §5.8 |
| 2.748 | Sabit çarpan | | §5.8 |
| $CPDf$ | Coincident Peak Demand forecast | MW | §5.3.2 |
| $FRP$, $FRS$ | Full Responsibility Purchase ve Sale | MW | §5.3.2 |
| $TL\%$ | İletim kaybı oranı | % | §5.3.2 |
| $PRM_{RTO}$ | LOLE çalışmasının UCAP PRM'i | % | §5.3.2 |
| $Adder_{OptOut}$ | MISO'nun yayımladığı RBDC Opt Out Adder | % | §5.3.2, §5.3.2.1 |

CDC, LSE'nin müzayede açılmadan seçtiği bir kaçıştır. Geliri CDC ödemeyen LSE'lere pro rata dağıtılır. Zone kendi LCR'ını kaçırdıysa gelir yalnız o zone'daki LSE'lere gider. MISO CDC'yi sonuçlardan sonraki ilk iş günü uygular.

Opt Out seçen LSE eğriden çıkar. Karşılığında yükümlülüğü PRM artı adder olarak sabitlenir. Adder ilk yıl belirlenir ve seçim o yıl ile sonraki iki PRA'yı kapsar. Eyaletin perakende düzenleyicisi (RERRA) seçimi durdurabilir. Yanıt için 20 iş günü vardır ve Tarife §69A.9.1(e)'ye göre yanıt gelmezse seçim kabul edilmiş sayılır. Ret gelirse Tarife seçimi yalnız o düzenleyicinin altındaki yük için reddeder, BPM-011 §5.3.2.2 ise tek bir ret ile bütün talebin reddedildiğini yazar. Çelişkide Tarife geçerlidir. Eyaleti kendi PRM'ini koyan bir LSE Opt Out seçemez. LSE her mevsim için ZRC gösterir. Bu yolu seçince başka katılım yolu kullanamaz, fazla ZRC'sini ise müzayedeye koyabilir. ZRC yetmezse açık için RBDC Opt Out Deficiency Charge öder, çarpan yine 2.748'dir.

Müzayedenin temizlediği MW şu sırayla paylaşılır (§5.6): önce Opt Out LSE'leri, sonra eyaletin kendi PRM'ini koyduğu LSE'ler, en son kalanlar tahmin paylarıyla. Yani eğrinin fazla temizlediği MW'ı üçüncü grup taşır.

### Diğer ABD piyasalarında

| Konu | MISO | PJM | NYISO | ISO-NE |
|---|---|---|---|---|
| Vade | Prompt, yaklaşık bir ay | Forward, sıkışmış: 2028/29 için yaklaşık 23, 2029/30 için 30 ay | Aylık spot | Yeni Annual Capacity Auction prompt, ilk Mayıs 2028 |
| Ürün | Dört mevsim | Yıllık | Aylık. Tek yıllık gereksinim, 2027/28'den itibaren yaz ve kış için ayrı | Sezonluk aşama henüz başvurulmadı |
| Eğri şekli | MRI × katsayı | İdari, parçalı doğru | Düz çizgi, sıfır geçişli | MRI eğrileri, MISO'ya en yakın |
| Tavan | Mevsimde 1 × CONE | 2028/29 ve 2029/30 için collar | 1.5 × peaker maliyeti | Kaynak okunmadı |
| Çıkış yolu | CDC, FRAP, Opt Out | Fixed Resource Requirement | Kaynak okunmadı | Kaynak okunmadı |

Takas LP'sini manualinde denklem denklem yayımlayan tek ABD operatörü bu dersin notlarında MISO'dur. Aynı soruyu PJM de sorar: 2029/30 çalışmasında 1 MW'ın yıllık MRI karşılığı 0.4529 MWh/MW-yıl, MISO'nun 2026/27 toplamı 0.290. Fiyatları doğrudan karşılaştırmayın. MISO'nun 2026/27 yıllık ortalaması \$126.19/MW-day, kendi MW'ı üzerinden hesaplanır ve akreditasyon kuralları farklıdır.

## Örnek

Her adımın başında sayının gerçek mi örnek mi olduğu yazar. Hepsi Python'da çalıştırıldı, LP HiGHS ile çözüldü.

::: ornek
**1. Risk mevsimlere nasıl dağılıyor. Gerçek veri, 2026/27 LOLE çalışması.**

| Mevsim | Gün | LOLE, gün | LOLH, saat | EUE, MWh | Saat/gün | MRI payı |
|---|---:|---:|---:|---:|---:|---:|
| Summer | 92 | 0.076 | 0.235 | 983.783 | 3.09 | %81.0 |
| Fall | 91 | 0.010 | 0.014 | 22.066 | 1.40 | %4.8 |
| Winter | 90 | 0.014 | 0.030 | 53.921 | 2.14 | %10.3 |
| Spring | 92 | 0.010 | 0.011 | 17.793 | 1.10 | %3.8 |

- Toplam LOLH: 0.235 + 0.014 + 0.030 + 0.011 = 0.290 MWh/MW-yıl.
- Summer kaybının ortalama derinliği 983.783 / 0.235 = 4,186 MW.
- Bir yıl önce summer LOLE 0.100, winter 0.010 idi. Risk kışa kayıyor.

**2. Scaling factor ve hedef nokta. Gerçek LOLH, örnek Net CONE \$90,000/MW-yıl.** MISO'nun gerçek Net CONE'u kullanılan belgelerde yok.

- $SF$ = 90,000 / 0.290 = \$310,345/MWh.

| Mevsim | $SF\times LOLH$, \$/MW-mevsim | Gün | $P_s$, \$/MW-day |
|---|---:|---:|---:|
| Summer | 72,931 | 92 | 792.73 |
| Fall | 4,345 | 91 | 47.75 |
| Winter | 9,310 | 90 | 103.45 |
| Spring | 3,414 | 92 | 37.11 |
| Toplam | 90,000 | 365 | ortalama 246.58 |

Dört mevsim tam Net CONE'u öder. Yine de 1 MW'ın yıllık gelirinin %81'i summer'dan gelir.

**3. Hedefin üstünde fiyat. Yalnız şekil gösterir.** Gerçek eğri dosyası okunamadı. Burada \$792.73'ten başlayan, örnek 2,500 MW e-folding'li üstel bir eğri alındı.

| Hedefin üstü, MW | Fiyat, \$/MW-day |
|---:|---:|
| 0 | 792.73 |
| 1,000 | 531.38 |
| 2,000 | 356.20 |
| 4,414.7 | 135.59 |

Şekil, gerçek sonucu tahmin etmez. Gerçekte +%3.2'de summer \$424.30 oldu. Burada görülmesi gereken, fiyatın sıfıra düşmeden yavaşça inmesidir. Dikey eğride aynı noktada fiyat \$1'dir.

**4. Gerçek sonuç ve yıllık ortalama. Gerçek veri, Tablo 15.**

| Mevsim | Gün | Temin, MW | Fiyat, \$/MW-day | Excess, sistem |
|---|---:|---:|---:|---:|
| Summer | 92 | 142,374 | 424.30; Zone 9 412.10; Zone 8, 10 384.10 | 1.032 |
| Fall | 91 | 133,629 | 33.92 | 1.051 |
| Winter | 90 | 131,979 | 35.97 | 1.035 |
| Spring | 92 | 135,267 | 7.61 | 1.038 |

- Rest of market: 424.30 × 92 + 33.92 × 91 + 35.97 × 90 + 7.61 × 92 = \$46,059.74/MW-yıl.
- 46,059.74 / 365 = \$126.19/MW-day. Zone 9 \$123.12, Zone 8 ve 10 \$116.06.
- Summer, 1 MW'ın yıllık gelirinin %84.7'sidir.
- Temin çarpı fiyat çarpı gün: summer \$5.558 milyar, fall \$0.412 milyar, winter \$0.427 milyar, spring \$0.095 milyar, toplam \$6.492 milyar. Bu kaba bir ölçektir. Hepsine rest-of-market fiyatı uygulandı ve çoğu MW self-supply olduğu için nakit akmaz.
- Summer'da üç ayrı fiyat çıktı. 4.11.a'ya göre fiyat farkı en az bir transfer kısıtının bağladığını gösterir. Hangisi olduğu kullanılan kaynaklarda yok.

**5. Takas LP'si. Örnek veri, HiGHS.** İki subregion, mevsim fiyatları \$/MW-day, South'a ithalat sınırı 60 MW.

| Taraf | Blok, MW @ \$ |
|---|---|
| North teklif | 900 @ 10, 200 @ 120, 200 @ 300 |
| South teklif | 300 @ 40, 150 @ 200, 100 @ 500 |
| North talep | 950 @ 1000, 50 @ 300, 50 @ 100 |
| South talep | 450 @ 1000, 50 @ 400, 50 @ 150 |

- Temizlenen arz: North 900 + 160 = 1,060 MW. South 300 + 140 = 440 MW.
- Temizlenen talep: North 1,000 MW, South 500 MW. South 60 MW ithal eder, sınır bağlar.
- $systemBalanceSP$ = \$120, $SRICSP_{South}$ = \$80.
- ACP North 120, South 120 + 80 = \$200. Örnek tavan \$1,304.35 bağlamaz.
- Yük öder: 1,000 × 120 + 500 × 200 = \$220,000/gün.
- Satıcı alır: 1,060 × 120 + 440 × 200 = \$215,200/gün.
- Fark: \$4,800/gün. Bu tam olarak 60 MW × \$80'dir. 92 günde \$441,600 eder ve §5.4.1 kuralıyla dağıtılır.
- Sınır 200 MW olsaydı: North'un \$120'lik bloğu 200 MW'ın tamamıyla temizlenir, South 100 MW ithal eder, marjinal blok \$200'lük South teklifi olur. Tek fiyat \$200 çıkar. Sınır gevşeyince South ucuzlamadı, North pahalandı.

**6. Tavan ve çoklu mevsim açığı. Örnek CONE \$120,000/MW-yıl.**

- Summer tavanı 120,000 / 92 = \$1,304.35. Fall \$1,318.68, Winter \$1,333.33, Spring \$1,304.35.
- Her mevsim tavanda biterse 1 MW mevsimde \$120,000, yılda \$480,000 alır. 4 × CONE budur.
- Bir LRZ summer ve fall'da LCR açığı verdi: $N^S_k$ = 92 + 91 = 183 gün.
- Adder 120,000 / 183 = \$655.74. Sistem ve subregion gölge fiyatı sıfırsa $ACP^{EP}$ iki mevsimde de \$655.74 olur.
- İki mevsimin toplamı 655.74 × 183 = \$120,000. Ex-ante tavanlar \$240,000 ödetirdi.
- Sistem ve subregion gölge fiyatı toplamı \$50 olsa fiyat \$705.74, toplam \$129,150 olur.

**7. Akreditasyon ve gelir. Örnek MW.** Tier 1 68 MW, Tier 2 72 MW, oran 0.99. 0.99, IMM'nin 2025/26 yaz için verdiği orandır, burada örnek olarak kullanıldı.

- ISAC = 68 × 0.20 + 72 × 0.80 = 71.2 MW.
- SAC = 71.2 × 0.99 = 70.49 MW.
- Summer geliri: 70.488 × \$424.30 × 92 = \$2,751,541, yani \$2.752 milyon.
- Tier 2 10 MW düşerse ISAC 63.2 MW olur. Tier 1 10 MW düşerse 69.2 MW. Aynı kayıp sıkışık saatte dört kat pahalıdır.

**8. LSE faturası. Gerçek ACP, örnek MW.** Summer'da Final PRMR 1,000 MW, self-schedule edilmiş ZRC 950 MW, hepsi aynı zone'da.

- Borç: 1,000 × 424.30 × 92 = \$39,035,600.
- Alacak: 950 × 424.30 × 92 = \$37,083,820.
- Net: \$1,951,780. Fiyat 50 MW'lık boşluğa işler.
- ZDC: FRAP'taki 100 MW ZRC Zone 9'da, yük rest of market'te ise (424.30 − 412.10) × 100 × 92 = \$112,240.

**9. CDC. Örnek CONE \$120,000/MW-yıl.**

- Seasonal CONE: 120,000 / 365 × 92 = \$30,247/MW-mevsim.
- 2.748 × 30,247 = \$83,118/MW. 50 MW için \$4,155,879, yani \$4.156 milyon.
- Aynı 50 MW'ı \$424.30'dan almak: \$1,951,780. CDC iki kattan pahalıdır.
- Başa baş ACP: 2.748 × 120,000 / 365 = \$903.45/MW-day. Dört mevsimde de aynıdır, çünkü gün sayısı sadeleşir.
- Bu değer summer tavanının %69.3'üdür. Yani tavana yakın bir mevsimde CDC alımdan ucuzdur. Karar teklif penceresinden önce verildiği için LSE ACP'yi bilmeden seçer.

**10. RBDC Opt Out. Örnek, sonra BPM-011'in yayımlı örneği.**

- CPD 1,000, FRP 50, FRS 0, kayıp %2.5, PRM %7.9, örnek adder %2.
- Taban: (1,000 − 50 + 0) × 1.025 = 973.75 MW.
- Adder'lı: 973.75 × 1.099 = 1,070.2 MW. Adder'sız 1,050.7 MW. Fark 19.5 MW.
- Karşılaştırma: 2026/27 summer +%3.2 temizledi. Etkin PRM yaklaşık 1.079 × 1.032 − 1 = %11.35. Aynı yükte katılımcı yaklaşık 1,084.3 MW taşırdı. Bu yılda %2'lik örnek adder daha az MW isterdi. Gerçek adder okunamadı.

BPM-011 §5.6 Örnek 1, sistem 100 MW: LSE A Opt Out, 15 MW. LSE B 50 MW, LSE C 35 MW. PRM %9, adder %4, RBDC 112 MW temizledi.

- A: 15 × (1 + 0.09 + 0.04) = 16.95 MW.
- Kalan: 112 − 16.95 = 95.05 MW, 85 MW yüke dağıtılır.
- B: 50 × 95.05 / 85 = 55.91 MW. C: 35 × 95.05 / 85 = 39.14 MW.
- Etkin PRM: %11.82. A'nınki %13'tür. Bu örnekte adder, eğrinin fazlasından daha pahalıdır.
:::

::: dikkat
**"Seasonal CONE" iki farklı şeydir.** §5.8'de yıllık CONE / 365 × mevsim günü, \$/MW-mevsim birimiyle CDC tabanıdır. Appendix M'de yıllık CONE / mevsim günü, \$/MW-day birimiyle fiyat tavanıdır. CONE \$120,000 ile biri \$30,247, öteki \$1,304.35 çıkar. "1 × CONE in each season" ifadesi yalnız ikincisiyle tutar.

**\$126.19'u düz bir yıl fiyatı sanmak.** Bu, gün ağırlıklı ortalamadır. Yıllık gelirin %84.7'si summer'dan gelir. Yalnız summer'da açık veren veya yalnız winter'da satan katılımcı için bu ortalama anlamsızdır. Spring \$7.61'dir.

**LOLE çalışmasının PRMR'ını gerçek gereksinim sanmak.** Tablo 1-1'deki 135,391 MW ön değerdir. Çalışma, etkin PRMR'ın güncel yük tahminleriyle belirleneceğini yazar. Tablo 15'te 142,374 MW ve 1.032 var, bu 137,959 MW gereksinim ve 4,415 MW fazla demektir. 142,374 / 135,391 = 1.052 yazmak yanlıştır. MISO'nun "PRM'in 3.5 puan üstü" ifadesi ile IMM'nin %3.2'si aynı şeyi söyler: 3.2 × 1.079 = 3.45.

**Mevsim LOLE'lerini toplayıp 0.1 beklemek.** 2026/27 toplamı 0.110'dur. Hedef summer'da 0.10, diğer mevsimlerde taban 0.01 olarak raporlanır. Çalışma yıllık kalibrasyondan sonra fall ve spring'i ayrıca kritere çeker.

**2025/26 fiyatlarını kesin saymak.** MISO sonuçları yayımladıktan sonra LOLE modelinde bir hata buldu ve müzayedeyi Ağustos 2025'te yeniden uzlaştırdı. IMM buna karşı çıkıyor: yeniden uzlaştırmanın daha zayıf, yaklaşık "one day in 5 years" hedefli bir müzayedeye dayandığını söylüyor.
:::

## Veride nerede görürsün

::: veri
Kamuya açık belgeler MISO'nun Resource Adequacy sayfasında (`misoenergy.org/planning/resource-adequacy2/resource-adequacy/`), planlama yılı klasörlerindedir.

| Ne | Dosya | Alan |
|---|---|---|
| Sonuç özeti | `2026 Planning Resource Auction Results.pdf` ve MISO'nun sonuç sayfaları | §5.5.8'e göre sistem ve LRZ için, mevsim bazında `Final PRMR`, `Total Offer + FRAP + RBDC Opt Out`, `Offer Cleared + FRAP + RBDC Opt Out`, `LCR`, `CIL`, `CEL`, `Import/Export`, `ACP`, deficient amount (§5.5.8) |
| PRM, LOLH, EUE | `PY 2026-2027 LOLE Study Report` | Tablo ES-1, Tablo ES-2, Tablo 1-1 |
| RBDC literal curves | Planning Resource Auction belge klasörü | Eğri dosyası, müzayede öncesi yayımlanır. İçeriği okunamadı |
| Adder ve oran | RA sayfası | `RBDC Opt-Out Adder %`, `Initial UCAP/ISAC ratio`, `Initial SAC Values` |
| Teklifler | RA sayfası | ZRC fiyat-miktar çiftleri, isimsiz, müzayededen bir ay sonra |
| Satın alma ve fazla | IMM State of the Market | Tablo 14, Tablo 15: `Capacity Procured`, `Offered Not Cleared`, `LOLE Target`, `Excess Cleared` |

**2027/28 takvimi (Appendix K).** 2026-12-15 adder ve ilk UCAP/ISAC oranı. Kamuya açık Resource Adequacy sayfası 2026-12-28'de ikisine de bağlantı vermiyordu, bu yüzden değerleri burada yok. 2027-01-15 ilk Opt Out planı. 2027-02-17 RERRA'nın Opt Out planını reddetmesi için son gün. 2027-03-10 LSE Opt Out planını teyit eder. 2027-03-19 son ön PRA verisi. 2027-03-26, 08:00 EPT pencere açılır. 2027-03-31, 18:00 EPT kapanır. 2027-04-28 sonuçlar. 2027-04-29 CDC uygulanır. 2027-05-28 teklif ayrıntıları.

Herkese açık olmayanlar: LSE bazında Final PRMR, Initial PRMR ve birim SAC'ı Module E Capacity Tool (MECT) içindedir, giriş ister. PRA kalemleri katılımcının ekstresinde görünür. CDC hacmi için kamuya açık bir kaynak bulunamadı. MISO'nun market report kataloğunda PRA raporu görülmedi, bilinen bir Python istemcisi de yok.
:::
