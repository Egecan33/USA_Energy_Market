---
id: regulasyon-pjm
track: rezerv
title: "Regülasyon ödemesi: Order 755 ve PJM"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "18 CFR 35.28, compensation for frequency regulation service"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(8)"
  - title: "FERC Order No. 755, Docket RM11-7-000, 76 FR 67260, 2011-10-31, yürürlük 2011-12-30"
    url: "https://www.govinfo.gov/content/pkg/FR-2011-10-31/pdf/2011-27622.pdf"
    section: "76 FR 67262, 67270"
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "3.1, 3.2.2 to 3.2.8, 3.4 to 3.8.1, 3.10"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "4.2, 4.3"
  - title: "PJM Manual 12: Balancing Operations, Rev. 58, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m12.pdf"
    section: "4.3.3, 4.4.4, 4.4.5, PDF s. 40, 46-48"
  - title: "PJM, Regulation Up & Down Effective Megawatt Requirement Definition (2026-01-27)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-up-and-down-effective-megawatt-requirement-definition.pdf"
    section: "Talep tablosu, yıllık gözden geçirme"
  - title: "PJM, Regulation Up/Down Opportunity Cost Calculation Review in LPC Pricing (2026-11-05)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-up-down-opportunity-cost-calculation-review-in-lpc-pricing.pdf"
    section: "Bölüm 1 ve 2, denklem 1 ile 6, senaryo 2.4"
  - title: "PJM, Tracking Ramp-Limited Desired Megawatt at LMP (2025-09)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/trld-megawatt-at-lmp-for-non-hydro-regulation-opportunity-cost-calculation.pdf"
    section: "Bölüm 2 ile 5, s. 1-3"
  - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q2-som-pjm-sec10.pdf"
    section: "Regulation, s. 2, 665, 731, 735, 737"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec10.pdf"
    section: "Regulation, Phase 2 değerlendirmesi, s. 713"
  - title: "Monitoring Analytics, PJM State of the Market 2025, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec10.pdf"
    section: "s. 2, 621-622"
  - title: "PJM Regulation Redesign Phase 2 FAQ (2026-07-13)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/ancillary/regulation-redesign-phase-2-faqs.pdf"
    section: "Soru 1, 23, 33, 44, 54-57, 67"
  - title: "PJM Data Miner 2 Release Notes"
    url: "https://www.pjm.com/markets-and-operations/etools/data-miner-2/data-miner-2-release-notes.aspx"
    section: "Release 25.09 ve 26.12"
  - title: "PJM Markets Gateway araç sayfası"
    url: "https://www.pjm.com/markets-and-operations/etools/markets-gateway"
    section: "Regulation Redesign Phase 2 schema, 2026-09-23"
  - title: "gridstatus pjm.py (ikincil kaynak, alan adları)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py"
    section: "reserve_market_results"
quiz:
  - q: "İki kaynak aynı RegUp requirement'ı için yarışıyor. Mileage teklifi ve LOC ikisinde de sıfır. A: capability offer $18, tarihsel skor 0.95. B: capability offer $16, tarihsel skor 0.80. Sıralamada kim önde?"
    choices:
      - "B önde, çünkü teklifi daha düşük"
      - "A önde: düzeltilmiş teklifi $18.947, B'ninki $20.000"
      - "Eşitler, çünkü uniform fiyat ikisine de aynı"
      - "B önde: düzeltilmiş teklifi $12.800, A'nınki $17.100"
    answer: 1
    why: "PJM teklifi skora böler, çarpmaz. 18/0.95 = 18.947 ve 16/0.80 = 20.000. Düşük skorlu kaynak bir effective MW için daha çok MW vermek zorunda, bu yüzden effective MW başına pahalı kalır."
  - q: "Bir aralıkta RMCP $80. Marjinal kaynağın düzeltilmiş mileage teklifi $0.50. Takas olan başka bir kaynağın düzeltilmiş mileage teklifi $2.00 ve bu en yükseği. RMCCP kaç?"
    choices:
      - "$79.50"
      - "$80.00"
      - "$78.00"
      - "$82.00"
    answer: 2
    why: "RMMCP takas olan kaynaklar içindeki en yüksek düzeltilmiş mileage teklifidir, marjinal kaynağınki değil. Yani RMMCP = $2.00. RMCCP artık kalan paydır: 80 - 2 = $78.00. Bu sayı kimsenin teklifi değildir."
  - q: "100 MW atanan bir kaynak için bir aralık: PS 0.90, RMCCP $60, RMMCP $3, mileage oranı 1.2. Bu beş dakikanın kredisi kaç dolar?"
    choices:
      - "$530.00"
      - "$477.00"
      - "$472.50"
      - "$5,724.00"
    answer: 1
    why: "Kapasite: 100 × 0.90 × 60 / 12 = $450. Mileage: 100 × 0.90 × 1.2 × 3 / 12 = $27. Toplam $477. $530 skoru unutur. $472.50 oranı unutur. $5,724 ise 12'ye bölmeyi unutur; fiyat saatlik, aralık beş dakikadır."
  - q: "AReg 10 MW. Kaynak her örnekte sinyalden 2.5 MW sapıyor. Birinci aralıkta ortalama mutlak sinyal 10 MW, ikincisinde sıfıra yakın. PS değerleri ne olur?"
    choices:
      - "İkisi de 0.75, çünkü hata aynı"
      - "0.75 ve 0.50: hata aynı, ama payda sinyalin büyüklüğüne bağlı"
      - "0.75 ve 1.00: sinyal yoksa hata sayılmaz"
      - "0.50 ve 0.75: büyük sinyalde hata daha ağır sayılır"
    answer: 1
    why: "Payda 0.5 × ortalama sinyal + 0.5 × AReg. Birincide 2.5/10 = 0.25 hata, PS 0.75. İkincide 2.5/5 = 0.50 hata, PS 0.50. IMM'nin itirazı tam burada: aynı davranış, sinyale göre farklı skor."
  - q: "Pool-scheduled bir kaynağın yalnız RegUp ataması var ve beş dakikalık PS değeri 0.24. RMCCP yüksek ve o aralıkta opportunity cost büyük. Bu aralıkta ne alır?"
    choices:
      - "Kredinin yüzde 24'ünü alır, LOC kredisi tam ödenir"
      - "Kapasite kredisi sıfırdır, mileage ve LOC ödenir"
      - "Kredi ve LOC sıfırdır: yüzde 25'in altında bu aralık için ödeme yok"
      - "Saatlik ortalama skora bakılır, tek aralık sonucu değiştirmez"
    answer: 2
    why: "Tek üründe yüzde 25'in altında kredi de LOC da sıfırdır. Örnekte R1 için PS 0.25 $314.54 getirir, PS 0.24 sıfır. Skor sürekli olsa da altta bir uçurum var ve bu uçurum beş dakikalıktır. İki ürün birden atanmışsa LOC testi iki skorun MW ağırlıklı ortalamasına bakar."
---

Regulation, frekansı saniyeler içinde dengede tutan hizmettir. Kaynak sabit üretmez, operatörün kontrol sinyalini izleyerek yukarı ve aşağı gider. ABD'de bu hizmetin parası iki parçadır: hazır durmanın parası ve hareketin parası. FERC Order 755 bu yapıyı 2011'de zorunlu kıldı. PJM bu hizmeti 2026-12-01'den beri iki ürün olarak alıyor: sinyalin sıfırın üstündeki kısmı için **RegUp**, altındaki kısmı için **RegDn**. Piyasa küçük ama pahalıdır. Yarım saatlik talep her ürün için 550 ile 750 effective MW arasındadır. Önceki tek ürünlü tasarımda ağırlıklı takas fiyatı 2026 Ocak-Haziran döneminde $136.40/MW oldu ve sağlayıcılara $411.7M ödendi (IMM, Q2 2026). Aylık ortalamalar $96.58 (Mayıs) ile $196.42 (Şubat) arasında gezdi. Bir kaynağın geliri bu fiyattan okunmaz. Gelir üç şeye daha bağlıdır: beş dakikalık performans skoru, mileage oranı ve opportunity cost. Kural da sabit değil: PJM tasarımı 2025-10-01'de ve 2026-12-01'de değişti.

## Nasıl çalışır

### Order 755 ne ister

FERC, eyaletler arası toptan elektrik piyasalarını düzenleyen federal kurumdur. Order 755, Federal Register'da 2011-10-31'de yayımlandı ve 2011-12-30'da yürürlüğe girdi. Kuralın bugünkü yeri 18 CFR 35.28(g)(8). Kural bir denklem vermez, üç şart koyar:

1. Ödeme fiilen verilen hizmete dayanır.
2. Bir **capacity payment** vardır ve marjinal birimin opportunity cost'unu içerir.
3. Bir **payment for performance** vardır. Kaynak sinyali doğru izlerken verdiği hizmet miktarını yansıtır.

Kural FERC onaylı ISO ve RTO'lara uygulanır. ISO ve RTO, bir bölgenin iletim şebekesini ve toptan piyasasını birlikte işleten kurumlardır. Order 755 iki şeyi birden ister: iki parçalı ödeme ve ödemede doğruluk. Sözü şöyledir: "to institute a two-part payment for frequency regulation and to account for a resource's accuracy in its compensation" (76 FR 67270).

### PJM'de beş adım

Bu bölüm 2026-12-01'den beri yürürlükte olan Phase 2 kurallarını anlatır (M11 Rev. 138, M12 Rev. 58, M28 Rev. 105). PJM hâlâ iki yöne giden tek bir sinyal gönderir, ama sinyal sıfırda ikiye bölünür. RegUp kaynağı yalnız sıfırın üstünü, RegDn kaynağı yalnız altını izler. İki ürüne birden atanan kaynak sinyalin tamamını izler. Her ürünün talebi, teklifi, takası, fiyatı, skoru ve uzlaştırması ayrıdır.

1. **Teklif.** Kaynak her ürün için iki teklif verir. **Capability offer** hazır durmanın fiyatıdır, birimi dolar/MW. **Mileage offer** hareketin fiyatıdır, birimi dolar/ΔMW. PJM buna **LOC** ekler. LOC (lost opportunity cost), kaynağın regülasyon verebilmek için enerji üretimini kaydırırken kaçırdığı kârdır. Fiyat bazlı teklif ürün başına 50 dolar/MWh'yi geçemez. Maliyet bazlı teklife ürün başına en çok 6 dolar/MWh marj eklenebilir.
2. **Takas.** ASO (Ancillary Service Optimizer) yarım saat önceden regülasyon ve rezervi takas eder. Talep mevsime ve saate göre 550, 650 ya da 750 effective MW'dir ve başlangıçta RegUp ile RegDn için aynıdır. PJM bunu her ekim gözden geçirir. **Effective MW**, fiziksel MW'nin tarihsel skorla çarpılmış halidir: skoru 0.80 olan 1 MW, 0.80 effective MW sayılır. Her kaynağın toplam maliyeti tarihsel skora bölünür, sonra ucuzdan pahalıya sıralanır. Motor regülasyon ve rezervi birlikte karşılayamazsa regülasyon önceliklidir.
3. **Fiyat.** Her ürün için beş dakikada bir üç fiyat çıkar: RMCP (toplam takas fiyatı), RMMCP (mileage payı), RMCCP (capability payı). Takastaki fiyatlar bağlayıcı değildir. LOC takasta tahmindir, fiyatlamada (LPC, Locational Pricing Calculator) gerçek değer kullanılır.
4. **Kredi.** Kaynak her beş dakikada, her ürün için ayrı ayrı, atanan MW'nin o aralığın skoru ve fiyatlarıyla çarpımı kadar kredi alır. İki ürünün kredileri birlikte LOC dahil maliyetini karşılamıyorsa fark sonradan ödenir. Buna **LOC credit** denir ve uplift olarak işler. Uplift, piyasa fiyatının dışında kalan ek ödemedir. Self-scheduled kaynak bunu almaz.
5. **Maliyet.** Regülasyon maliyeti LSE'lere yazılır. LSE (Load Serving Entity), tüketiciye elektrik satan kuruluştur. Her LSE gerçek zamanlı yük payı kadar öder. Bu paya load ratio share denir. LOC credit başka türlü yazılır: onu yalnız net regülasyon alıcıları öder.

### Mileage nedir

Mileage, kontrol sinyalinin istediği hareketin mutlak toplamıdır. M11 şöyle tanımlar: tam yukarıdan tam aşağıya ve nötre dönen bir tur "four miles" eder. Normalize sinyalle 0, +1, −1, 0 yolu 1 + 2 + 1 = 4'tür.

Mileage ayrı ölçülür, çünkü net enerji hareketi göstermez. Yukarı ve aşağı hareket net enerjide birbirini siler. Mileage ise ikisini de sayar. Phase 2'den beri her ürün için, sıfırın o ürüne düşen tarafında ayrı ölçülür.

### LOC nereden gelir

Regülasyon veren üretici, enerji için en kârlı noktasında duramaz. Sinyalin etrafında gidip gelebilmek için **regulation set point** adlı bir çalışma noktasına oturur. LMP'nin isteyeceği çıkış ile bu set point arasında kalan her MW kaçan kârdır. M11 bunu geometrik bir alan olarak anlatır: LMP çizgisi ile kaynağın enerji teklif eğrisi arasında kalan alan. Bu iki yönde de olur: RegUp veren birim çoğu zaman ekonomik çıkışının altında tutulur ve kâr kaçırır. RegDn veren birim ise ekonomik çıkışının üstünde tutulabilir ve fazla enerjiyi zararına satar.

Aynı alan iki yerde kullanılır. Fiyatlamada PJM alanı atanan MW'ye ve tarihsel skora böler. Böylece RegUp ve RegDn için ayrı ayrı dolar/MW elde eder. Uzlaştırmada ise kaynak için tek alan hesaplar, bunu aralığın skoruyla çarpar ve set point'i **signal bias** kadar kaydırır. Signal bias, sinyalin o beş dakikada birimi gerçekte ne kadar ittiğidir.

2025-10-01'den beri üst sınır **Tracking Ramp-Limited Desired MW**'dir. Yani birim yalnız enerji fiyatını izleseydi kendi teklif ettiği ramp hızıyla ulaşabileceği çıkış. Bu bir gölge patikadır, birimin gerçekte ne yaptığına bağlı değildir. Regülasyonun ayırdığı ramp payı burada düşülmez. O **indirgenmiş ramp hızı** enerji sevkinde ve izlenen regulation set point'in hareketinde kullanılır.

### Tasarım ne zaman değişti

| Konu | 2025-10-01 öncesi | Phase 1, 2025-10-01 ile 2026-11-30 arası | Phase 2, 2026-12-01'den |
|---|---|---|---|
| Sinyal | RegA yavaş, RegD hızlı | Tek sinyal, tek ürün | Sıfırda bölünen tek sinyal, iki ürün (RegUp, RegDn) |
| Takas dönemi | Saat | Yarım saat | Yarım saat |
| Dönüşüm | Marginal benefit factor (MBF) ve MRTS | Yok | Yok |
| Performans | Üç eşit parça: gecikme, korelasyon, hassasiyet | Yalnız hassasiyet, M12 formülü | Aynı formül, ürün başına ayrı skor |
| LOC | Ramp takibi yok | Tracking Ramp-Limited Desired MW | Aynı takip. Fiyatlamada ürün başına, uzlaştırmada bias düzeltmeli tek alan |

İki faz da FERC'in ER24-1772-000 dosyasına dayanır: başvuru 2024-04-16, kabul 2024-06-14 (187 FERC ¶ 61,173; tarihler IMM raporundan, kararın kendisi okunmadı). Phase 2 önce 2026-10-01 için planlandı, sonra ertelendi. 2026-12-01'de devreye girdi: o gün yürürlüğe giren üç PJM el kitabı yalnız iki ürünlü piyasayı anlatır ve PJM'in açık fiyat feed'leri aynı tarihli sürümle RegUp ve RegDn'e geçti.

### İzleyicinin itirazı

IMM (Independent Market Monitor), PJM'in bağımsız piyasa izleyicisidir. Phase 1 tasarımını eskisine göre "significant improvement" sayar, ama iki itirazı var. Opportunity cost tanımı yanlış ve fiyatları etkiliyor. Performans tanımı yanlış. IMM, Phase 1'in fiyatları "significantly increasing market prices above the efficient and competitive level" durumuna getirdiğini yazar. Sonuçları "not competitive" diye niteler. Aynı rapora göre piyasa 2026'nın ilk yarısında yarım saatlerin yüzde 91.8'inde üç pivotal tedarikçi testinden (TPS) kaldı.

IMM Phase 2'ye de karşı çıktı. Tek sinyalli tek ürün önerir ve Phase 1'in sorunları düzelene kadar Phase 2'nin beklemesini istedi (Q3 2026 raporu). Phase 2 hem opportunity cost takibini hem skor formülünü korudu. Bizim okumamıza göre iki itiraz da hâlâ geçerlidir.

Bunlar bir izleyicinin görüşüdür. PJM'in karşı görüşü notlarda yok. İki itiraz bizim okumamıza göre ters yönde çalışır. LOC düzeltilirse hızlı kaynakların aldığı fiyat düşer. Performans paydası düzeltilirse yavaş ya da nötr sinyal saatlerindeki skorlar yükselir. Bu etkileri sayıya dökmedik.

## Hesap

### Order 755'in şekli

Kural denklem vermez. Bileşenleri yazarsan şuna benzer. Bu yazım bizimdir:

::: formul
$$\text{Payment}=\underbrace{P^{cap}\cdot Q}_{\text{marjinal } LOC \text{ dahil}}+\underbrace{P^{perf}\cdot M\cdot A}_{\text{mileage, accuracy}}$$
:::

### PJM: takas

Aşağıdaki her satır iki kez çalışır: bir kez RegUp, bir kez RegDn için. Formüller okunur kalsın diye ürün indisi yazılmadı.

::: formul
$$\text{Mileage}=\sum_{i=1}^{n}\lvert Reg_i-Reg_{i-1}\rvert$$

$$\mathrm{AdjCap}_r=\frac{CapOffer_r}{PS^{hist}_r},\quad \mathrm{AdjMile}_r=\frac{MileOffer_r\cdot HistMileage}{PS^{hist}_r},\quad \mathrm{AdjLOC}_r=\frac{LOC_r}{PS^{hist}_r}$$

$$Rank_r=\mathrm{AdjCap}_r+\mathrm{AdjLOC}_r+\mathrm{AdjMile}_r,\qquad EffMW_r=MW_r\cdot PS^{hist}_r$$

$$RMCP=\max_{r\in\text{cleared}}Rank_r,\quad RMMCP=\max_{r\in\text{cleared}}\mathrm{AdjMile}_r,\quad RMCCP=RMCP-RMMCP$$
:::

### PJM: opportunity cost ve ramp

M11 LOC'u geometrik bir alan olarak anlatır. Aşağıdaki integral bu alanın yazımıdır, M11'in kendi gösterimi değildir.

::: formul
$$Area_{r,t}(SP)=\int_{SP}^{D^{lmp}_{r,t}}\big(LMP_{t}-c_r(q)\big)\,dq\ \ge 0$$

$$\text{fiyatlama:}\quad \mathrm{AdjLOC}_r=\frac{Area_{r,t}(SP_{r,t})}{MW_{r,t}\cdot PS^{hist}_r},\qquad \text{uzlaştırma:}\quad OC^{intra}_{r,t}=PS_{r,t}\cdot Area_{r,t}(SP^{bias}_{r,t})$$

$$SP^{bias}_{r,t}=SP_{r,t}+MW_{r,t}\cdot b_t,\qquad 0\le b^{Up}_t\le 1,\quad -1\le b^{Dn}_t\le 0$$

$$D^{lmp}_t=D^{lmp}_{t-1}\pm 5\cdot RR^{econ},\qquad RR^{reduced}=\max\Big(0,\ RR^{econ}-\frac{AREG}{5\text{ min}}\Big)$$
:::

### PJM: performans skoru

Skor 10 saniyelik örneklerle hesaplanır ve aralık boyunca ortalanır. 10 saniyelik gecikme payı vardır: her sinyal değeri hem aynı andaki hem on saniye sonraki tepkiyle karşılaştırılır, küçük olan hata sayılır. RegUp ve RegDn'in skoru ayrıdır.

::: formul
$$\bar S=\frac1n\sum_{i=1}^{n}\lvert S_i\rvert,\qquad \varepsilon_i=\frac{\lvert R_i-S_i\rvert}{0.5\,\bar S+0.5\,AReg},\qquad PS=1-\frac1n\sum_{i=1}^{n}\varepsilon_i$$
:::

### PJM: uzlaştırma, her beş dakika

::: formul
$$C^{cap}_{r,t}=\frac{MW_{r,t}\cdot PS_{r,t}\cdot RMCCP_t}{12},\qquad C^{mile}_{r,t}=\frac{MW_{r,t}\cdot PS_{r,t}\cdot MR_t\cdot RMMCP_t}{12},\qquad MR_t=\frac{M_t}{M^{hist}}$$

$$C^{LOC}_{r,t}=\max\left(\frac{Offer^{Up}+Offer^{Dn}+OC^{intra}+OC^{shoulder}}{12}-\big(C^{Up}_{r,t}+C^{Dn}_{r,t}\big),\ 0\right),\qquad C^{p}_{r,t}=C^{cap,p}_{r,t}+C^{mile,p}_{r,t}$$
:::

Capability ve mileage kredileri ürün başına hesaplanır. LOC credit ise iki ürün için bir kez hesaplanır. Kaynak iki ürünü birden taşıyorsa $OC^{intra}$ içindeki ve yüzde 25 testindeki skor, iki skorun MW ağırlıklı ortalamasıdır:

::: formul
$$PS^{avg}=\frac{MW^{Up}\,PS^{Up}+MW^{Dn}\,PS^{Dn}}{MW^{Up}+MW^{Dn}}$$
:::

### Eski tasarım, 2025-10-01 öncesi

Bu formül artık geçerli değildir. Eski veriyi okumak için gerekir.

::: formul
$$EffMW^{RegA}=MW\cdot PS,\qquad EffMW^{RegD}=MW\cdot PS\cdot MBF$$
:::

### Terimler

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $P^{cap}$, $Q$ | Capacity fiyatı ve miktarı. Fiyat marjinal birimin opportunity cost'unu içerir | $/MW, MW | 18 CFR 35.28(g)(8) |
| $P^{perf}$, $M$, $A$ | Performans fiyatı, hareket miktarı, doğruluk | $/ΔMW, ΔMW, birimsiz | 18 CFR 35.28(g)(8) |
| $Reg_i$ | Kontrol sinyalinin $i$ anındaki değeri | MW ya da normalize | M11 Bölüm 3 |
| $CapOffer_r$ | Kaynak $r$'nin capability offer'ı | $/MW | M11 3.2.4, 3.7.1.1 |
| $MileOffer_r$ | Kaynak $r$'nin mileage offer'ı | $/ΔMW | M11 3.2.4, 3.7.1.2 |
| $HistMileage$ | Sinyal mileage'ının 30 günlük kayan günlük ortalaması | ΔMW/MW | M11 3.5, 3.7.1.2 |
| $PS^{hist}_r$ | Tarihsel skor. Çalışılan son 200 aralığın kayan ortalaması, başlangıçta qualification skoruyla karışır. Her ürün için ayrı | 0 ile 1 | M12 4.4.4 |
| $LOC_r$ | Sıralamaya giren opportunity cost tahmini | $/MW | M11 3.6, 3.7.1.3 |
| $Rank_r$ | Sıralama değeri, effective MW başına toplam maliyet | $/effective MW | M11 3.7, 3.7.1.4 |
| $MW_r$, $EffMW_r$ | Fiziksel MW ve effective MW. Effective MW 2025-10-01'den beri tüm kaynaklarda $MW\cdot PS^{hist}$ | MW | M11 3.7.2 |
| $RMCP$ | Regulation Market Clearing Price, toplam takas fiyatı | $/effective MW | M11 3.7.6 |
| $RMMCP$ | Regulation Market Mileage Clearing Price. Eski belgelerde adı RMPCP | $/effective MW | M11 3.7.6 |
| $RMCCP$ | Regulation Market Capability Clearing Price. Artık kalan paydır | $/effective MW | M11 3.7.6 |
| $Area_{r,t}$ | $t$ aralığında kaçan kâr ya da ek maliyet, alan olarak. Negatif olmaz | $/saat | M11 3.6.1, LPC belgesi |
| $SP_{r,t}$ | İzlenen regulation set point. RegUp: alt sınırdan üst sınır eksi $MW^{Up}$'a kadar. RegDn: alt sınır artı $MW^{Dn}$'den üst sınıra kadar | MW | M11 3.2.6 |
| $SP^{bias}_{r,t}$, $b_t$ | Signal bias sonrası set point ve bias katsayısı | MW, birimsiz | M28 4.2.2.1 |
| $D^{lmp}_t$ | Tracking Ramp-Limited Desired MW. Ekonomik sınırlar içinde kalır ve LMP'nin istediği çıkışta durur | MW | M11 3.6.2, TRLD belgesi |
| $LMP_t$ | Aralığın enerji fiyatı | $/MWh | M11 3.6.1 |
| $c_r(q)$ | Kaynağın $q$ MW'deki enerji teklif eğrisi | $/MWh | M11 3.6.1 |
| $RR^{econ}$, $RR^{reduced}$ | Teklif edilen ramp hızı ve regülasyon payı düşülmüş hali. İkincisi sevkte ve set point için kullanılır, $D^{lmp}$ içinde kullanılmaz | MW/dk | M11 3.6.2, 3.8.1 |
| $AReg$, $AREG$ | Atanan regülasyon | MW | M12 4.4.5 |
| $S_i$, $R_i$ | Sinyal ve tepki, 10 saniyelik örnek | MW | M12 4.4.5 |
| $n$ | Aralıktaki örnek sayısı. 10 saniyede bir, beş dakikada 30 | adet | M12 4.4.5 |
| $\bar S$ | Mutlak sinyalin ortalaması | MW | M12 4.4.5 |
| $\varepsilon_i$ | $i$ örneğinin göreli hatası | birimsiz | M12 4.4.5 |
| $PS^{avg}$ | İki ürünü birden taşıyan kaynağın MW ağırlıklı skoru | 0 ile 1 | M28 4.2.2.1 |
| $PS_{r,t}$ | Aralığın gerçek skoru. 0.25 altında o ürünün kredisi sıfırdır, tek üründe LOC credit de sıfırdır. M12'de ayrıca tarihsel skor için yüzde 40'lık bir diskalifikasyon eşiği var | 0 ile 1 | M12 4.4.4, 4.4.5, M28 4.2 |
| $MW_{r,t}$ | Aralıkta atanan MW | MW | M28 4.2 |
| $M_t$, $M^{hist}$ | Beş dakikalık istenen mileage, günlük tarihsel istenen mileage | ΔMW/MW | M28 4.2 |
| $MR_t$ | Mileage oranı | birimsiz | M28 4.2 |
| $Offer$, $OC^{intra}$, $OC^{shoulder}$ | Teklif maliyeti ve iki opportunity cost kalemi, saatlik. Shoulder kalemi atamadan önceki ve sonraki ikişer beş dakikalık aralığı kapsar. CT, depolama, rüzgâr, güneş, hibrit, dizel, nükleer ve hidro bunu almaz | $/saat | M28 4.2.2 |
| 12 | Bir saatteki beş dakikalık aralık sayısı | adet | M28 4.2 |
| $MBF$ | Marginal benefit factor, eski tasarımda RegD dönüşümü | birimsiz | IMM 2025, Section 10 |

### Piyasalar nasıl ayrılır

| Piyasa | Capacity fiyatı | Mileage fiyatı | Hareket ölçüsü | Doğruluk |
|---|---|---|---|---|
| PJM | RMCCP = RMCP − RMMCP, RegUp ve RegDn için ayrı | RMMCP, en yüksek düzeltilmiş mileage teklifi | Sinyal mileage'ı, oran üzerinden | 10 saniyelik hassasiyet skoru, beş dakikalık |
| NYISO | Shadow price eksi marjinal movement teklifi × çarpan | Marjinal movement teklifi | Altı saniyelik talimat değişimi | Performans endeksinden KPI, ayrıca 1.1 çarpanlı charge |
| MISO | Regulating Reserve MCP | `REGMILEAGEMCP`, takas olan uygun kaynakların en yüksek mileage teklifi | Deploy edilen mileage. Beklenen maliyet aylık bir deployment factor ile teklife katılır | Failure Mileage Performance Test |
| SPP | Regulation-Up ve Regulation-Down, ayrı MCP | Mileage MCP | Dört saniyelik çıkış, enerji ve rezerv rampı düşülmüş | Fiili ve talimat karşılaştırması. Attachment AE okunmadı |
| ISO-NE | Okunmadı | Okunmadı | Okunmadı | Okunmadı |
| CAISO | Okunmadı | Okunmadı | Okunmadı | Okunmadı |

Ayrıntı için "NYISO, MISO ve SPP'de regülasyon" dersine bak. ERCOT için birincil metin okunmadı. FERC kuralı FERC onaylı ISO'lara bağlanır, ERCOT'un kuralları ise Teksas komisyonundan gelir. Bu yüzden Order 755'in ERCOT'u bağlamadığını bekliyoruz, ama bunu belgeyle doğrulamadık.

"Pay for performance" her yerde aynı şey değildir. PJM'de skor capacity ve mileage'ın ikisini de çarpar, yani 0.8'lik bir aralık her şeyin yüzde 20'sini götürür. MISO'nun capacity ödemesinde böyle bir çarpan yoktur, doğruluk ayrı bir testten geçer. Bu okuma bize aittir.

PJM'in bir ayrımı daha var. PJM fiyatı effective MW başınadır, LOC'u sıralamaya katar, gerektiğinde üstüne LOC credit öder. Order 755'in kendisi bu ikili yapıyı anlatır: PJM ex ante tahmini fiyata koyar ve ex post make-whole öder (76 FR 67262). Make-whole, kaynağın maliyetini tamamlayan ek ödemedir.

::: dikkat
**RMMCP dolar bölü mileage değildir.** Teklif dolar/ΔMW'dir, ama sıralamada tarihsel mileage ile çarpılır. Çıkan RMMCP artık dolar/effective MW'dir. Bu yüzden kredide mileage'ın kendisi değil, oranı ($MR$) çarpılır. Fiyatı bir de $HistMileage$ ile çarparsan mileage'ı iki kez saymış olursun.

**RMMCP marjinal kaynaktan gelmez.** RMCP sıranın sonundaki kaynaktan gelir. RMMCP takas olanların en yüksek düzeltilmiş mileage teklifidir, yani çoğu zaman başka bir kaynaktan. RMCCP ikisinin farkıdır ve kimsenin teklifi değildir.

**Takas skoru ile ödeme skoru farklıdır.** Sıralama $PS^{hist}$ kullanır, kredi o aralığın $PS_{r,t}$ değerini kullanır. Requirement effective MW'dir, atama fiziksel MW'dir.

**$LOC_r$ ile $Area_{r,t}$ aynı birimde değildir.** Sıralamaya giren değer dolar/MW, alan dolar/saattir. PJM alanı atanan MW'ye bölerek ilkini bulur, sıralamak için bir de tarihsel skora böler.
:::

## Örnek

::: ornek
**Bu bir örnektir.** Teklifler, skorlar, tarihsel mileage ve mileage oranı uydurmadır. Yalnız 550 effective MW gerçektir (PJM'in en düşük talep seviyesi). Adım 1 ile 7 bir yarım saatin RegUp takasını yapar. RegDn aynı yoldan, kendi teklifleriyle yürür. Son üç adımda IMM'nin önceki tasarımlardan sayıları kullanılır ve orada bu belirtilir. Hesap Python ile çalıştırıldı, takas HiGHS çözücüsüyle doğrulandı. Girdi: RegUp requirement 550 effective MW, $HistMileage$ = 12 ΔMW/MW.

**Adım 1. Teklifleri düzelt ve sırala.**

| Kaynak | MW | $PS^{hist}$ | Eff. MW | Cap | Mile | LOC | AdjCap | AdjLOC | AdjMile | Rank |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 batarya | 200 | 0.95 | 190.0 | 18 | 0.10 | 0 | 18.947 | 0.000 | 1.263 | 20.211 |
| R4 hidro | 100 | 0.90 | 90.0 | 30 | 0.05 | 8 | 33.333 | 8.889 | 0.667 | 42.889 |
| R2 CT | 150 | 0.85 | 127.5 | 25 | 0.05 | 20 | 29.412 | 23.529 | 0.706 | 53.647 |
| R5 DSR | 60 | 0.92 | 55.2 | 49.50 | 0.02 | 0 | 53.804 | 0.000 | 0.261 | 54.065 |
| R3 buhar | 200 | 0.80 | 160.0 | 15 | 0.02 | 45 | 18.750 | 56.250 | 0.300 | 75.300 |

R1 için: $18/0.95 = 18.947$, $0.10\times 12/0.95 = 1.263$. Dikkat et, R3'ün capability teklifi en düşüğü ama LOC'u onu sona atıyor. R5 50 dolarlık teklif tavanına yakın: $49.50+0.02\times 12 = 49.74$.

**Adım 2. Takas.** Birikimli effective MW: 190, 280, 407.5, 462.7. Kalan 87.3 MW R3'ten gelir. R3 marjinaldir. Atanan fiziksel MW: $87.3/0.80 = 109.125$.

**Adım 3. Fiyatlar.**

- RMCP = $75.30/MW. Bu hem R3'ün Rank değeri hem çözücünün dual değeridir.
- RMMCP = $1.263/MW. Bu R1'in düzeltilmiş mileage'ıdır. R3'ün kendi değeri 0.300'dür.
- RMCCP = $75.300 - 1.263 = 74.037$ dolar/MW.

Order 755'in "marjinal birimin opportunity cost'u" şartı burada görünür. R3'ün 56.250 dolarlık düzeltilmiş LOC'u RMCP'nin yüzde 74.7'sidir ve RMCCP'nin içine girer. Bu yüzden herkes marjinal birimin kaçan kârını capability fiyatı içinde alır. RMCCP ise R3'ün kendi capability ve LOC toplamından (75.000) 0.963 dolar düşüktür, çünkü mileage payı R1'den çıkar.

**Adım 4. Skor ve mileage.** Kısa tutmak için altı örnek alıyoruz; gerçekte beş dakikada 30 örnek olur. Gecikme payını uygulamıyoruz. AReg 10 MW. Sinyal: 10, 10, 8, 6, 7, 9. Tepki: 9, 9.5, 8, 5, 6.5, 8.5.

- Sinyalin mileage'ı: 0 + 2 + 2 + 1 + 2 = 7 ΔMW, MW başına 0.7.
- $\bar S = 8.333$. Payda: $0.5\times 8.333 + 0.5\times 10 = 9.167$.
- Hatalar: 0.1091, 0.0545, 0, 0.1091, 0.0545, 0.0545. Ortalama 0.0636.
- $PS = 1 - 0.0636 = 0.9364$.

**Adım 5. R1'in beş dakikalık kredisi.** 200 MW, aralık skoru 0.93, mileage oranı 1.15. Bu iki değer varsayımdır.

- Kapasite: $200\times 0.93\times 74.037/12 = 1{,}147.57$ dolar.
- Mileage: $200\times 0.93\times 1.15\times 1.263/12 = 22.52$ dolar.
- Toplam **$1,170.09**. Mileage payı yüzde 1.92.

Mileage'ın küçük kalması bu örneğe özgü değil. IMM'ye göre 2026'nın ilk yarısında fiyatın neredeyse tamamı capability payıdır.

**Adım 6. Skor geliri nasıl keser.** Aynı R1, aynı fiyatlar:

| Aralık skoru | Toplam kredi |
|---:|---:|
| 1.00 | $1,258.16 |
| 0.93 | $1,170.09 |
| 0.70 | $880.71 |
| 0.25 | $314.54 |
| 0.24 | $0.00 |

**Adım 7. Tüm aralık ve LOC kontrolü.** R1 ve R3 dışındaki kaynakların aralık skorunu tarihsel skora eşit, R3'ün aralık skorunu 0.78 varsayıyoruz. Mileage oranı herkes için 1.15. Gereken tutar $(Offer + OC)/12$. $Offer$ burada MW × (Cap + Mile × $HistMileage$), $OC$ ise MW × LOC × skor. $OC^{intra}$ ile $OC^{shoulder}$ tek kalemde toplandı. Bu ayrıştırma örnek içindir, M28'in tanımı değildir.

| Kaynak | Atanan MW | Skor | Kapasite | Mileage | Takas kredisi | Gereken | LOC credit |
|---|---:|---:|---:|---:|---:|---:|---:|
| R1 | 200.000 | 0.93 | 1,147.57 | 22.52 | 1,170.09 | 320.00 | 0.00 |
| R4 | 100.000 | 0.90 | 555.28 | 10.89 | 566.17 | 315.00 | 0.00 |
| R2 | 150.000 | 0.85 | 786.64 | 15.43 | 802.08 | 532.50 | 0.00 |
| R5 | 60.000 | 0.92 | 340.57 | 6.68 | 347.25 | 248.70 | 0.00 |
| R3 | 109.125 | 0.78 | 525.15 | 10.30 | 535.46 | 457.78 | 0.00 |

Beş dakikanın toplam RegUp maliyeti **$3,421.04**. Yük payı yüzde 3 olan bir LSE RegUp için $102.63 öder, RegDn payı buna eklenir.

LOC credit burada hep sıfırdır, çünkü uniform fiyat maliyeti zaten karşılıyor. Fiyatlama sonrası R3'ün gerçek LOC'u $150/MW çıksaydı: $OC = 109.125\times 150\times 0.78 = 12{,}767.62$ dolar/saat. Gereken tutar $(1{,}663.06 + 12{,}767.62)/12 = 1{,}202.56$ dolar. Takas kredisi 535.46 dolar. **LOC credit $667.10** olurdu. Bu para RMCP'ye girmez, uplift olarak işler.

**Adım 8. LOC alanı, ayrı bir küçük örnek.** Enerji teklifi $c(q) = 30 + 0.2\,(q-300)$ dolar/MWh, LMP 60 dolar/MWh, set point 300 MW, önceki desired 320 MW, teklif edilen ramp 10 MW/dk, 20 MW RegUp, tarihsel skor ve aralık skoru 0.90, signal bias 0.4. LMP 450 MW ister, yani birimi sınırlayan ramp'tır.

- $D^{lmp} = 320 + 5\times 10 = 370$ MW.
- Fiyatlama alanı: $\int_{300}^{370}(60 - c(q))\,dq = 1{,}610$ dolar/saat. MW başına $1{,}610/20 = 80.50$ dolar. Sıralamaya effective MW başına $80.50/0.90 = 89.44$ dolar girer.
- Uzlaştırma set point'i: $300 + 20\times 0.4 = 308$ MW. Sinyal birimi ortalamada 8 MW yukarıda tuttu, yani birim daha az kaybetti.
- Uzlaştırma alanı: $\int_{308}^{370}(60 - c(q))\,dq = 1{,}376.40$ dolar/saat. Skorla: $0.90\times 1{,}376.40 = 1{,}238.76$ dolar/saat, yani aralık başına 103.23 dolar.
- Sık yapılan hata burada indirgenmiş ramp'ı kullanmaktır: $\max(0,\ 10 - 20/5) = 6$ MW/dk ile 350 MW ve 1,250 dolar/saatlik bir alan çıkar, yüzde 22 eksik. İzlenen çıkış, birimin regülasyon vermeseydi ne yapacağıdır, bu yüzden ramp'ının tamamını korur.

**Bir birim iki ürünü birden verirse.** 0.20 skorla 100 MW RegUp ve 0.40 skorla 100 MW RegDn verdiğini düşün. RegUp kredisi sıfırdır, çünkü 0.20 sınır olan 0.25'in altındadır. RegDn kredisi ödenir. Ağırlıklı skor $(100\times 0.20+100\times 0.40)/200 = 0.30$. Bu yüzden birim yine LOC credit alabilir, alanı 0.30 ile çarpılır.

**Adım 9. Neden mileage ayrı ödenir.** 30 MW RegUp ve 30 MW RegDn taşıyan bir kaynak bir saat boyunca her dakika +30 ile −30 arasında gidip gelsin. Net enerji sıfırdır. Saatlik hareket 3,600 ΔMW'dir. Yarısı sıfırın üstünde, yarısı altındadır, yani her ürüne 1,800 ΔMW, diğer deyişle 60 ΔMW/MW düşer. Beş dakikalık bir uzlaştırma aralığında bu, ürün başına 5 ΔMW/MW eder. Böyle bir sayıyı $HistMileage$ ile yalnızca aynı zaman tabanında karşılaştır. M11 3.5 mileage'ı market interval boyunca ölçer ve historic mileage'ı "rolling 30-day daily average" diye tanımlar; M28 4.2.1 beş dakikalık requested mileage'ı "daily historic requested mileage" değerine böler. İki el kitabı da historic değerin hangi aralık uzunluğuyla ifade edildiğini söylemez (2026-12-28'de yeniden kontrol edildi). Bu yüzden örnekteki uydurma 12 ΔMW/MW bu salınımla karşılaştırılmaz.

**Adım 10. Eski RegD hatası, IMM'nin sayıları.** 1.0 MW RegD, teklif $2, MBF 0.5, skor 1.0: effective MW 0.5, effective MW başına $4. MBF 0.001 olursa 1 MW RegD 0.001 effective MW eder, 1 MW gibi ödenince 1,000 kat fazla ödenir. IMM bunu "up to 1,000 times the correct price" diye yazar (2025 raporu, s. 622). MBF Phase 1 ile kalktı.

**Adım 11. Skor tartışması, IMM'nin sayıları.** IMM'nin 100 MW'lık örneği: ortalama sinyal 2.7 MW iken PJM yöntemi 0.6981 verir. Sinyal ve tepki 10 MW yukarı kayınca 0.7249 olur. IMM'nin yöntemi 0.8450 verir. Paydalar 51.35 ve 56.35. Geri hesap: $(1-0.6981)\times 51.35 = 15.5$ ve $(1-0.7249)\times 56.35 = 15.5$ MW. Yani ortalama mutlak hata iki durumda da aynı. Skor yalnız payda yüzünden değişti. Aynı 15.5 MW'ı 100'e bölersen 0.8450 çıkar. Bu son bağ bizim çıkarımımızdır, IMM'nin metninde yazmıyor.

**Adım 12. Ölçek kontrolü, Phase 1'den gerçek sayılar.** IMM'ye göre 2026 Ocak-Haziran döneminde ağırlıklı takas fiyatı $136.40/MW, toplam maliyet $138.61/MW, regülasyon sağlayıcılarına ödeme $411.7M.

- Ödeme bölü toplam maliyet bölü 4,344 saat: $411.7\text{M}/138.61/4{,}344 = 684$ MW. Bu 550-750 bandının içindedir.
- Bataryalar 745,738 effective MW-saat için $101.02M aldı. Bu $135.46 eder, ağırlıklı fiyata çok yakın.
- 745,738 / 4,344 = 172 MW ortalama. Payları yüzde 25.6 olduğundan toplam 671 MW çıkar. İki yol birbirini tutuyor.
- $136.40 × 730 saat = $99.6/kW-ay. Bu bir tavandır: her saat takas ve skor 1.00 varsayar. Gelir tahmini değildir.
- Ocak-Eylül döneminde ağırlıklı fiyat daha düşüktü: $132.20/MW (Q3 2026 raporu). RegUp ve RegDn'i kapsayan bir rapor henüz yok.

Örneğimizin $75.30 fiyatı gerçek ortalamanın altındadır.
:::

::: dikkat
**İki farklı 12 var.** Örnekte $HistMileage$ de 12, saatteki aralık sayısı da 12. Bu tesadüftür. İlki uydurma bir girdidir, ikincisi sabittir. Kendi hesabında karıştırma.

**Geriye dönük test iki kırılma içerir.** 2025-10-01'de saatlik takas yarım saatliğe döndü, RegA ile RegD kalktı. 2026-12-01'de ürün ikiye ayrıldı. Tek fiyatla kurulan bir gelir modeli bu tarihten sonrasını taşımaz: RegUp ve RegDn fiyatları farklıdır, ikisini toplamak yalnız iki ürünü birden taşıyan kaynak için doğrudur.

**Ortalama fiyat sana düşen fiyat değildir.** $136.40 skorsuz bir ortalamadır. Skoru 0.8 olan kaynak o aralıkta her şeyin yüzde 20'sini kaybeder, çünkü PJM'de skor capacity ve mileage'ın ikisini de çarpar.
:::

## Veride nerede görürsün

::: veri
**Sistem:** PJM Data Miner 2. API anahtar ister: `api.pjm.com` 2026-12-28'de anahtarsız çağrıya 403 döndü.

| Ne | Feed | Alan | Not |
|---|---|---|---|
| Beş dakikalık fiyatlar | `reg_prices` | `mileage_clearing_price`, `regulation_quantity` | 2025-09-30 sürüm 25.09 ile adlar değişti: eski `performance_clearing_price`, `reserve_quantity`. MBF kolonu kalktı |
| Regülasyon takas sonuçları | `reg_market_results` | RegA ve RegD saatlik mileage artık null | Eski tasarımın bitişini gösterir |
| Capability ve mileage fiyatı | `reserve_market_results` | `reg_ccp`, `reg_pcp` | Alan adları gridstatus kodundan, ikincil kaynak |
| M11 Rev. 138'in gösterdiği feed'ler | `ancillary_services_fivemin_hrl`, `reg_zone_prelim_bill` | | Billing verisi izleyen ayın beşinci iş gününe kadar değişebilir |
| Dönem özeti | IMM State of the Market, Section 10 | Takas fiyatı, toplam maliyet, kaynak türüne göre ödeme | Üç ayda bir. Son rapor Q3 2026, tamamı Phase 2 öncesi |

**2026-12-01'den beri:** Data Miner sürüm 26.12 dört yeni feed ile canlıya geçti: Real-Time Ancillary Service Market Results, Regulation Market Data, Regulation Prices, Regulation Preliminary Billing Data. Bunlar RegUp ve RegDn için talebi, MW'yi, mileage'ı, skoru ve fiyatı ayrı ayrı verir. İki gerçek zamanlı ancillary LMP feed'i artık RegUp ve RegDn etiketi kullanır, birleşik etiketler kalktı. Markets Gateway XML şeması da değişti (Phase 2 şeması, 2026-09-23). "RTO Regulation Capability" adını okuyan kod RegUp ve RegDn adlarına geçmelidir.

**Seri kırılmaları:** Eski feed'ler 2025-10-01'i keser: öncesi saatlik, sonrası yarım saatlik takastır. Ancillary LMP feed'leri 2026-12-01'de de kırılır, çünkü tek etiket ikiye ayrılır.
:::
