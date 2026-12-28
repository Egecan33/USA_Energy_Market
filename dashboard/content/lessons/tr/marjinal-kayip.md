---
id: marjinal-kayip
track: fiyat
title: "Marjinal kayıp ve kayıp bileşeni"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "§5.1.1 denklem 5-1 ile 5-9, §5.1.1.1 denklem 5-5 ve 5-6, §5.1.1.2, PDF s. 198-202"
  - title: "NYISO Market Services Tariff, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 (Reference Bus), §17.1.1 (yürürlük 2026-09-16), §17.2.1.2 (yürürlük 2024-04-16)"
  - title: "NYISO OATT, yayım 2026-10-29"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOOATT.pdf"
    section: "§16.2.1.2 (Residual Loss Payment)"
  - title: "SPP Integrated Marketplace Protocols 121, 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§4.5.3.1, §4.5.3.1.1"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-17"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.20, PDF s. 524-526"
  - title: "PJM Manual 28 Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§9.4, PDF s. 110"
  - title: "PJM Manual 29 Rev. 32, yürürlük 2025-05-21"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m29.pdf"
    section: "Transmission Losses fatura kalemleri"
  - title: "PJM Manual 11 Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "§2.5.3.5 (Loss Penalty Factors), §2.7"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/directory/merged-tariffs/oa.pdf"
    section: "§2.5(c) (Loss Price tanımı), §5.2.1(c) (yük ağırlıklı referans), §5.5 (kayıp bedellerinin dağıtımı)"
  - title: "Monitoring Analytics, 2025 State of the Market Report for PJM, Section 11"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2025/2025-som-pjm-sec11.pdf"
    section: "PDF s. 1-2 (yük ağırlıklı referans), PDF s. 42-43, Tablo 11-44 (kayıp fazlası)"
  - title: "Monitoring Analytics, Technical Reference for PJM Markets, 2011-03-10"
    url: "https://www.monitoringanalytics.com/reports/Technical_References/docs/2010-som-pjm-technical-reference.pdf"
    section: "Denklem 0-1, 0-4, 0-5, 0-9, 0-10, 0-11; PDF s. 22-26"
  - title: "PJM Manual 06 Rev. 35, yürürlük 2026-09-24"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m06.pdf"
    section: "§6.1 (FTR kayba karşı korumaz), PDF s. 45"
  - title: "MISO MS-OP-029 Market Settlements 5 Minute Calculation Guide, r61, yürürlük 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.2, PDF s. 194-202 (RT_LOSS_DIST); D.13, PDF s. 261-262"
  - title: "ISO-NE Market Rule 1, yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.5(a), III.3.2.1(j)-(m), III.5.2.4"
  - title: "ISO-NE Tariff, Section I (tanımlar), yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/regulatory/tariff/sect_1/sect_i.pdf"
    section: "I.2.2, Energy Component ve Loss Component"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "LMPs by Resource Nodes alanları"
  - title: "BPA EIM 101 Workshop, 2018-09-13"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "s. 77 (ikincil kaynak, CAISO kuralı değil)"
  - title: "PJM Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "marginal_loss_price_da, marginal_loss_price_rt"
  - title: "NYISO LBMP eğitim sunumu, dosya tarihi 2026-10-06"
    url: "https://www.nyiso.com/documents/20142/3037451/3-LMBP.pdf/f7682e03-e921-eaab-09bf-690524b5ade6"
    section: "s. 8 ve 32: LBMP = Energy + Loss - Congestion. 2026-12-28'de ayrı bir oturumda okundu"
  - title: "EIA: NYISO saatlik day-ahead bölge fiyatları, 2025"
    url: "https://www.eia.gov/electricity/wholesalemarkets/csv/nyiso_lmp_da_hr_zones_2025.csv"
    section: "Congestion işaretinin sınaması, 11 bölge, 2024 dosyasıyla birlikte 2024-01-01 ile 2025-06-24 arası. Gerçek zaman: nyiso_lmp_rt_5min_zones_2025Q1 ve 2025Q2"
  - title: "gridstatus, nyiso.py (alan adları için ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/nyiso.py"
    section: "NYISO sütun adları"
  - title: "gridstatus, caiso.py (alan adları için ikincil kaynak)"
    url: "https://github.com/gridstatus/gridstatus/blob/main/gridstatus/caiso/caiso.py"
    section: "CAISO sütun adları"
  - title: "SPP Markets Public Data Guide and Samples v36"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-LMP-SL ve DA-LMP-B örnek dosyaları, MLC sütunu"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-11-01"
    url: "https://docs.misoenergy.org/marketreports/20261101_da_expost_lmp.csv"
    section: "HE1, INDIANA.HUB, ILLINOIS.HUB, MINN.HUB, ARKANSAS.HUB"
  - title: "ISO-NE day-ahead LMP dosyası, 2026-10-30"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261030.csv"
    section: "HE18, .H.INTERNAL_HUB, UN.ALTRESCO13.8ALTR"
quiz:
  - q: "Bir hattın kayıp katsayısı r = 5e-5 1/MW, akışı 600 MW. Ortalama ve marjinal kayıp oranı kaçtır?"
    choices: ["Ortalama yüzde 3, marjinal yüzde 3", "Ortalama yüzde 3, marjinal yüzde 6", "Ortalama yüzde 6, marjinal yüzde 3", "Ortalama yüzde 1.5, marjinal yüzde 3"]
    answer: 1
    why: "Kayıp L = r f² = 18 MW, ortalama L / f = yüzde 3. Marjinal kayıp türevdir: dL/df = 2 r f = yüzde 6. Kare ilişkisi yüzünden tek hatta marjinal oran her zaman ortalamanın iki katıdır."
  - q: "MISO'da bir saatte MEC 40.00 $/MWh, bir düğümün MLSF değeri +0.03. Bağlı kısıt yok. Düğümün MLC ve LMP değeri nedir?"
    choices: ["MLC +1.20, LMP 41.20", "MLC -1.20, LMP 38.80", "MLC 0, LMP 40.00, çünkü kayıp fiyata girmez", "MLC +0.03, LMP 40.03"]
    answer: 1
    why: "MLC = -MLSF × MEC = -1.20. Pozitif MLSF, bu düğüme enjeksiyonun sistem kaybını artırdığını söyler. Burada üretilen MW daha az teslim edilir, bu yüzden fiyat düşer. Eksi işaretini atlamak en sık yapılan hatadır."
  - q: "Bir yük hub fiyatından alıyor, kendi düğümünde tüketiyor. İki yerin day-ahead bileşenleri aynı saatte şöyle: enerji eşit, congestion 0.01 ve 0.01, kayıp 0.37 ve -1.53. Hub'dan düğüme FTR o saat kaç dolar öder?"
    choices: ["1.90 $/MWh, çünkü basis -1.90", "0, çünkü congestion farkı sıfırdır ve FTR kaybı içermez", "0.95 $/MWh, çünkü FTR basis'in yarısını karşılar"]
    answer: 1
    why: "Basis -1.90 $/MWh'tir ve tamamı kayıptan gelir. FTR yalnız congestion bileşeni farkını öder. PJM M06 §6.1 bunu açıkça söyler. Bu satır ISO-NE'nin 2026-10-30 HE18 verisindedir."
  - q: "Tek hat, tek yön, kısıt bağlı değil. Yük barasında fiyat 30 $/MWh, gerçek kayıp 10 MW. Tüm MW'lar kendi LMP'sinden ödenirse ISO'nun elinde kaç dolar fazla kalır?"
    choices: ["0, çünkü piyasa dengededir", "300 dolar", "600 dolar", "150 dolar"]
    answer: 1
    why: "Fazla = λ L = 30 × 10 = 300 dolar. 600 dolar yük barası referans alındığında kayıp satırıdır, yani 2 λ L. Enerji satırı -300 dolar olur, çünkü üreticiler yükün çektiğinden 10 MW fazla enjekte eder ve bu fazlaya λ ödenir. İki satırın toplamı 300 dolardır."
  - q: "Bir analist MISO'daki bir hub'ın MLC değerini (+1.51) NYISO'daki bir zone'un kayıp sütunuyla (+1.51) karşılaştırıp iki yerde kayıp maliyeti aynı diyor. Sorun nedir?"
    choices: ["Sorun yok, ikisi de $/MWh", "MLC referansa göre ölçülür. MISO dağıtılmış yük referansı, NYISO sabit Marcy barası kullanır. Ayrı ISO'larda kayıp değerleri karşılaştırılamaz", "NYISO kayıp sütununu ters işaretle yayımlar, bu yüzden biri eksi yazılmalıdır"]
    answer: 1
    why: "MLC'nin seviyesi referansa bağlıdır. Referans değişince tüm düğümler aynı miktarda kayar, LMP değişmez. Aynı ISO'da aynı aralıktaki iki düğümün farkı anlamlıdır. Üçüncü şık congestion ile karışır: NYISO'nun ters işaretle yayımladığı sütun congestion'dır, kayıp değil."
---

Elektrik iletilirken bir kısmı hatlarda ısıya dönüşür ve bu kayıp akışın karesiyle büyür. Bu yüzden bir baraya (bus) verilen bir sonraki megavatın kayba etkisi, ortalama kayıptan büyüktür. PJM, MISO, SPP, NYISO ve ISO-NE bu etkiyi fiyata koyar. LMP'nin (Locational Marginal Price, düğümsel marjinal fiyat) kayıp bileşeni MLC (Marginal Loss Component), o baradaki bir MW'ın sistem kaybını ne kadar değiştirdiğini \$/MWh olarak gösterir. Bunun para sonucu iki tanedir. Tıkanıklık hiç yokken bile iki düğümün fiyatı ayrışır, ve FTR (Financial Transmission Right) bu farkı karşılamaz. MISO'nun 2026-11-01 HE1 day-ahead saatinde `INDIANA.HUB` ile `MINN.HUB` arasındaki \$13.76'lık farkın \$3.34'ü kayıptan geldi. İkincisi, marjinal fiyatlama gerçek kayıp maliyetinin yaklaşık iki katını toplar. ISO kalan parayı tutmaz, kurala göre geri dağıtır.

## Nasıl çalışır

**Kayıp kareseldir.** Tek hatta kayıp $L=rf^2$ olur. Burada $r$ hattın kayıp katsayısı, $f$ akıştır. Ortalama kayıp oranı $L/f=rf$, marjinal oran $dL/df=2rf$ çıkar. Akış iki katına çıkınca kayıp dört katına çıkar. Marjinal oran her akışta ortalamanın iki katıdır. Aşağıdaki tablo $r=5\times10^{-5}$ 1/MW için hesaplandı.

| Akış, MW | Kayıp, MW | Ortalama | Marjinal |
|---:|---:|---:|---:|
| 200 | 2 | %1 | %2 |
| 400 | 8 | %2 | %4 |
| 800 | 32 | %4 | %8 |

**Bir MW'ın değeri yerine bağlıdır.** Üretim fazlası bir bölgede bir MW daha üretirsen zaten yüklü hatların akışını artırırsın. Kayıp artar, referansa o MW'ın ancak bir kısmı ulaşır. Yük bölgesinde üretilen MW ise akışı azaltır, kaybı düşürür. Fiyat bunu yansıtır. Kaybı artıran enjeksiyonun düğümünde fiyat düşer, kaybı azaltanın düğümünde yükselir.

**Etki bir referansa göre ölçülür.** "Bir MW daha" ifadesi eksiktir, çünkü o MW'ın bir yerden çekilmesi gerekir. Bu yer referanstır. NYISO sabit bir bara kullanır (Marcy 345 kV). MISO, SPP ve PJM yüke dağıtılmış bir referans kullanır. Referans değişirse tüm düğümlerin MLC'si aynı miktarda kayar. LMP ve iki düğüm arasındaki fark değişmez.

**Kayıp fiyatlandırması para bırakır.** Her MW marjinal oranla fiyatlanır, oysa gerçek kayıp ortalama orandadır. Marjinal oran ortalamanın iki katı olduğu için yükün ödediği fazlalık gerçek kayıp maliyetinin yaklaşık iki katıdır. Üreticiler bu maliyetin bir katını enjekte ettikleri fazla MW olarak alır. Geriye bir kat kalır. NYISO tarifesi buna açıkça "residual loss payments" der.

**Kayıp modele girer.** Enerji dengesine kayıp terimi eklenir. PJM Manual 11 (Rev. 138, 2026-12-01) "Loss Penalty Factors" değerlerini real-time SCED (Security-Constrained Economic Dispatch) girdisi olarak sayar. Kayıp dispatch'e, dispatch de akış üzerinden kayba bağlı olduğu için problem doğrusal değildir. Bu dersin örneği kaybı son çözüm etrafında doğrusallaştırır ve dispatch durana kadar tekrar çözer.

## Hesap

### LMP'de kayıp terimi

Enerji dengesine kaybı ekle. Sonra her baranın yükünü bir MW artırıp toplam maliyetin türevini al. Tıkanıklık dersindeki adımlar aynıdır.

::: formul
$$\sum_i g_i-\sum_i d_i-L(g-d)=0\qquad(\lambda)$$

$$LMP_i=\lambda\Big(1-\frac{\partial L}{\partial P_i}\Big)-\sum_k S_{i,k}\,\mu_k=\lambda\,DF_i-\sum_k S_{i,k}\,\mu_k$$

$$LF_i=\frac{\partial L}{\partial P_i},\qquad DF_i=1-LF_i$$

$$L=\sum_k r_k f_k^2,\qquad f_k=\sum_i S_{i,k}P_i,\qquad LF_i=\sum_k 2\,r_k f_k S_{i,k}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $g_i$, $d_i$ | $i$ barasındaki üretim ve yük | MW | Türetme |
| $P_i$ | Net enjeksiyon, $g_i-d_i$ | MW | NYISO MST §17.1.1 |
| $L$ | Toplam sistem kaybı | MW | NYISO MST §17.1.1, MISO BPM-002 §5.1.1.1 |
| $\lambda$ | Referanstaki enerji fiyatı | \$/MWh | NYISO'da $\lambda_R$, MISO'da $MEC_r$, SPP'de $MEC_b$ |
| $LF_i$ | Marginal loss factor. $i$'ye enjekte edilip referanstan çekilen MW başına kayıp değişimi | Boyutsuz | MISO'da $MLSF_i$ |
| $DF_i$ | Delivery factor. $i$'ye verilen MW'ın referansa ulaşan payı | Boyutsuz | NYISO MST §17.1.1 |
| $r_k$ | $k$ hattının kayıp katsayısı | MW/MW², yani 1/MW | Karesel kayıp modeli, ders varsayımı |
| $f_k$ | $k$ hattındaki akış | MW | Türetme |
| $S_{i,k}$ | Shift factor. $i$'ye enjekte edilen MW'ın $k$ hattına düşen payı | Boyutsuz | MISO: "The industry convention is to ignore the effect of losses in the determination of Sensik", BPM-002 §5.1.1.2 |
| $\mu_k$ | $k$ kısıtının shadow price değeri | \$/MWh | Tıkanıklık terimi, ayrı ders |

### Piyasaların biçimleri

::: formul
$$\text{MISO:}\quad MLC_i=-MLSF_i\times MEC_r,\qquad MLSF_i=\frac{\partial\,\text{Loss}}{\partial P_i}$$

$$\text{SPP:}\quad MLC_i=-MLSF_i\times MEC_b$$

$$\text{NYISO:}\quad \gamma_{Li}=(DF_i-1)\,\lambda_R,\qquad DF_i=1-\frac{\partial L}{\partial P_i}$$

$$\text{PJM:}\quad Pf_i=\frac{1}{1-\partial P_{loss}/\partial P_i},\qquad \lambda=\frac{dC_i}{dP_i}\times Pf_i$$
:::

MISO, SPP ve NYISO aynı şeyi yazar: enerji fiyatı çarpı eksi kayıp duyarlılığı. PJM manual'ları "Loss Penalty Factors" adını verir, denklem vermez. Yukarıdaki denklem PJM'in piyasa izleyicisinindir (Technical Reference, 2011). Marjinal ünitenin teklifini $dC_i/dP_i$, $Pf_i$ ceza faktörüyle referansa taşır. Tıkanıklık yokken düzenlenince $LMP_i=\lambda(1-\partial P_{loss}/\partial P_i)$ çıkar, yani aynı biçim. Piyasalar arasındaki fark referanstadır. MISO'da referans fiyatı talep ağırlıklı ortalamadır: $MEC_r=\sum_i Demand_i\,LMP_i/\sum_i Demand_i$ (denklem 5-9).

| ISO | Kayıp alanı | Referans | Kanıt |
|---|---|---|---|
| MISO | MLC, denklem 5-5 ve 5-6 | "fixed market Load distributed Reference Bus". Day-ahead ağırlığı fixed demand bid, real-time ağırlığı kısa vadeli tahmin | BPM-002 r27 (yürürlük 2026-09-30) §5.1.1 |
| SPP | MLC, MEC Balancing Authority alanına göre | "the applicable network Distributed Load Bus" | Protocols 121 (2026-11-03) §4.5.3.1, §4.5.3.1.1 |
| NYISO | $\gamma_{Li}$ | Sabit bara, NYPA Marcy 345 kV | MST (yayım 2026-10-29) §2.18, §17.1.1 |
| PJM | Loss Price | Yük ağırlıklı referans, sabit bir yer değil. M11 ve Operating Agreement kayıp fiyatını sözle anlatır, ceza faktörü denklemi piyasa izleyicisinindir | OA Sch. 1 §2.5(c), §5.2.1(c); M11 Rev. 138 §2.5.3.5; Monitoring Analytics Technical Reference, denklem 0-9 ve 0-10; 2025 SOM Sec. 11 |
| ISO-NE | Marginal Loss Component | Tek Energy Component, canlı dosyada 1,207 lokasyonda aynı. Tarife kaybı "the reference point" noktasına göre ölçer, noktanın yerini yazmaz | Section I, I.2.2; MR1 III.2.5(a); canlı dosya |
| CAISO | MCL | Kural okunamadı. Sütun adı ikincil kaynaktan | gridstatus `caiso.py` |
| ERCOT | Yayımlanan LMP raporunda kayıp alanı yok | Kural okunamadı, kaybın fiyata girmediği doğrulanmadı | ERCOT API spec |

### Fazla toplama

Karesel kayıpta iki özdeşlik vardır. Enjeksiyonların toplamı kaybı verir: $\sum_i P_i=L$. Karesel fonksiyon için de $\sum_i LF_iP_i=2L$ olur. Bunları fazla tutar formülüne koy.

::: formul
$$\text{Surplus}=\sum_i LMP_i(d_i-g_i)=-\lambda\sum_i DF_iP_i=-\lambda L+2\lambda L=\lambda L$$

$$\text{İki bara:}\quad \lambda_A=\lambda_B(1-2rf),\qquad \text{Surplus}=rf^2\lambda_B$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $\text{Surplus}$ | Yükten toplanan eksi üreticiye ödenen | \$ (saat başına) |
| $2\lambda L$ | Kayıp satırı, sabit referansta | \$ |
| $-\lambda L$ | Enerji satırı. Üretim yükü kayıp kadar aşar | \$ |
| $\lambda_A$, $\lambda_B$ | Üretim ve yük barası LMP'si | \$/MWh |

Bu sonuç karesel kayıp ve bağlı olmayan kısıt içindir. Bir kısıt bağlıysa fazla tutara $\sum_k\mu_kF_k$ tıkanıklık rantı eklenir. Örnek B bunu sayısal gösterir.

### Fazlanın geri dağıtımı

::: formul
$$\text{PJM:}\quad Credit_{p,h}=TotalLossCharges_h\times\frac{Load_{p,h}+Exports_{p,h}}{TotalLoad_h+Exports_h}$$

$$\text{MISO:}\quad \text{RT\_LOSS\_DIST\_HR}=\sum_{\text{assets}}\text{MISO\_LOSS\_SURPLUS}\times\text{LP\_FCT}\times\text{LP\_LRS\_FCT}$$

$$\text{MISO\_LOSS\_SURPLUS}=(\text{RT\_OCL}+\text{MISO\_GFAOB\_LS\_RBT}+\text{MISO\_GFACO\_LS\_RBT})\times(-1)$$

$$\text{LP\_FCT}=\frac{\text{LP\_LOSS\_MLC}}{\text{MISO\_LOSS\_MLC}},\qquad \text{LP\_LRS\_FCT}=\frac{\text{WDR\_MTR}}{\text{LP\_WDR\_MTR}}$$

$$\text{LP\_LOSS\_MLC}=\min\Big(\sum_{LP}\text{MLC\_ASSET}+\text{IMPORT\_LOSS\_FCT},\ 0\Big)$$

$$\text{MLC\_ASSET}=(\text{SCLD\_GEN}-\text{WDR\_MTR})\times\text{RT\_LMP\_LS}$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $Load_{p,h}$ | Katılımcının real-time yükü, iletim kaybı kadar düşürülmüş | MWh | M28 §9.4 |
| $TotalLossCharges_h$ | Day-ahead ve balancing kayıp bedelleri, artı kaybın spot market değeri ve inadvertent interchange düzeltmesi | \$ | M28 §9.4 |
| $Exports_{p,h}$ | İletim hizmeti ödeyen real-time ihracat. Non-firm ihracat, non-firm ve firm tarife oranıyla sayılır | MWh | M28 §9.4 |
| `RT_OCL` | Real-time over-collected losses | \$ | MS-OP-029 D.2 |
| `MISO_GFAOB_LS_RBT`, `MISO_GFACO_LS_RBT` | Grandfathered agreement'lara önceden ödenen kayıp iadeleri: day-ahead Option B programları ve iki piyasadaki carved-out işlemler | \$ | MS-OP-029 D.2 |
| `LP_FCT` | Havuzun payı, tahmini marjinal kayıp maliyetiyle ağırlıklı | Boyutsuz | MS-OP-029 D.2 |
| `LP_LRS_FCT` | Havuz içinde asset'in yük oranı | Boyutsuz | MS-OP-029 D.2 |
| `WDR_MTR` | Asset çekiş sayacı | MWh | MS-OP-029 D.2 |
| `RT_LMP_LS` | Real-time LMP kayıp bileşeni | \$/MWh | MS-OP-029 D.2 |

`min(..., 0)` şunu yapar: havuz net kayıp bileşeni ödemediyse sıfır alır ve surplus'tan pay almaz. MISO metni, hiçbir havuza pay düşmezse tutarın Asset Owner'lara uplift edileceğini söyler.

| ISO | Kim alır | Kaynak |
|---|---|---|
| PJM | Tek havuz: real-time yük artı iletim ödeyen ihracat | M28 §9.4, Rev. 105 |
| MISO | Önce loss pool, sonra havuz içinde yük oranı | MS-OP-029 r61, D.2 |
| SPP | Settlement Area loss pool'ları, Hub ve External Interface için Balancing Authority havuzu. Pay "net RTBM Energy withdrawal" ile | Settlements Guide 3.1 §2.7.20 |
| NYISO | "Residual loss payments", saatlik hesaplanır ve OATT Rate Schedule 1'deki Residual Adjustment'tan düşülür | OATT §16.2.1.2, MST §17.2.1.2 |
| ISO-NE | Marginal Loss Revenue Load Obligation. Katılımcılar bilateral işlemleri buna seçebilir. Loss Revenue, Energy ve Loss Charge/Credit toplamıdır | MR1 III.3.2.1(j)-(m) |
| CAISO | Yalnız 2018 BPA sunumu: "marginal losses offset" bir EIM uplift kalemidir. Formül yok | BPA s. 77, ikincil |
| ERCOT | Doğrulanmadı | Kural okunamadı |

::: dikkat
**Kayıp satırı, surplus değildir.** Sabit referansta kayıp satırı $2\lambda L$, enerji satırı $-\lambda L$ olur. Fazla ikisinin toplamıdır. Dağıtılmış referansta satırlar kayar, toplam aynı kalır. Örnek A'da satırlar \$181.64 ve -\$90.74, toplam \$90.90 eder. ISO-NE metni Loss Revenue'yu enerji ve kayıp satırlarının toplamı olarak yazar, bu mantıkla uyuşur. PJM de aynısını yapar: M28 §9.4, toplamı dağıtmadan önce kayıp bedellerine kaybın negatif olan spot market değerini ekler. Piyasa izleyicisinin 2025 rakamları bunu gösterir: \$1,503.3 milyon kayıp maliyeti, -\$937.2 milyon sistem enerji maliyeti ve yaklaşık -\$1.0 milyon öteki düzeltme, \$565.2 milyon fazla bırakır (Tablo 11-44).
:::

## Örnek

::: ornek
**Sayıların türü.** A, B ve C örnektir, girdiler kurgu. D'deki fiyatlar gerçektir, 2026-12-28'de açık dosyalardan yeniden okundu. Tüm hesaplar Python ile çalıştırıldı.

**A. Üç bara, tıkanıklık yok (örnek).** Eşit reaktanslı üçgen ağ. Her hatta $r=5\times10^{-5}$ 1/MW. Üretici A bara 1'de, \$20, 500 MW. Üretici B bara 2'de, \$40, 300 MW. Yük bara 2'de 100 MW, bara 3'te 300 MW. Referans bara 3.

| Hat | $S_{1,k}$ | $S_{2,k}$ |
|---|---:|---:|
| 1-2 | 1/3 | -1/3 |
| 1-3 | 2/3 | 1/3 |
| 2-3 | 1/3 | 2/3 |

1. Dispatch. A ucuzdur ve kapasitesi yeter, yükün tamamını ve kaybı karşılar. Çözüm $g_A=404.4375$ MW, $g_B=0$.
2. Net enjeksiyon: $P=(404.4375,\ -100,\ -300)$. Toplamı 4.4375 MW, yani kayba eşit.
3. Akışlar: $f_{12}=168.1458$, $f_{13}=236.2917$, $f_{23}=68.1458$ MW.
4. Kayıp: 1.4137 + 2.7917 + 0.2322 MW, toplam **4.4375 MW** (toplam yuvarlanmamış değerden).
5. $LF_1=0.005605+0.015753+0.002272=0.02363$. $LF_2=-0.005605+0.007876+0.004543=0.00681$. $LF_3=0$.
6. $DF=(0.97637,\ 0.99319,\ 1)$.
7. A marjinaldir: $\lambda\times0.97637=20$, yani $\lambda=$ **\$20.484**. PJM biçimi aynı sayıyı verir: $Pf_1=1/0.97637=1.0242$ ve $20\times1.0242=20.484$.
8. LMP: bara 1 **\$20.00**, bara 2 **\$20.3444**, bara 3 **\$20.484**. Hiç tıkanıklık yok, ama üç fiyat farklı.
9. Sağlama, doğrusallaştırma olmadan tam çözüm: bara 3'te yükün türevi 20.484, bara 2'de 20.3444. Yükü tam 1 MW artırınca maliyet \$20.4847 ve \$20.3451 artar. Fark karesel terimden gelir.
10. Karesel özdeşlik: $\sum LF_iP_i=8.8751$ ve $2L=8.8751$.

Aynı fiyatlar iki referansla:

| Bara | LMP | MLC, sabit bara 3 | MLC, yüke dağıtılmış | $MLSF$, dağıtılmış |
|---|---:|---:|---:|---:|
| 1 | 20.0000 | -0.4840 | -0.4491 | 0.02196 |
| 2 | 20.3444 | -0.1396 | -0.1047 | 0.00512 |
| 3 | 20.4840 | 0.0000 | +0.0349 | -0.00171 |
| Enerji | | 20.4840 | 20.4491 | |

11. Dağıtılmış referansın ağırlıkları bara 2'de 0.25, bara 3'te 0.75, $MEC=$ \$20.4491. MISO denklemi tutar: $-0.02196\times20.4491=-0.4491$.
12. Her MLC +0.0349 kaydı. Bara 3 ile bara 1 farkı iki sütunda da \$0.484.
13. Para. Yük \$8,179.65 öder, A \$8,088.75 alır. Fazla **\$90.90**, $\lambda L=20.484\times4.4375$ ile aynı.
14. İki kat nereden geliyor. Kayıpsız ağda yük 400 × \$20 = \$8,000 öderdi. Fark \$179.65. Kaybın gerçek yakıt maliyeti 4.4375 × \$20 = \$88.75. Oran 2.02.
15. Satırlar. Dağıtılmış referansta enerji -\$90.74, kayıp +\$181.64. Bara 3 referansında enerji -\$90.90, kayıp +\$181.80. Toplam ikisinde de \$90.90.

**B. Aynı ağ, hat 1-3 limiti 200 MW (örnek).** Aynı döngü çözer.

1. Dispatch $g_A=296.999$, $g_B=106.002$ MW. Akışlar 96.999, 200.000, 103.001 MW. Kayıp 3.0009 MW.
2. $\lambda=$ \$60.036, $\mu=$ \$58.253. LMP \$20.00, \$40.00, \$60.036.

| Bara | $\lambda DF_i$ | Tıkanıklık | LMP |
|---|---:|---:|---:|
| 1 | 58.8353 | -38.8353 | 20.0000 |
| 2 | 59.4177 | -19.4177 | 40.0000 |
| 3 | 60.0360 | 0.0000 | 60.0360 |

3. Toplam fazla \$11,830.76. Bunun \$180.16'sı $\lambda L$, \$11,650.59'u $\mu F=58.253\times200$. Bu ayrımı kod gösterir.
4. Kayıp 4.44 MW'tan 3.00 MW'a düştü, ama $\lambda L$ \$90.90'dan \$180.16'ya çıktı. Sebep $\lambda$'nın üç katına yakın artmasıdır. Kayıp bileşeni hem fiziği hem enerji fiyatını taşır.

**C. İki bara ve geri dağıtım (örnek).** $G_A$ maliyeti $20a+0.01a^2$, $G_B$ maliyeti $30b+0.01b^2$. Yük 1,000 MW, B barasında. Kayıp $5\times10^{-5}a^2$.

1. Çözüm: $a=698.43$, $b=325.96$ MW. Kayıp 24.39 MW.
2. Ortalama kayıp %3.4921, marjinal %6.9843.
3. $LMP_B=$ \$36.5192. $LMP_A=$ \$33.9686, ayrıca $36.5192\times(1-0.069843)$.
4. Yük \$36,519.21 öder, üreticiler \$35,628.50 alır. Fazla **\$890.71**, ayrıca $24.39\times36.5192$.
5. B referansında kayıp satırı \$1,781.42, enerji satırı -\$890.71.
6. PJM biçimi, oran \$0.8907/MWh. Yük ve ihracat 1,000 MWh.

| Alıcı | MWh | Rebate, \$ |
|---|---:|---:|
| LSE1 | 600 | 534.43 |
| LSE2 | 300 | 267.21 |
| İhracat | 100 | 89.07 |

7. MISO biçimi. Havuz payları 0.75 ve 0.25 olsun (girdi). Havuz 1'de a 300 ve b 200 MWh, havuz 2'de c 400 MWh.

| Asset | Havuz | `LP_LRS_FCT` | Rebate, \$ | \$/MWh |
|---|---|---:|---:|---:|
| a | 1 | 0.6 | 400.82 | 1.3361 |
| b | 1 | 0.4 | 267.21 | 1.3361 |
| c | 2 | 1.0 | 222.68 | 0.5567 |

Toplam yine \$890.71. Aynı surplus, PJM biçiminde tek orandır, MISO biçiminde havuza göre değişir.

**D. Gerçek satırlar.** MISO day-ahead ex-post, 2026-11-01 HE1. Dosyada MEC satırı yoktur, LMP - MCC - MLC ile bulunur. Sonuç 2,628 düğümde 27.18 çıktı. MLSF son sütunda örtük olarak geri hesaplandı.

| Hub | LMP | MCC | MLC | MEC | Örtük MLSF |
|---|---:|---:|---:|---:|---:|
| INDIANA.HUB | 33.41 | 4.72 | 1.51 | 27.18 | -0.05556 |
| ILLINOIS.HUB | 28.77 | 1.70 | -0.11 | 27.18 | 0.00405 |
| MINN.HUB | 19.65 | -5.70 | -1.83 | 27.18 | 0.06733 |
| ARKANSAS.HUB | 14.85 | -11.53 | -0.80 | 27.18 | 0.02943 |

1. `INDIANA.HUB`'da bir MW enjeksiyon, referansa göre kaybı 0.056 MW düşürür. `MINN.HUB`'da 0.067 MW artırır.
2. Indiana eksi Minnesota: \$13.76 = \$10.42 tıkanıklık + \$3.34 kayıp. Farkın yüzde 24.3'ü kayıptır.
3. Indiana eksi Arkansas: \$18.56 = \$16.25 tıkanıklık + \$2.31 kayıp.

ISO-NE day-ahead, 2026-10-30 HE18:

| Lokasyon | LMP | Energy | Congestion | Loss |
|---|---:|---:|---:|---:|
| `.H.INTERNAL_HUB` | 40.35 | 39.97 | 0.01 | 0.37 |
| `UN.ALTRESCO13.8ALTR` | 38.45 | 39.97 | 0.01 | -1.53 |

4. Basis \$38.45 - \$40.35 = **-\$1.90**. Congestion farkı 0.00, kayıp farkı -1.90. FTR sıfır öder.
5. Aynı gün on-peak (HE08 ile HE23) ortalama kayıp farkı -\$1.028, congestion farkı 0.000.
:::

::: dikkat
**"FTR ile hedge ettim" yalnız tıkanıklık için doğrudur.** PJM M06 §6.1: "FTRs do not hedge the FTR owner against payment for losses". ISO-NE hakları da kaybı dışarıda bırakır. Hub'dan düğüme basis'te kayıp farkı açık pozisyon olarak kalır. Yukarıdaki ISO-NE saatinde basis'in tamamı budur.
:::

::: dikkat
**MLC işareti yük ödüyor demek değildir.** Pozitif MLC, o düğümde bir MW enjeksiyonun kaybı azalttığını gösterir. Düğümdeki üretici pozitif MLC'den kazanır, yük öder. Negatif MLC'de tersi olur. İşaret referansa da bağlıdır: örnek A'da bara 3 sabit referansta 0, dağıtılmış referansta +0.0349'dur.
:::

::: dikkat
**ISO'lar arası MLC karşılaştırma.** NYISO Marcy'ye, MISO ve SPP dağıtılmış yüke göre ölçer. Yalnız aynı ISO'da, aynı aralıkta iki düğümün farkı temiz karşılaştırmadır. NYISO'nun yayımlanan congestion sütunu ters işaretlidir: LBMP eğitim sunumu LBMP = Energy + Loss - Congestion yazar (s. 8, 32). EIA'in bölge fiyatı kopyası bunu doğrular. Day-ahead'de congestion, Ocak 2024 ile Haziran 2025 arasında 9,312 saatte bölgeler arasında en az 5 cent ayrıldı ve hepsinde yalnız ters işaret her bölgeye aynı enerji fiyatını verdi. 2025'in 37,327 beş dakikalık gerçek zaman aralığında da sonuç aynıdır. Kayıp sütunu ters değildir: aynı dosyalarda bölgeler yalnız kayıp yazıldığı gibi eklenince aynı enerji fiyatını verir.
:::

## Veride nerede görürsün

::: veri
| Sistem | Rapor | Kayıp alanı | Kontrol |
|---|---|---|---|
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv`, `lmp_rt_final_YYYYMMDD.csv`, `lmp_5min_YYYYMMDD_HH-HH.csv` | `Marginal Loss Component`. Prelim dosyada `Loss` | Canlı okundu |
| MISO | `YYYYMMDD_da_expost_lmp.csv`, `YYYYMMDD_da_exante_lmp.csv`, `..._rt_lmp_final.csv` | Satır `Node, Type, Value`, `Value = MLC`, sütunlar `HE 1` ile `HE 24` | Canlı okundu |
| PJM | Data Miner 2 `da_hrl_lmps`, `rt_hrl_lmps`, `rt_fivemin_hrl_lmps` | `marginal_loss_price_da`, `marginal_loss_price_rt` | Anahtar gerekir, çağrılmadı. Alan adı PJM'in API kılavuzundan |
| SPP | `DA-LMP-SL-*.csv`, `RTBM-LMP-SL-*.csv`, bara için `RTBM-LMP-B-*` | `MLC` | Yayımlanan örnek dosya okundu |
| NYISO | `damlbmp`, `realtime` CSV | `Marginal Cost Losses ($/MWHr)` | Açılmadı. Alan adı ikincil kaynaktan |
| CAISO | OASIS `PRC_LMP`, `PRC_INTVL_LMP` | `LMP_TYPE = MCL` | Açılmadı. Alan adı ikincil kaynaktan |
| ERCOT | `NP6-788-CD`, `NP6-787-CD` | Kayıp alanı yok: `SCEDTimestamp`, `settlementPoint`, `LMP` | API spec okundu |

**Geri dağıtım kalemleri.** PJM faturasında "Transmission Losses (Day-ahead)", "Transmission Losses (Balancing)" ve "Transmission Losses credits" (Manual 29, Rev. 32). MISO'da `RT_LOSS_DIST`, belirleyici `LP_FCT`. Bu kalemler katılımcı uzlaştırma verisidir. PJM için piyasa izleyicisi yıllık toplamları yayımlar (2025 SOM, Tablo 11-44).

**Örtük MLSF.** Enerji fiyatı açık olan her dosyada $MLSF_i=-MLC_i/MEC$ ile geri hesaplanır. MISO'da önce MEC'i türet. Bir saatte birden fazla MEC bulursan birleştirme hatalıdır, 2026-11-01 HE1 dosyasında tek değer vardır.
:::
