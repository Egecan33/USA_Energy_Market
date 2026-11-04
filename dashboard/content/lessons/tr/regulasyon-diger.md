---
id: regulasyon-diger
track: rezerv
title: "NYISO, MISO ve SPP'de regülasyon"
minutes: 20
status: taslak
as_of: 2026-11-01
labs: []
sources:
  - title: "18 CFR 35.28, compensation for frequency regulation service"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(8)"
  - title: "FERC Order No. 755, Docket RM11-7-000, 76 FR 67260, 2011-10-31, yürürlük 2011-12-30"
    url: "https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf"
    section: "76 FR 67270"
  - title: "NYISO Market Services Tariff (MST), Rate Schedule 3, sayfalar yürürlük 2026-09-16"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "2.18 (Regulation Movement, Regulation Movement Multiplier), 15.3.4.1, 15.3.5.1, 15.3.5.2, 15.3.5.4.1, 15.3.5.4.2, 15.3.6.1, 15.3.7"
  - title: "MISO MS-OP-029 r59, Market Settlements 5 Minute Calculation Guide, yürürlük 2026-07-01"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.13.9, D.18, RT_ASM_EXE_DFE_DEP_MIL_HR"
  - title: "MISO MS-OP-031 r48, Post Operating Processor 5 Minute Calculation Guide, yürürlük 2026-06-01"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.9.4 ile D.9.17 arası"
  - title: "MISO BPM-002 r26, Energy and Operating Reserve Markets, yürürlük 2025-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "4.2.3.2.2, 5.2.2, 5.2.3"
  - title: "MISO Market Reports, ASM day-ahead ex post MCP, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_expost_damcp.csv"
    section: "MISO Wide, GENREGMCP, HE 1"
  - title: "MISO Market Reports, ASM real-time MCP preliminary, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_rtmcp_prelim.csv"
    section: "Miso-Wide, GENREGMCP ve REGMILEAGEMCP, HE 1"
  - title: "SPP Integrated Marketplace Protocols, Revision 120, 2026-10-16"
    url: "https://www.spp.org/Documents/78065/Integrated%20Marketplace%20Protocols%20120.zip"
    section: "4.1.5, 4.2.2.1.2, 4.2.2.1.4, 4.5.3.2, 4.5.5, 8.2.5"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-17"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "2.6.4, 2.7.4"
  - title: "SPP Markets Public Data Guide and Samples v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-MCP, RTBM-MCP, Regulation Clearing, MILEAGE_FACTOR"
  - title: "gridstatus nyiso.py (ikincil kaynak, veri seti adları)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/nyiso.py"
    section: "damasp, rtasp"
quiz:
  - q: "NYISO'da 30 MW gün öncesi ve 30 MW gerçek zamanlı program var. Gün öncesi fiyat $14, gerçek zamanlı fiyat $12. KPI 0.80, aralık 300 saniye. Performance charge kaç dolar?"
    choices:
      - "$6.60"
      - "$7.00"
      - "$7.70"
      - "$92.40"
    answer: 2
    why: "Gün öncesinde kapsanan MW için fiyat max(14, 12) = 14'tür. Charge: 0.20 × 30 × 1.1 × 14 × 300/3600 = $7.70. $6.60 gerçek zamanlı fiyatı kullanır. $7.00, 1.1 çarpanını unutur. $92.40 ise süre çarpanını unutur."
  - q: "MISO'da bir kaynak saatin 12 aralığının hepsinde 20 MW regülasyonda. Aylık deploy ratio 0.50. TARGET_REG_MIL her aralıkta 13. RT_REG_MIL_MCP $1.00 ve her aralıkta aynı. Saatin RT_ADD_REG_MIL_AMT değeri kaç?"
    choices:
      - "$3.00"
      - "$36.00"
      - "$120.00"
      - "$156.00"
    answer: 1
    why: "Taban hareket 20 × 0.50 = 10. Her aralıkta fazlalık 13 − 10 = 3. Saatte 36. Bu kalem 12'ye bölünmez, tutar 36 × $1.00 = $36.00. $3.00 fazladan 12'ye böler. $156.00 tabanı düşmez: MISO hareketin tamamını değil, tabanın üstünü öder."
  - q: "MISO'da bir aralıkta DESIRED_MIL 10, ACT_MIL 6.5. RT_BI_RR 5 MW/dk, ortalama base point 300 MW. Failure Mileage Performance Test sonucu ne?"
    choices:
      - "Kalır, çünkü 6.5, 10'un yüzde 70'inin altında"
      - "Geçer: MIL_TOL 4 MW, 6.5 > 10 − 4 = 6"
      - "Kalır: FOLLOW_PER 0.65, yani ceza yüzde 35"
      - "Geçer, çünkü test yalnız saatlik yapılır"
    answer: 1
    why: "Test iki şarttan birini ister. Yüzde 70 şartı 7'yi ister ve sağlanmaz. Tolerans şartı: MIL_TOL = min(1.5 × 5, max(4, 3)) = 4, eşik 6, 6.5 > 6 sağlanır. Küçük hareketlerde sabit 4 MW tolerans belirleyici olur. Test aralık bazındadır, saatlik bayrak art arda dört aralıktan doğar."
  - q: "SPP'de bir aralıkta RT Reg-Up 18 MW, mileage factor 0.6, mileage MCP $1.20. Instructed mileage 14, actual mileage 12.7, tolerans yüzde 10. Excess mileage ödemesi kaç dolar?"
    choices:
      - "$0.19"
      - "$0.32"
      - "$1.40"
      - "$3.84"
    answer: 1
    why: "Eşik 0.90 × 14 = 12.6. 12.7 eşiğin üstünde, bu yüzden settled mileage actual değil instructed olur: 14. Expected 18 × 0.6 = 10.8. Fazlalık 3.2. Ödeme 3.2 × 1.20 / 12 = $0.32. $0.19 actual değeri kullanır. $3.84 ise 12'ye bölmeyi unutur."
  - q: "SPP'de takas olan Reg-Up kuyruğu: A 40 MW $0.80, B 30 MW $1.20, C 30 MW $2.00. Deployment önceliği eşit. Mileage factor 0.6. RTBM mileage MCP kaç?"
    choices:
      - "$0.80"
      - "$1.20"
      - "$1.33"
      - "$2.00"
    answer: 1
    why: "Expected marginal MW, toplam takas × factor = 100 × 0.6 = 60 MW. Kuyrukta 60. MW, B'nin bloğuna düşer, MCP $1.20 olur. En yüksek teklif ($2.00) yalnız beklenen deployment takas olan MW'ı aşınca devreye girer. MISO'da ise hep en yüksek teklif fiyatı belirler."
---

Regulation (frekans regülasyonu), kaynağın operatörden gelen AGC sinyalini saniyeler içinde izlediği hizmettir. AGC (automatic generation control), kaynağı yukarı ve aşağı oynatan otomatik kontrol sinyalidir. FERC Order 755 (2011) kendi onayladığı ISO ve RTO'lardan iki parçalı ödeme ister: kapasiteye bir ödeme, harekete bir ödeme. Kural denklem vermez. Bu yüzden NYISO, MISO ve SPP aynı şartı üç farklı hesapla karşılar. Bu farklar para demektir. NYISO talimat verdiği hareketin tamamını öder ve kötü takibi 1.1 katla geri alır. MISO ve SPP beklenen hareketi kapasite teklifinin içine gömer, sonra yalnız beklenenden sapmayı uzlaştırır. Bu piyasalarda bir bataryanın gelirini fiyat serisinden okuyamazsın. PJM'in formülünü de taşıyamazsın. PJM hesabı "Regülasyon ödemesi: Order 755 ve PJM" dersindedir.

## Nasıl çalışır

### Ortak şart

18 CFR 35.28(g)(8) ödemenin fiilen verilen hizmete dayanmasını ister. Ödemede marjinal birimin opportunity cost'unu içeren bir capacity payment ve sinyali doğru izlerken verilen hizmet miktarını yansıtan bir payment for performance bulunur. Üç piyasanın cevabı üç soruda ayrılır:

1. Hareket fiyatını kim belirler?
2. Hareket nasıl ölçülür: istenen mi, fiili mi?
3. Kötü takibin bedeli nedir?

### NYISO: hareketin tamamı ödenir, kusur 1.1 katla döner

1. **Teklif.** Kaynak iki teklif verir: Regulation Capacity Bid ve Regulation Movement Bid.
2. **Fiyat.** SCUC gün öncesi için saatlik, RTD gerçek zaman için aralık bazında çalışır. SCUC birim taahhüt modeli, RTD beş dakikalık sevk modelidir. Modelin regülasyon kısıtındaki shadow price (kısıtın bir MW gevşemesinin değeri) vazgeçilen enerji ve rezerv marjını da içerir. Regulation Capacity Market Price, bu shadow price eksi marjinal kaynağın movement teklifi çarpı Regulation Movement Multiplier'dır.
3. **Neden çıkarma var.** Shadow price hareket maliyetini de taşır, hareket ayrıca ödenir. Çıkarma aynı doları iki kez ödememek içindir. Bu cümle bizim okumamızdır, tarife gerekçe yazmaz.
4. **İki aşamalı uzlaştırma.** Gün öncesi programı gün öncesi fiyatla ödenir. Gerçek zamanlı sapma gerçek zamanlı fiyatla ödenir ya da tahsil edilir.
5. **Hareket ödemesi.** Her RTD aralığında fiyat, talimat edilen hareket ve performans çarpanı çarpılır. Hareketin ölçüsü fiili değil, AGC'nin istediğidir.
6. **Performance charge.** Performans çarpanı 1'in altındaysa kaynak ayrıca bir charge öder. Bu charge kapasite fiyatının 1.1 katı üzerinden işler. Yani kaynak kaybettiği gelirden fazlasını geri öder.
7. **Enerji.** Regülasyon veren bir Generator enerji ödemesini fiili enerji ile AGC Base Point'in küçüğü üzerinden alır. Limited Energy Storage Resource net MWh çarpı saatin zaman ağırlıklı LBMP'sini alır (15.3.6.1). LBMP, NYISO'nun LMP için kullandığı addır.

### MISO: beklenen hareket teklifte, fark uzlaştırmada

1. **Teklif.** Kaynak bir Regulating Capacity Offer ve bir Regulating Mileage Offer verir. Regulating Reserve Offer aralığı 0 ile 500 dolardır.
2. **Takas teklifi.** Motor iki teklifi birleştirir: kapasite teklifi artı Regulation Deployment Factor çarpı mileage teklifi. Factor her ay güncellenir. Böylece beklenen hareket maliyeti takasa girer.
3. **İki fiyat.** Regulating Reserve MCP (market clearing price) gün öncesi ve gerçek zamanda çıkar. Regulation Mileage MCP "ONLY for the Real-Time market" çıkar. Bu fiyat, uygun takas olan kaynakların en yüksek mileage teklifidir.
4. **Kapasite uzlaştırması.** Gün öncesi MW gün öncesi MCP ile ödenir. Gerçek zamanda yalnız fark, beş dakikalık aralıklarla ödenir ya da tahsil edilir.
5. **Taban hareket.** Her aralıkta RT regülasyon MW'ı aylık deploy ratio ile çarpılır. Bu taban zaten kapasite fiyatı içinde sayılır, ayrı ödeme almaz.
6. **Fark.** Target Regulating Mileage tabanı aşarsa fazlası mileage MCP ile ödenir. Tabanın altında kalırsa eksik kısım (undeployed mileage) aynı fiyattan tahsil edilir. Bu tahsilat kaynağı teklif maliyetinin altına düşürürse make-whole ödemesi devreye girer.
7. **Test.** Failure Mileage Performance Test fiili hareketi istenen hareketle karşılaştırır. Art arda dört aralık kalırsa saatlik bayrak yanar ve o saatin ek mileage ödemesinin tamamı geri alınır.

### SPP: iki yön, iki ürün, fiili telemetri

1. **İki ürün.** Regulation-Up ve Regulation-Down ayrı üründür. Her birinin kendi kapasite MCP'si ve mileage MCP'si vardır. Reg-Up fiyatı rezerv basamaklarının shadow price toplamıdır. Reg-Down bu basamakların dışındadır. Basamak mantığı "MISO, NYISO, SPP: rezerv talep eğrileri" dersindedir. PJM'in 2026-12-01 için planladığı ayrı yukarı ve aşağı piyasa SPP'de zaten vardır.
2. **Teklif.** Regulation-Up Service Offer, Regulation-Up Offer artı Mileage Offer çarpı Mileage Factor'dır. Regulation teklif tavanı 500 dolardır, mileage teklifinin tabanı sıfırdır (8.2.5).
3. **Factor.** SPP her ay, günün her saati için ayrı bir factor yayımlar. Yani 24 değer vardır. Veri önceki aydan gelir, yayın yeni aydan en az 7 gün öncedir.
4. **Mileage fiyatı.** Takas olan MW'lar önce deployment önceliğine, sonra mileage teklifine göre sıraya dizilir. Toplam takas MW'ı çarpı factor kadar ilerlenir. Oraya düşen kaynağın teklifi RTBM mileage MCP olur. RTBM, SPP'nin beş dakikalık gerçek zamanlı piyasasıdır.
5. **Ölçüm.** Her 4 saniyede telemetri okunur. Çıkıştan enerji rampı ve contingency reserve rampı düşülür. Kalan hareket regülasyona yazılır. Talimatın ters yönündeki hareket negatif sayılır. Aralık toplamı sıfırın altına inmez.
6. **Uzlaştırma.** Expected mileage, takas MW'ı çarpı factor'dır. Settled mileage tolerans içindeyse instructed değerdir, dışındaysa actual değerdir. Fazlalık mileage MCP ile ödenir, eksiklik aynı fiyatla tahsil edilir. Mileage'ın kendi make-whole kalemleri vardır: `RegUpMileMwp5minAmt` ve Reg-Down karşılığı (Kılavuz 2.7.27, 2.7.28). Regulation marjı, mileage teklifinin üstünde fiyatlanan unused mileage tahsilatını ya da teklifin altında fiyatlanan excess mileage maliyetini karşılamıyorsa kaynağa kredi verir. Bu ders hesabını işlemez.

### Tarih ve kapsam

Kural metinleri 2026-11-01 itibarıyla okunan sürümlerdir: NYISO sayfaları yürürlük 2026-09-16, MISO MS-OP-029 r59 yürürlük 2026-07-01, MS-OP-031 r48 yürürlük 2026-06-01, BPM-002 r26 yürürlük 2025-09-30, SPP Protocols v120 2026-10-16, SPP Kılavuz 3.1 2026-09-17. ISO-NE ve CAISO regülasyon kuralları okunamadı. ERCOT için birincil metin yok. Bu üçü burada yok. 2026-11-04'te SPP Kılavuz 2.6.4, 2.7.4, 2.7.27 ve 2.7.28, Protocols 4.5.3.2(3), MS-OP-031 r48 D.9.4 ile D.9.17 arası, MS-OP-029 r59 D.24.2 ve MST 15.3.6.1 ile 15.3.7 metinden yeniden okundu; dersteki formüller ve terimler onlarla örtüşür. Regulation Mileage Operating Tolerance'ın değeri SPP tarifesinin Attachment AE ekindedir ve okunmadı, bu yüzden örnekteki yüzde 10 bir varsayımdır.

## Hesap

### NYISO

::: formul
$$P^{cap}=SP^{Reg}-Bid^{Move}_{m}\cdot MM,\qquad P^{Move}_i=Bid^{Move}_{m,i}$$

$$Pay^{DA}=P^{cap,DA}\cdot Q^{DA},\qquad Bal_i=(Q^{RT}_i-Q^{DA})\cdot P^{cap,RT}_i\cdot\frac{S_i}{3600}$$

$$Pay^{Move}_i=P^{Move}_i\cdot Move_i\cdot K_{PI,i},\qquad K_{PI,i}=\frac{PI_i-PSF}{1-PSF}$$

$$Charge_i=\Big[(1-K_{PI,i})\,RTRinc_i\,(-1.1)\,P^{RT}_i+(1-K_{PI,i})\,(RTRcap_i-RTRinc_i)\,(-1.1)\max(P^{DA},P^{RT}_i)\Big]\frac{S_i}{3600}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $SP^{Reg}$ | Regülasyon kısıtının shadow price'ı, vazgeçilen enerji ve rezerv marjı dahil | $/MW | MST 15.3.4.1, 15.3.5.1 |
| $Bid^{Move}_{m}$ | Marjinal kaynağın movement teklifi | $/ΔMW | MST 15.3.4.1 |
| $MM$ | Regulation Movement Multiplier. Saatlik kapasite ile AGC'nin talimat ettiği hareket arasındaki tarihsel ilişkiden gelir | ΔMW/MW | MST 2.18 |
| $P^{cap}$ | Regulation Capacity Market Price | $/MW | MST 15.3.4.1 |
| $P^{Move}_i$ | Real-Time Regulation Movement Market Price | $/ΔMW | MST 15.3.5.1 |
| $Q^{DA}$, $Q^{RT}_i$ | Gün öncesi ve gerçek zamanlı kapasite programı | MW | MST 15.3.5.2 |
| $Move_i$ | Talimat edilen hareket. Altı saniyelik enerji değişiminin mutlak değeri | ΔMW | MST 2.18 |
| $PI_i$ | Performans endeksi. ISO Procedures tanımlar | 0 ile 1 | MST 15.3.5.4.1 |
| $PSF$ | Payment scaling factor. Başlangıçta sıfır. Sistem uyumu bozulursa yükselir | birimsiz | MST 15.3.5.4.1 |
| $K_{PI,i}$ | Performans çarpanı | birimsiz | MST 15.3.5.4.1 |
| $RTRcap_i$ | Gerçek zamanda seçilen regülasyon kapasitesi | MW | MST 15.3.5.4.2 |
| $RTRinc_i$ | Bunun gün öncesini aşan kısmı | MW | MST 15.3.5.4.2 |
| $S_i$ | Aralıktaki saniye | s | MST 15.3.5.4.2 |

Tarife 15.3.5.2 dengeleme tutarını fiyat çarpı fark diye yazar, süre çarpanını yazmaz. Fiyat saatlik olduğu için formüle $S_i/3600$ ekledik. Bu bizim okumamızdır.

$PSF$ sıfırdan yükselirse çarpan sertleşir. Örnek: $PI=0.90$ ve $PSF=0.20$ için $K_{PI}=0.70/0.80=0.875$.

### MISO

::: formul
$$Offer^{Reg}_r=Offer^{cap}_r+f\cdot Offer^{mile}_r,\qquad \mathrm{MCP}_{RegMile}=\max_{r\in\text{uygun takas}}Offer^{mile}_r$$

$$\mathrm{MCP}_{REG}=OR+RS+RR+GOR+GRS$$

$$\mathrm{RT\_REG\_AMT}=\sum_{i}\frac{(\mathrm{RT\_SET\_REG\_MW}_i-\mathrm{DA\_SET\_REG\_VOL})\cdot\mathrm{RT\_REG\_MCP}_i}{12}$$

$$\mathrm{INST\_REG\_MIL}_i=\max(\mathrm{INST\_TOT\_MIL}_i-\mathrm{INST\_ENG\_MIL}_i,\ 0),\qquad \mathrm{TARGET\_REG\_MIL}_i=\min(\mathrm{INST\_REG\_MIL}_i,\ \mathrm{DESIRED\_MIL}_i)$$

$$\mathrm{ADD\_REG\_MIL\_VOL}_i=\max(\mathrm{TARGET\_REG\_MIL}_i-\mathrm{RT\_SET\_REG\_MW}_i\cdot R,\ 0)$$

$$\mathrm{REG\_MIL\_UNDP\_VOL}_i=\max(\mathrm{RT\_SET\_REG\_MW}_i\cdot R-\mathrm{TARGET\_REG\_MIL}_i,\ 0)$$

$$\mathrm{RT\_ADD\_REG\_MIL\_AMT}=\sum_i\mathrm{ADD\_REG\_MIL\_VOL}_i\cdot\mathrm{RT\_REG\_MIL\_MCP}_i$$

$$\mathrm{REG\_MIL\_UNDP\_AMT}=\sum_i\mathrm{REG\_MIL\_UNDP\_VOL}_i\cdot\mathrm{RT\_REG\_MIL\_MCP}_i$$

$$\mathrm{RT\_ASM\_REG}_{CPN}=-\mathrm{RT\_REG\_AMT}-\mathrm{RT\_ADD\_REG\_MIL\_AMT}+\mathrm{REG\_MIL\_UNDP\_AMT}-\mathrm{RT\_MIL\_TOT\_MWP}$$
:::

Test formülleri aralık bazındadır:

::: formul
$$\text{Geçer}\iff \mathrm{ACT\_MIL}_i>0.7\cdot\mathrm{DESIRED\_MIL}_i\ \ \text{ya da}\ \ \mathrm{ACT\_MIL}_i>\mathrm{DESIRED\_MIL}_i-\mathrm{MIL\_TOL}$$

$$\mathrm{MIL\_TOL}=\min\big(1.5\cdot\mathrm{RT\_BI\_RR},\ \max(4\text{ MW},\ 0.01\cdot\mathrm{AVG\_BP})\big)$$

$$\mathrm{FOLLOW\_PER}_i=\max\Big(\min\big(\tfrac{\mathrm{ACT\_MIL}_i}{\mathrm{DESIRED\_MIL}_i},1\big),0\Big),\qquad \mathrm{MIL\_CHARGE\_AMT}_i=\mathrm{RT\_REG\_MIL\_MCP}_i\cdot\mathrm{ADD\_REG\_MIL\_VOL}_i\cdot(1-\mathrm{FOLLOW\_PER}_i)$$

$$\mathrm{RT\_ASM\_EXE\_DFE\_DEP\_MIL\_HR}=\sum\mathrm{RT\_ADD\_REG\_MIL\_AMT}\cdot\mathrm{FMPTF\_HRLY}+\sum\mathrm{MIL\_CHARGE\_AMT}\cdot(1-\mathrm{FMPTF\_HRLY})$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $f$ | Regulation Deployment Factor. Aralık başına ortalama deployed mileage ile takas kapasitesi oranı, 12 ile saate çevrilir. Aylık | ΔMW/MW, saatlik | BPM-002 4.2.3.2.2 |
| $R$ | `REG_MIL_DPL_RATIO`. Target mileage ile RT regülasyon MW'ının aralık başına market-wide ortalaması. Önceki ayın 15'inden bu ayın 15'ine çalışılır | ΔMW/MW, aralık | MS-OP-031 D.9.11 |
| $Offer^{cap}$ | Regulating Capacity Offer | $/MWh | BPM-002 4.2.3.2.2 |
| $Offer^{mile}$ | Regulating Mileage Offer | $/MW hareket | BPM-002 4.2.3.2.2 |
| $OR, RS, RR$ | Operating Reserve, Regulating artı Spinning ve Regulating Reserve kısıtlarının shadow price'ı | $/MW | BPM-002 5.2.3 |
| $GOR, GRS$ | Üretime dayalı asgari kısıtların shadow price'ı | $/MW | BPM-002 5.2.3 |
| `RT_SET_REG_MW` | Aralıkta takas olan regülasyon | MW | MS-OP-029 D.18.1 |
| `DA_SET_REG_VOL` | Saatin gün öncesi regülasyonu | MW | MS-OP-029 D.18.1 |
| `RT_REG_MCP` | Gerçek zamanlı Regulating Reserve MCP | $/MWh | MS-OP-029 D.18.1 |
| `RT_REG_MIL_MCP` | Gerçek zamanlı mileage MCP | $/MW | MS-OP-029 D.18.1 |
| `INST_TOT_MIL`, `INST_ENG_MIL` | Ramped setpoint'in toplam hareketi ve enerji ile contingency yüzünden olan kısmı | MW | MS-OP-031 D.9.5 |
| `DESIRED_MIL` | Kaynağın aralık başındaki telemetriden, kendi ramp hızıyla yapabileceği hareket | MW | MS-OP-031 D.9.4 |
| `ACT_MIL` | Setpoint'e doğru hareket pozitif, aksi negatif. 4 saniyelik telemetri, ICCP gecikmesi düzeltilmiş | MW | MS-OP-031 D.9.7 |
| `RT_BI_RR` | Kaynağın ramp hızı | MW/dk | MS-OP-031 D.9.4 |
| `AVG_BP` | Ortalama base point | MW | MS-OP-031 D.9.8 |
| `FMPTF_HRLY` | Saatlik test bayrağı. Art arda 4 aralık kalırsa 1 | 0 ya da 1 | MS-OP-031 D.9.9 |
| `RT_MIL_TOT_MWP` | Undeployed mileage için make-whole. Potansiyel ödemenin kullanılmamış net pozitif marjı aşan kısmı | $ | MS-OP-029 D.18.2 |

Ek mileage ödemesi bir uplift havuzundan gelir: Real-Time Total Mileage Uplift (MS-OP-029 D.13.9). Test cezası aynı havuza girer. Havuzun kimlere dağıtıldığını okumadık.

### SPP

Aşağıdaki yazım Reg-Up içindir. Reg-Down aynı şekildedir. $t$ 4 saniyelik örnek sayacıdır. Mileage formülünün kısa yazımı bizimdir.

::: formul
$$Offer^{Svc}_r=Offer^{up}_r+F_h\cdot Offer^{mile}_r$$

$$O^{Reg}_t=O^{tele}_t-O_0-\frac{t\,\Delta E}{75}-\frac{t\,\Delta CR}{150}$$

$$M^{act}_i=\max\Big(0,\ \sum_t d_t\,(O^{Reg}_t-O^{Reg}_{t-1})\Big)$$

$$M^{set}_i=\begin{cases}M^{inst}_i & M^{act}_i\ge(1-\tau)\,M^{inst}_i\\ M^{act}_i & \text{değilse}\end{cases}$$

$$Q^{un}_i=\max(0,\ Q^{RT}_iF_i-M^{set}_i),\qquad Q^{ex}_i=\min(0,\ Q^{RT}_iF_i-M^{set}_i)$$

$$A^{un}_i=\frac{Q^{un}_iP^{mile}_i}{12},\qquad A^{ex}_i=\frac{Q^{ex}_iP^{mile}_i}{12}$$

$$\mathrm{RtRegUp5minAmt}_i=-\Big(\frac{P^{up}_i\,(Q^{RT}_i-Q^{DA})}{12}-A^{un}_i-A^{ex}_i\Big),\qquad \mathrm{DaRegUpHrlyAmt}=-P^{up,DA}\,Q^{DA}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $F_h$, $F_i$ | Regulation-Up Mileage Factor. Toplam actual mileage bölü sistem Reg-Up takası, aralıktan saate, saatten aya ortalanır. 24 değer | oran | Protocols 4.2.2.1.4, Kılavuz 2.7.4 |
| $O^{tele}_t$, $O_0$ | Telemetri çıkışı ve başlangıç çıkışı | MW | Protocols 4.5.5 |
| $\Delta E$ | Energy Dispatch Instruction değişimi. 75, beş dakikadaki 4 saniyelik örnek sayısı | MW | Protocols 4.5.5(1)(a)(i) |
| $\Delta CR$ | Contingency reserve deployment. 150, on dakikadaki örnek sayısı | MW | Protocols 4.5.5(1)(a)(ii) |
| $d_t$ | O örnekte talimatın yönü. Ters hareket negatif mileage olur | +1 ya da −1 | Protocols 4.5.5(3)(a) |
| $M^{act}_i$, $M^{inst}_i$ | Actual ve Instructed Regulation-Up Mileage | MW | Kılavuz 2.7.4 |
| $\tau$ | Regulation Mileage Operating Tolerance. Attachment AE tanımlar | yüzde | Kılavuz 2.7.4 |
| $Q^{RT}_i$, $Q^{DA}$ | RT ve gün öncesi takas Reg-Up | MW | Kılavuz 2.7.4 |
| $P^{up}_i$ | Reg-Up MCP, zonal | $/MW | Protocols 4.5.3.2 |
| $P^{mile}_i$ | RTBM Expected Regulation-Up Mileage MCP | $/MW | Protocols 4.5.3.2(3) |
| $Q^{ex}_i$ | Excess quantity. Tanım gereği negatiftir, bu yüzden formülde çıkarılınca ödeme olur | MW | Kılavuz 2.7.4 |

SPP'nin formülünde sayı pozitifse charge, negatifse kredidir. Enerji ve regülasyon talimatları zıt yönde olursa ayrı izlenir ve netleşmez. Çıkış hiç oynamasa bile mileage birikebilir (4.5.5(3)(b)). Örnekte bunu göreceksin.

Mileage MCP kuralı: beklenen deployment takas MW'ını aşmıyorsa fiyat, kuyrukta toplam takas çarpı factor noktasındaki tekliftir. Aşıyorsa takas olanların en yüksek teklifidir.

### Kıtlıkta kapasite fiyatı

Kapasite fiyatı arz kısaysa talep eğrisinden gelir.

| Piyasa | Eğri | Kaynak |
|---|---|---|
| NYISO | Saatlik hedefe göre kısalık $d$ MW: 0 ≤ d < 25 için 25 dolar, 25 ≤ d < 80 için 525 dolar, d ≥ 80 için 775 dolar. Hedefin üstü alınmaz | MST 15.3.7 |
| MISO | Regulating Reserve eğrisi: max(100 dolar, aylık ortalama Peaker Proxy Price). Regulating artı Spinning: yüzde 90 ile 100 arası 65 dolar, altı 98 dolar. MCP bu basamakların toplamıdır | BPM-002 5.2.2 |
| SPP | $P^{RegUp}=\min\big(600,\ \max[MC\cdot I_{cap},\ F^{Reg}\cdot B]\big)$. $MC\cdot I_{cap}$ marjinal kaynağın takas maliyetidir ve yalnız kapasite kıtlığında işler. $F^{Reg}$ kısalığa göre 1 ile 5 arasıdır, yüzde 90 üstünde fiyat 600 dolardır. $B$ son üç ayın tekliflerinden aylık hesaplanan Regulation Base Demand Price'tır | Protocols 4.1.5 |

### Üç piyasa ve PJM yan yana

| Soru | NYISO | MISO | SPP | PJM |
|---|---|---|---|---|
| Hareket fiyatı | Marjinal movement teklifi | Uygun takas olanların en yüksek teklifi | Beklenen hareket noktasındaki teklif | En yüksek düzeltilmiş teklif |
| Yönler | Tek ürün | Tek ürün | Up ve Down ayrı | Tek ürün, ayrım 2026-12-01 planında |
| Ödenen hareket | Talimatın tamamı | Tabanın üstü | Expected'dan sapma | Tamamı, oran üzerinden |
| Hareket ölçüsü | Talimat | Target (talimat ile yapılabilirin küçüğü) | Tolerans içinde talimat, dışında fiili | Talimat |
| Kapasiteye skor | Doğrudan yok, charge ile | Yok | Yok | Var, skorla çarpılır |
| Kusur bedeli | $(1-K)$ çarpı 1.1 çarpı fiyat | Eksik hareket, test cezası, geri alma | Eksik hareket, tolerans uçurumu | Daha az kredi, yüzde 25 altı sıfır |

::: dikkat
**MISO işareti tersine.** MISO'da pozitif tutar charge, negatif tutar kredidir. Formüldeki eksi işaretleri bu yüzdendir. `RT_ASM_REG` pozitif görünüyorsa kaynak o saat ödemiş demektir. SPP de aynı işareti kullanır. NYISO'nun performance charge'ı ise doğrudan negatif yazılır.

**12'ye bölme piyasaya göre değişir.** MISO kapasite farkını 12'ye böler, mileage tutarını bölmez. SPP ikisini de böler. Birini ötekinin kuralıyla hesaplarsan mileage geliri 12 kat kayar.

**$f$ ile $R$ aynı sayı değildir.** MISO'nun Deployment Factor'ü saatliktir, deploy ratio aralık başınadır. BPM-002'ye göre factor aralık ortalamasının 12 katıdır. Takas teklifine $f$, uzlaştırmaya $R$ girer.

**NYISO'da fiyat serisi hareketi söylemez.** Yayımlanan kapasite fiyatı marjinal movement maliyeti çıkarılmış fiyattır. Kapasite ve movement fiyatını toplayıp "regülasyon fiyatı" demek yanlış olur, çünkü birimleri farklıdır.

**MISO gerçek zamanlı dosyası nihai değildir.** `asm_rtmcp_prelim` başlığı "Not settlement quality data" yazar. Saatler EST'dir, yaz saatine geçmez.
:::

## Örnek

::: ornek
**Bu bir örnektir.** NYISO bölümündeki tüm girdiler uydurmadır. MISO bölümünde yalnız üç fiyat gerçektir: 2026-10-30, HE 1 (hour ending 1, 00:00 ile 01:00 EST arası), MISO geneli. Oran, MW ve hareketler uydurmadır. SPP bölümünde yalnız Protocols'ün kendi örnekleri gerçektir, kalan girdiler uydurmadır. Hesaplar Python ile çalıştırıldı.

### NYISO: tek RTD aralığı

Girdi: 30 MW gün öncesi, $14. Gerçek zamanlı program 30 MW, fiyat $12. Movement fiyatı $0.30. Talimat edilen hareket 40 ΔMW. Aralık 300 saniye. $PI=0.90$, $PSF=0$. $MM=2$ varsayımdır.

**Adım 1. Fiyat nereden geliyor.** Shadow price 14.60 ise kapasite fiyatı $14.60-0.30\times 2=14.00$ olur. Gerçek zamanda 12.60 ise $12.60-0.30\times 2=12.00$ olur.

**Adım 2. Çarpan.** $K_{PI}=(0.90-0)/(1-0)=0.90$.

**Adım 3. Kapasite.** Aralığın değeri $30\times 14\times 300/3600=35.00$ dolar. Programlar eşit, dengeleme yok.

**Adım 4. Hareket.** $0.30\times 40\times 0.90=10.80$ dolar.

**Adım 5. Charge.** $RTRinc=0$. $(1-0.90)\times 30\times(-1.1)\times\max(14,12)\times 300/3600=-3.85$ dolar.

**Adım 6. Toplam.** $35.00+10.80-3.85=41.95$ dolar. Kusursuz takipte 47.00 dolar olurdu.

| $K_{PI}$ | Kapasite | Hareket | Charge | Net |
|---:|---:|---:|---:|---:|
| 1.0 | 35.00 | 12.00 | 0.00 | 47.00 |
| 0.9 | 35.00 | 10.80 | −3.85 | 41.95 |
| 0.7 | 35.00 | 8.40 | −11.55 | 31.85 |
| 0.5 | 35.00 | 6.00 | −19.25 | 21.75 |
| 0.0 | 35.00 | 0.00 | −38.50 | −3.50 |

Son satıra bak. Hiç izlemeyen kaynak net öder, çünkü charge kapasite değerinin 1.1 katıdır. Aynı aralıkta $K=0.9$ için charge kapasite değerinin yüzde 11'idir.

**Değişiklik: gerçek zamanda 35 MW.** Dengeleme $5\times 12\times 300/3600=5.00$ dolar. Charge iki parçadır. Fazla 5 MW gerçek zamanlı fiyatla: $0.1\times 5\times(-1.1)\times 12\times 300/3600=-0.55$. Kalan 30 MW yüksek fiyatla: $-3.85$. Toplam charge $-4.40$, net $35.00+5.00+10.80-4.40=46.40$ dolar.

### MISO: bir saat, gerçek fiyatlar

Fiyatlar: gün öncesi `GENREGMCP` $18.98, gerçek zamanlı prelim $15.47, `REGMILEAGEMCP` $0.99. Uzlaştırma aralık fiyatıyla yapılır. Burada 12 aralıkta aynı saatlik fiyatı kullanıyoruz. $R=0.25$ varsayımdır, yani $f=12\times 0.25=3$.

**Adım 1. Takas teklifi.**

| Kaynak | Kapasite | Mileage | $f$ ile toplam | Durum |
|---|---:|---:|---:|---|
| A | 12.00 | 0.50 | 13.50 | Takas |
| B | 13.00 | 0.99 | 15.97 | Takas |
| C | 9.00 | 3.50 | 19.50 | Dışarıda |

C'nin kapasite teklifi en ucuzudur ama mileage teklifi onu dışarıda bırakır. Mileage MCP takas olanların en yükseğidir: 0.99. C'nin 3.50'si fiyatı belirlemez.

**Adım 2. Kapasite.** Birim 50 MW gün öncesi, her aralıkta 40 MW gerçek zamanlı takas oldu.

- Gün öncesi kredi: $50\times 18.98=949.00$ dolar.
- $\mathrm{RT\_REG\_AMT}=12\times(40-50)\times 15.47/12=-154.70$ dolar.

**Adım 3. Taban.** $40\times 0.25=10$. Her aralıkta 10 hareket zaten kapasiteye dahildir.

**Adım 4. Durum A: taban aşıldı.** Target 10 aralıkta 11, 2 aralıkta 10. `ADD_REG_MIL_VOL` toplamı 10, `REG_MIL_UNDP_VOL` sıfır.

- Ek mileage: $10\times 0.99=9.90$ dolar.
- `RT_ASM_REG` MISO işaretiyle: $154.70-9.90=+144.80$. Yani saat bir charge'dır.
- Net: $949.00-144.80=804.20$ dolar, make-whole öncesi.

**Adım 5. Durum B: dört aralık tabanın altında.** Target 8 aralıkta 11, 4 aralıkta 9. Ek 8, undeployed 4.

- Ek mileage 7.92 dolar, undeployed 3.96 dolar.
- `RT_ASM_REG`: $154.70-7.92+3.96=+150.74$.
- Net: 798.26 dolar, make-whole öncesi.

**Adım 6. Test.** `DESIRED_MIL` 11, `ACT_MIL` 6, `RT_BI_RR` 5 MW/dk, `AVG_BP` 300 MW.

- `MIL_TOL` $=\min(7.5,\ \max(4,\ 3))=4$.
- Yüzde 70 eşiği 7.7, tolerans eşiği 7. Fiili 6 ikisini de geçemez, aralık kalır. Fiili 8 olsaydı geçerdi.
- `FOLLOW_PER` $=6/11=0.5455$.
- O aralıkta ek hacim 1 ise ceza $0.99\times 1\times 0.4545=0.45$ dolar.

Art arda dört aralık kalırsa aralık cezası düşer, saatin tüm ek mileage'ı geri alınır. Durum A'da bu 9.90 dolardır, net 794.30 dolara iner. Saatlik bayrak enerji tarafındaki deployment charge'ını da tetikleyebilir, burada saymadık.

### SPP: ölçüm, fiyat, uzlaştırma

**Adım 1. Protocols'ün örneği.** Başlangıç 100 MW, enerji talimatı +50 MW, contingency deployment 10 MW.

- Enerji rampı $50/75=0.6667$ MW/örnek. Rezerv rampı $10/150=0.0667$ MW/örnek.
- Beklenen hareket 0.7333 MW. İlk örnekte çıkış 100.9 MW.
- Regülasyon çıkışı 0.1667 MW. Protocols yuvarlayarak .16 yazar.

**Adım 2. Protocols'ün zıt talimat tablosu.** Enerji talimatı −15 MW, Reg-Up talimatı +15 MW. Çıkış 300 MW'da sabit.

| Örnek | Ramped enerji | Telemetri | Reg-Up çıkışı | Mileage |
|---:|---:|---:|---:|---:|
| 0 | 300.0 | 300 | 0.0 | 0.0 |
| 1 | 299.8 | 300 | 0.2 | 0.2 |
| 2 | 299.6 | 300 | 0.4 | 0.2 |
| 3 | 299.4 | 300 | 0.6 | 0.2 |
| 4 | 299.2 | 300 | 0.8 | 0.2 |

Dört örnekte 0.8 MW mileage birikir. Santral hiç oynamadı.

**Adım 3. Takas teklifi.** Reg-Up teklifi $9, mileage teklifi $1.20, factor 1.5: $9+1.5\times 1.20=10.80$ dolar/MW.

**Adım 4. Mileage MCP.** Takas olan kuyruk A 40 MW $0.80, B 30 MW $1.20, C 30 MW $2.00. Deployment önceliği eşit.

- Factor 0.6: beklenen 60 MW, takas 100 MW'ın içinde. 60. MW B'dedir, MCP 1.20.
- Factor 1.5: beklenen 150 MW, takası aşar. En yüksek teklif çalışır, MCP 2.00.

**Adım 5. Uzlaştırma, tek aralık.** Gün öncesi 20 MW, RTBM 18 MW, Reg-Up MCP $12, mileage MCP $1.20, factor 0.6, instructed 14, tolerans yüzde 10 (varsayım). Expected $18\times 0.6=10.8$. Tolerans eşiği $0.90\times 14=12.6$. Kapasite farkı $12\times(18-20)/12=-2.00$ dolar.

| Actual | Settled | Excess | Unused | Mileage tutarı | Formül sonucu | Kaynağa etkisi |
|---:|---:|---:|---:|---:|---:|---:|
| 13.00 | 14.00 | −3.20 | 0.00 | 0.32 ödeme | +1.68 | −1.68 |
| 12.60 | 14.00 | −3.20 | 0.00 | 0.32 ödeme | +1.68 | −1.68 |
| 12.59 | 12.59 | −1.79 | 0.00 | 0.18 ödeme | +1.82 | −1.82 |
| 11.00 | 11.00 | −0.20 | 0.00 | 0.02 ödeme | +1.98 | −1.98 |
| 9.00 | 9.00 | 0.00 | 1.80 | 0.18 tahsil | +2.18 | −2.18 |

12.60 ile 12.59 arasındaki sıçramaya bak. 0.01 MW'lık fark settled mileage'ı 1.41 MW düşürür. Tolerans bir uçurumdur.
:::

## Veride nerede görürsün

::: veri
**MISO.** Marketreports dosyaları giriş istemez. Gün öncesi `YYYYMMDD_asm_expost_damcp.csv`, gerçek zamanlı `YYYYMMDD_asm_rtmcp_prelim.csv`. Sütunlar: düğüm ya da zone, `MCP Type`, sonra `HE 1` ile `HE 24`, EST. Regülasyon satırları `GENREGMCP`, `DEMREGMCP`, `SERREGMCP`. `REGMILEAGEMCP` yalnız gerçek zamanlı dosyadadır. 2026-10-30 için `asm_rtmcp_final` 404 döndü, nihai dosya sonra gelir. Örnekteki 18.98, 15.47 ve 0.99 bu dosyalardan okundu, 2026-11-01'de yeniden kontrol edildi. Offer dosyaları `_asm_da_co.zip` ve `_asm_rt_co.zip` 90 gün gecikmelidir. Kaynak bazındaki `RT_ASM_REG` ve `RT_ASM_EXE_DFE_DEP` settlement statement kalemleridir, yani kamu dosyası değildir. Aylık `REG_MIL_DPL_RATIO` MISO sitesinde yayımlanır, sayfasını bulamadık.

**SPP.** Marketplace portal'ında `DA-MCP` ve `RTBM-MCP`, Reserve Zone bazında, saatlik ve 5 dakikalık. `MILEAGE_FACTOR.csv` 24 saatlik factor'ü taşır ve yerinde üzerine yazılır, yani geçmişi kendin saklamalısın. Data Guide v36 (2026-09-17) gün öncesi ve RTBM için Regulation Clearing raporları ekledi. `Regulation Performance by MP` katılımcı adlarını maskeler. `RtRegUp5minAmt`, `RtRegUpExcessMile5minAmt` gibi kalemler settlement tarafındadır. Yazım sırasında `portal.spp.org` zaman aşımına uğradı, sütun adlarını okumadık.

**NYISO.** Veri setleri `damasp` (gün öncesi, saatlik) ve `rtasp` (gerçek zamanlı, 5 dakikalık). Ad bilgisi ikincil kaynaktandır. Yazım sırasında `mis.nyiso.com` erişilemedi, bu yüzden sütunları test etmedik. $MM$ ve kaynak bazında $PI$ için kamu serisi bulamadık.
:::
