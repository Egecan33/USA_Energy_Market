---
id: ortak-optimizasyon
track: rezerv
title: "Ortak optimizasyon: rezerv fiyatı LMP'ye nasıl girer"
minutes: 30
status: dogrulandi
as_of: 2026-12-28
labs: [rezerv-kitlik]
sources:
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27 (yürürlük 2026-09-30)"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "4.3, 5.2, 5.2.1 ile 5.2.3, 5.2.5.1, 5.2.5.2"
  - title: "PJM Manual 11: Energy and Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "2.2, 2.8, 2.9, 2.9.1, 3.6, 3.7.6, 4.3.3, 4.4.1, 4.4.5"
  - title: "PJM Operating Agreement, Schedule 1"
    url: "https://www.pjm.com/pjmfiles/directory/merged-tariffs/oa.pdf"
    section: "2.5(a), 2.5.1(a)"
  - title: "PJM, Formation of Locational Marginal Pricing and its System Energy Component During Reserve Shortage Events (2023-03-07)"
    url: "https://www.pjm.com/-/media/DotCom/markets-ops/energy/real-time/reserve-shortage-pricing-paper.pdf"
    section: "s. 4-6, 3,700 dolarlık tavan"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "4.2, 6, 7, 19"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 3"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec3.pdf"
    section: "Kıtlık aralığı sayıları, Ocak-Eylül 2026, 3,700 dolarlık tavan"
  - title: "Monitoring Analytics, PJM State of the Market Q3 2026, Section 10"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec10.pdf"
    section: "Regulation Market, birlikte optimizasyon ve iki faz"
  - title: "ISO-NE Market Rule 1, Sections 1 to 12 (sayfa tarihi 2026-11-01)"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.2.7A(b), III.2.7A(c)"
  - title: "ISO-NE IMM Markets Primer (2025)"
    url: "https://www.iso-ne.com/static-assets/documents/100023/imm-markets-primer.pdf"
    section: "6.4.2, s. 54, participation payment principle"
  - title: "ISO-NE 2025 EMM Report"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/ISO-NE-2025-EMM-Report_Final.pdf"
    section: "s. 52"
  - title: "NYISO Market Services Tariff, Rate Schedule 3 ve 4 (15.4 yürürlük 2026-09-16, ER25-2382-002)"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "15.3.5.3, 15.4.4.3, 15.4.5.1, 15.4.6.1"
  - title: "SPP Integrated Marketplace Protocols v121 (2026-11-03)"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "4.1.5(2)(a)"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 147, 160-162"
  - title: "ERCOT Nodal Protocols, Section 4 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "4.4.12, s. 4-80 ile 4-84, ASDC ve AORDC"
  - title: "ERCOT Nodal Protocols, Section 6 (2026-12-01)"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "6.5.7.3(14)(d), fiyat tavanı"
  - title: "ERCOT 2026 Biennial Report on ORDC and ASDC (2026-11-04)"
    url: "https://www.ercot.com/files/docs/2026/11/11/ERCOT-2026-Biennial-Report-on-ORDC-and-ASDC-2026.11.04-.pdf"
    section: "PDF s. 11, PUCT kararı 2026-08-20"
  - title: "FERC Order 825, 81 FR 42882 (2016-06-30)"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Kıtlık fiyatı kuralı"
  - title: "18 CFR 35.28(g)(1)(iv)(A)"
    url: "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-18?part=35&section=35.28"
    section: "(g)(1)(iv)(A)"
  - title: "MISO Market Reports, ASM MCP dosyaları (okuma 2026-12-28)"
    url: "https://docs.misoenergy.org/marketreports/20261030_asm_expost_damcp.csv"
    section: "MCP Type, HE 1 ile HE 24"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "/np4-188-cd/dam_clear_price_for_cap, /np6-332-cd, /np6-331-cd, /np4-212-cd"
  - title: "SPP Markets Public Data Guide and Samples v36 (2026-09-17)"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "DA-MCP ve RTBM-MCP dosyaları"
  - title: "gridstatus istemci kodu, pjm.py (ikincil kaynak, alan adları)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/pjm.py"
    section: "reserve_market_results, da_reserve_market_results"
  - title: "gridstatus istemci kodu, ercot.py (ikincil kaynak, rapor numaraları)"
    url: "https://raw.githubusercontent.com/gridstatus/gridstatus/main/gridstatus/ercot.py"
    section: "24891, 24893, 24898"
quiz:
  - q: "Bir ünite hem enerji hem rezerv satıyor ve tüm sınırlarının içinde. Enerji teklifi $40, rezerv teklifi $3, LMP $70. Rezerv fiyatı kaç dolardır?"
    choices: ["$3", "$30", "$33", "$70"]
    answer: 2
    why: "Rezerv fiyatı, rezerv teklifi artı vazgeçilen enerji marjıdır: 3 + (70 - 40) = 33. $3 yalnız teklifi sayar, $30 teklifi unutur. Ünite iki ürünü birden sattığına göre, iki satıştan da aynı marjı almalıdır."
  - q: "Sistem kıtlıkta ve rezerv fiyatı $850 basamağında. Sıradaki MW enerji teklifi $28, rezerv teklifi $1 olan üniteden geliyor. Bu ünite rezerv limitinde değil. LMP kaç dolardır?"
    choices: ["$850", "$877", "$878", "$879"]
    answer: 1
    why: "Bir MW daha yük, üniteyi $28 enerjiye iter, $1 rezerv maliyetini geri kazandırır ve bir MW daha $850 eksik bırakır: 28 + 850 - 1 = 877. MISO'nun yayımladığı $1,117 aynı hesaptır: 20 + 1,100 - 3."
  - q: "Örnek 1'de D = 178 için B ünitesinde 0 + (870 - 50) = 820 çıkıyor, oysa rezerv fiyatı $850. Fark neden var?"
    choices: ["Çözücü yuvarlama hatası yapmıştır", "B rezerv limiti olan 20 MW'ta, bu yüzden formüldeki kappa 30 dolardır", "Kıtlıkta özdeşlik hiçbir ünitede çalışmaz", "B'nin kapasite kısıtı bağlayıcı değildir"]
    answer: 1
    why: "B rezerv limitindedir, daha fazla rezerv satamaz. Fiyatla kendi marjı arasındaki $30, bu limitin gölge fiyatıdır: 850 - 0 - 820 = 30. Limitin içinde olan A için özdeşlik kapanır: 0 + (870 - 20) = 850."
  - q: "Örnek 1'de D = 150. A ünitesi $30 opportunity cost'u rezerv teklifine yazarak $0 yerine $30 teklif ediyor. Modelin çözümünde rezerv fiyatı ne olur?"
    choices: ["$30, çünkü fiyat zaten opportunity cost'tur", "$50, çünkü LMP'ye eşit olur", "$60, çünkü A'nın marjı teklifin üstüne eklenir", "$0, çünkü kıtlık yoktur"]
    answer: 2
    why: "Optimizasyon vazgeçilen marjı kendisi ekler: 30 + (50 - 20) = 60. Teklife yazılan opportunity cost iki kez sayılır. Doğru rezerv teklifi, enerji marjı dışında kalan gerçek maliyettir."
  - q: "MISO'nun yayımladığı örnekte gölge fiyatlar OR = 8, RS = 1, RR = 0. Hiçbir ünite Spinning Reserve temizlemedi. Spinning MCP kaç dolardır?"
    choices: ["$0, çünkü temizlenen miktar sıfırdır", "$1", "$8", "$9"]
    answer: 3
    why: "Fiyat temizlenen miktardan değil, ürünün saydığı kısıtlardan gelir. Spin, Regulation artı Spin kısıtına ve toplam Operating Reserve kısıtına sayılır: 8 + 1 = 9. Sıfır çıkan miktar, ucuz Regulation'ın Spin'in yerini almasıdır."
---

Co-optimization, yani ortak optimizasyon, enerji ve rezervi tek bir matematik probleminde birlikte temizler. Bir MW kapasite aynı anda ya enerji üretir ya rezerv olarak boş bekler, ikisini birden yapamaz. Bu yüzden iki ürünün fiyatı birbirine bağlıdır. Rezerv kıtlaşınca bedeli LMP'ye girer, yani her MWh enerjinin fiyatına eklenir. MISO'nun yayımladığı örnekte kimse $25 üstünde enerji teklifi vermez, ama LMP $1,117 çıkar. Bunun nedeni rezerv kıtlığıdır ve tutarın kaynağını bu derste satır satır gösteriyoruz. ABD'de bu artık standart tasarımdır: ERCOT gerçek zamanlı ortak optimizasyona 2025-12-05'te geçti. ERCOT'un piyasa izleyicisi 2025 raporunda bu tasarımın yararını tartışmasız sayar ve bütün ISO'ların uyguladığını yazar.

## Nasıl çalışır

**Terimler.** ISO veya RTO, bölgesel şebeke ve piyasa işletmecisidir. LMP (locational marginal price), bir noktada bir MWh daha enerjinin maliyetidir. SCED (security-constrained economic dispatch), beş dakikada bir çalışan gerçek zamanlı dağıtım optimizasyonudur. MCP (market clearing price), rezervin temizlenen fiyatıdır. ERCOT aynı fiyata MCPC der. Gölge fiyat (shadow price), bir kısıtı bir birim gevşetmenin hedef fonksiyonunda yarattığı değişimdir.

Operatör her aralıkta tek bir problem çözer. Toplam maliyeti en aza indirir, yükü karşılar ve rezerv gereksinimini sağlar. Bir ünitenin sınırı ortaktır: enerji artı rezerv, kapasiteyi aşamaz. Tek çözüm iki fiyat üretir. Yük dengesinin gölge fiyatı LMP'dir. Rezerv gereksiniminin gölge fiyatı MCP'dir.

Yük artarken sistem üç durumdan geçer.

1. **Rezerv bol.** Rezervi boş kapasiteden ucuza karşılarsın. MCP en pahalı kabul edilen rezerv teklifidir, çoğu zaman birkaç dolar.
2. **Opportunity cost.** Boş kapasite azalır. Bir MW daha rezerv için ucuz bir üniteyi enerjiden geri çekip pahalı üniteyi çalıştırman gerekir. Kıtlık yoktur, ama MCP vazgeçilen enerji marjı kadar yükselir. Opportunity cost, seçilmeyen işin kârıdır.
3. **Kıtlık.** Yükü karşılayınca rezerv eksik kalır. Burada piyasa kendine bir sınır koyar: rezervi hangi fiyata kadar tutacağını önceden söyler. PJM buna **penalty factor** der. MISO'nun eğrisi ORDC (operating reserve demand curve), ERCOT'unki ASDC (ancillary service demand curve) adını taşır. MCP bu eğrinin basamağına oturur. Yükün sıradaki MW'ı bir MW rezervi yok ettiği için, aynı değer LMP'ye de geçer.

Üçüncü durumun sonucu önemlidir: kıtlık bir enerji olayıdır. Rezerv piyasasına hiç girmeyen biri bile, enerji pozisyonu varsa kıtlığın bedelini LMP üzerinden öder veya kazanır. PJM'in Manual 11 §2.2 metni kıtlığın nereye düştüğünü söyler: System Energy Price, rezerv eksikliğinde penalty factor'ün bir kısmını içerebilir.

Fiyatın kendisi üreticiyi kayıtsız bırakır. MW'ını enerji olarak satan da rezerv olarak tutan da aynı marjı alır. MISO bunu açıkça yazar: ortak çözümde teklif maliyeti ve opportunity cost temizleme fiyatlarıyla geri kazanılır, bu yüzden ayrı opportunity cost hesabı gereksizdir (BPM-002 §5.2). PJM Operating Agreement Schedule 1 §2.5(a) aynı bağı enerji tarafından söyler: marjinal MW rezervi enerjiye çevirerek geliyorsa LMP bu takasın opportunity cost'unu içerir.

Birden çok rezerv ürünü varsa ürünler iç içedir. Regulation, operatörün kontrol sinyalini saniyeler içinde izleyen üründür ve Spinning Reserve yerine geçebilir. Spinning, yani senkron bekleyen rezerv de Supplemental Reserve yerine geçebilir. ISO-NE'nin izleyicisi kuralı participation payment principle diye adlandırır: bir ürün, doldurmaya yardım ettiği her rezerv kısıtı için ödeme alır.

**Yürürlük tarihleri, 2026-12-28 itibarıyla:**

| Tarih | Piyasa | Değişiklik |
|---|---|---|
| 2025-03-01 | ISO-NE | Day-Ahead Ancillary Services başladı. Dört ürün enerjiyle birlikte optimize edilir, çizelgeler gerçek zaman fiyatına bağlı call opsiyonu gibi uzlaşır |
| 2025-10-01 | PJM | Regulation yeniden tasarımı, 1. faz: tek sinyal, tek ürün. Regulation zaten synchronized reserve ve enerjiyle birlikte optimize ediliyordu |
| 2025-12-05 | ERCOT | RTC+B (Real-Time Co-optimization plus Batteries) devreye girdi, ORDC eklentisi bitti, yerine ASDC geldi. PUCT 2026-08-20'de ASDC'lerin eski toplam ORDC'ye bağlı kalmak zorunda olmadığına karar verdi; ERCOT 2027'de değişiklik önermeyi bekliyor |
| 2026-12-01 | PJM | Regulation yeniden tasarımı, 2. faz: iki ürün, RegUp ve RegDn, her birinin kendi gereksinimi ve fiyatı |

## Hesap

Tek bölge, tek rezerv ürünü, basamaklı kıtlık eğrisi. Köşeli parantez kısıtın gölge fiyatını gösterir.

::: formul
$$
\min_{g,r,s}\ \sum_i c_i g_i+\sum_i \rho_i r_i+\sum_k V_k s_k
$$

$$
\sum_i g_i=D\ [\lambda],\qquad \sum_i r_i+\sum_k s_k\ge R\ [\mu]
$$

$$
g_i+r_i\le\bar P_i\ [\nu_i],\qquad r_i\le\bar r_i\ [\kappa_i],\qquad 0\le s_k\le w_k
$$
:::

| Terim | Anlamı | Birim |
|---|---|---|
| $g_i$ | Ünite $i$ enerji üretimi | MW |
| $r_i$ | Ünite $i$ rezerv ataması | MW |
| $s_k$ | Eğrinin $k$ basamağında eksik kalan rezerv | MW |
| $c_i$ | Enerji teklifi | \$/MWh |
| $\rho_i$ | Rezerv teklifi | \$/MW-saat |
| $V_k$ | $k$ basamağının değeri, penalty factor | \$/MW-saat |
| $w_k$ | $k$ basamağının genişliği | MW |
| $D$ | Yük | MW |
| $R$ | Rezerv gereksinimi | MW |
| $\bar P_i$ | Ünite kapasitesi | MW |
| $\bar r_i$ | Rezerv limiti, çoğunlukla rampadan gelir | MW |
| $\lambda$ | Bir MWh daha yükün maliyeti, burada LMP | \$/MWh |
| $\mu$ | Bir MW daha gereksinimin maliyeti, yani MCP | \$/MW-saat |
| $\nu_i$ | Ünitede bir MW daha kapasitenin değeri | \$/MW-saat |
| $\kappa_i$ | Bir MW daha rezerv limitinin değeri | \$/MW-saat |

Kısıtın gölge fiyatları hedefin türevidir. $g_i>0$ ve $r_i>0$ olan, enerji sınırına dayanmamış bir ünitede durağanlık koşulları şunu verir:

::: formul
$$
\lambda=c_i+\nu_i,\qquad \mu=\rho_i+\nu_i+\kappa_i
$$

Kapasite kirası $\nu_i$ iki eşitlikte de ortaktır. Onu yok et:

$$
\boxed{\ \mu=\rho_i+(\lambda-c_i)+\kappa_i\ }\qquad\Longleftrightarrow\qquad\boxed{\ \lambda=c_i+\mu-\rho_i-\kappa_i\ }
$$

Bir kıtlık basamağı kısmen kullanılıyorsa, yani $0<s_k<w_k$ ise, durağanlık $\mu=V_k$ verir. Ünite rezerv limitinde değilse, yani $\kappa_i=0$ ise:

$$
\lambda=c_i+V_k-\rho_i
$$
:::

Bu derivasyon standart LP dualitesidir. Tek bir tarife maddesi onu bu biçimde yazmaz. Dayandığı kural metinleri aşağıdaki tablodadır. Formül şunu der: rezerv fiyatı, rezerv teklifi artı vazgeçilen enerji marjıdır. Kıtlıkta sıradaki MW yük, $c_i$ kadar enerji maliyeti ekler, $\rho_i$ kadar rezerv maliyeti kurtarır ve $V_k$ kadar eksik rezerv yaratır.

Eğrinin iki yazımı aynı sonucu verir. Yukarıdaki biçim eksik rezerve ceza yazar. Laboratuvar aynı eğriyi talep olarak yazar: en küçük $\sum_i c_i g_i-\sum_k V_k x_k$, $x_k$ değer verilen rezerv MW'ıdır. Kodda iki biçimi de çözdük. Üç yükte de LMP ve MCP aynı çıktı.

Birden çok ürün varsa her ürünün fiyatı, saydığı kısıtların gölge fiyat toplamıdır. MISO için:

::: formul
$$
\mathrm{MCP}_{REG}=OR+RS+RR+GOR+GRS,\quad \mathrm{MCP}_{SPIN,G}=OR+RS+GOR+GRS,\quad \mathrm{MCP}_{SUPP,G}=OR+GOR
$$
:::

$OR$ toplam Operating Reserve kısıtının, $RS$ Regulating artı Spinning kısıtının, $RR$ Regulating kısıtının gölge fiyatıdır. $GOR$ ve $GRS$ üretim tabanlı asgari kısıtlardır. Hepsi \$/MW-saat cinsindendir.

**Piyasalar arasındaki fark:**

| Piyasa | Fiyat kuralı | Opportunity cost nerede | Kural |
|---|---|---|---|
| MISO | Yukarıdaki gölge fiyat toplamı | MCP içinde. Ayrı hesap "unnecessary" | BPM-002 r27 §5.2, §5.2.3 |
| PJM | $\mathrm{SecRMCP}=\pi_{30}$, $\mathrm{NSRMCP}=\min(\pi_{30}+\pi_{PR},1{,}275)$, $\mathrm{SRMCP}=\min(\pi_{30}+\pi_{PR}+\pi_{SR},1{,}700)$. Basamaklar $850 ve $300 | Fiyat ürün ikamesini içerir. RegUp ve RegDn fiyatları vazgeçilen kârı hesaba katar. Ayrıca LOC (lost opportunity cost) kredileri vardır | M11 §3.6, §4.3.3, §4.4.5. M28 §4.2, §6, §7, §19 |
| NYISO | $P_{Spin}^{West}=SP_1+SP_2+SP_3$ | $SP$, 30 dakika, 10 dakika ve spinning kısıtlarının gölge fiyatıdır, bu yüzden vazgeçilen enerji marjını taşır. Regulation sağlayanlar ayrıca margin assurance ve bid cost guarantee alabilir | MST 15.4.5.1, 15.4.6.1, 15.3.5.3 |
| ISO-NE | $P_{TMNSR}=\pi_{10}+P_{TMOR}$, $P_{TMSR}=\pi_{Spin}+P_{TMNSR}$ | Kıtlık dışında fiyat, en yüksek birime özgü opportunity cost'tur: LMP eksi yeniden dağıtılan kaynağın teklifi | Market Rule 1 III.2.7A(b) ve (c) |
| SPP | Eksik ürünün fiyatı üst ürünlere ve LMP'ye yansır. Metnin örneği: 50 MW Supplemental eksikliğinde $1,100/MW, Spin ve Regulation-Up MCP'sinde ve enerji LMP'sinde görünür | Ortak çözümün içinde | Protocols v121 §4.1.5(2)(a) |
| ERCOT | 2025-12-05'ten beri her SCED aralığında ürün başına MCPC ve eğimli ASDC. Kısmi yüklü ünite için $\lambda=c_i+\mathrm{MCPC}_p-\rho_{ip}$ | SCED içinde | Eğriler ve tavan Nodal Protocols 4.4.12 ve 6.5.7.3(14)(d)'dedir: system lambda ve MCPC, VOLL'de durur. Formül standart formdur, ERCOT'un kendi yazımı değildir ve bu tavandan önce geçerlidir |

CAISO'nun sitesi ağımızdan açılmıyor, bu yüzden CAISO tabloda yok.

PJM'de enerji bileşeninin kendi tavanı vardır. Tablodaki $1,275 ve $1,700 tavanları rezerve ödenen fiyatı sınırlar, LMP'yi değil: LMP gölge fiyatların tam toplamını alır. M11 §2.9, rezerv kıtlığında enerji bileşeninin en çok $2,000 enerji teklif tavanı artı $1,700 olabileceğini yazar. $1,700, birinci basamağın iki katıdır:

::: formul
$$
\mathrm{LMP}^{energy}_{\max}=2{,}000+2\times 850=3{,}700\ \ \$/\text{MWh}
$$
:::

Tavana tıkanıklık ve kayıp bileşenleri dahil değildir. PJM'in 2023 makalesi bunu system energy price üzerindeki idari bir tavan olarak anlatır, IMM ise tavanın pricing run sonucuna, optimizasyonun dışında uygulandığını yazar. Rakamlar `ceza-faktorleri` dersinde çözülür.

::: dikkat
**Özdeşlik sınır içindeki ünite içindir.** Yalnız $g_i>0$ ve $r_i>0$ olan ünitede kullan, $\kappa_i$ terimini de atma. $r_i=0$ ise eşitlik yerine eşitsizlik vardır: $\mu\le\rho_i+\nu_i$. Enerji üretmeyen ünitede de $\lambda$ bağı kurulmaz.
:::

::: dikkat
**Birim tuzağı.** ABD belgeleri rezerv fiyatını çoğu zaman \$/MWh yazar. Oysa bu MW başına saatlik ücrettir, üretilen enerji değil. Beş dakikalık aralıkta ödeme 12'ye bölünür. Örnek: 100 MW için $300 fiyat, bir aralıkta $2,500 eder.
:::

::: dikkat
**Kıtlık fiyatını tetikleyen fiyatlama çalışmasıdır, sahadaki durum değil.** 18 CFR 35.28(g)(1)(iv)(A), kıtlık fiyatını enerji veya rezerv eksikliğinin "is indicated during the pricing of resources for that interval" olduğu aralıklar için ister. Ocak-Eylül 2026'da PJM'de 3,342 beş dakikalık aralıkta en az bir gerçek zamanlı SCED çözümü eksik kaldı. Yalnız 345 aralık, 36 günde, kıtlık fiyatı aldı. Bu sayı, eksik çözüm görülen aralıkların yüzde 10.3'üne denk gelir.
:::

## Örnek

::: ornek
**Örnek 1: üç yük, iki ünite.** Rakamlar öğretim amaçlıdır, piyasa verisi değildir. Yalnız $850 ve $300 PJM'in basamak değerleridir, genişlikler uydurmadır. HiGHS çözücüsüyle çözdük, her fiyatı problemi bir MW fazlayla yeniden çözerek doğruladık.

| Ünite | Enerji teklifi | Kapasite | Rezerv limiti | Rezerv teklifi |
|---|---:|---:|---:|---:|
| A | $20 | 100 MW | 30 MW | $0 |
| B | $50 | 100 MW | 20 MW | $0 |

Rezerv eğrisi: ilk 25 MW $850 değerinde, sonraki 10 MW $300 değerinde. Tam gereksinim 35 MW.

**D = 150 MW. Kıtlık yok.**

1. Boş kapasite: 200 - 150 = 50 MW. Bu, 35 MW için yeterli.
2. B 20 MW rezerv limitinin tamamını verir, çünkü B enerjide pahalıdır. Kalan 15 MW A'dan gelir.
3. A'nın enerjisi 100 - 15 = 85 MW. B'nin enerjisi 150 - 85 = 65 MW.
4. Sıradaki enerji MW'ı B'den gelir: LMP = $50.
5. Bir MW daha rezerv A'dan gelmek zorunda. A enerjiden çekilir, B yerine geçer: 50 - 20 = **$30**. Herkesin rezerv teklifi $0 olduğu halde MCP $30'dur. Bu saf opportunity cost'tur.

**D = 170 MW. 300 dolarlık basamak.**

1. Boş kapasite: 200 - 170 = 30 MW. Rezerv 35 - 30 = 5 MW eksik.
2. B en çok 80 MW enerji verir, çünkü 20 MW'ı rezervde kalır. A: 90 MW enerji, 10 MW rezerv.
3. Eksik, $300 basamağına düşer: MCP = $300.
4. Sıradaki MW yükü A karşılar: A'nın $20'si artı kaybedilen bir MW'ın $300 değeri. LMP = 20 + 300 = **$320**.
5. Aynı MW'ı B'den almak 50 + 300 = $350 ederdi. Çözüm A'yı seçer.

**D = 178 MW. 850 dolarlık basamak.**

1. Boş kapasite: 22 MW. Rezerv 13 MW eksik.
2. Dağıtım: A 98 MW enerji, 2 MW rezerv. B 80 MW enerji, 20 MW rezerv.
3. Rezerv 25 MW'ın altında, MCP = $850.
4. LMP = 20 + 850 = **$870**.

En çok $50 enerji teklifi veren bir sistemde fiyat $870 oldu. Fiyatı $20'lik ünite kurdu.

| D | $g_A$ | $g_B$ | $r_A$ | $r_B$ | LMP | MCP | $\nu_A$ | $\nu_B$ | $\kappa_B$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 150 | 85 | 65 | 15 | 20 | 50 | 30 | 30 | 0 | 30 |
| 170 | 90 | 80 | 10 | 20 | 320 | 300 | 300 | 270 | 30 |
| 178 | 98 | 80 | 2 | 20 | 870 | 850 | 850 | 820 | 30 |

**Özdeşlik kontrolü.** A limit içindedir, $\kappa_A=0$: D = 170 için $0+(320-20)=300$. B rezerv limitindedir: $0+(320-50)=270$, fiyata 30 eksik kalır. Eksik $\kappa_B=30$'dur.

**Yükü taradığımızda fiyat bölgeleri:**

| Yük aralığı | LMP | MCP | Durum |
|---|---:|---:|---|
| D ≤ 85 | 20 | 0 | Rezerv bol, A marjinal |
| 85 < D ≤ 165 | 50 | 30 | Opportunity cost |
| 165 < D ≤ 175 | 320 | 300 | Kıtlık, ikinci basamak |
| 175 < D ≤ 180 | 870 | 850 | Kıtlık, birinci basamak, A marjinal |
| 180 < D ≤ 200 | 900 | 850 | A'nın rezervi bitti, B marjinal: 50 + 850 |

200 MW üstünde model çözümsüzdür, çünkü enerji de eksik kalır. Gerçek piyasada MISO bu durumda bütün LMP ve MCP'leri VOLL'a (value of lost load) eşitler.

**Bir saatlik para akışı.** Gerçek uzlaşma beş dakikalık aralıklarla yürür. Burada aralığın bir saat sürdüğünü ve rezerv bedelini yükün ödediğini varsayıyoruz.

| D | Yükün enerji faturası | Rezerv ödemesi | Toplam | Üretimin enerji maliyeti | A'da bir MW'ın marjı: enerji, rezerv |
|---:|---:|---:|---:|---:|---:|
| 150 | $7,500 | $1,050 | $8,550 | $4,950 | $30, $30 |
| 170 | $54,400 | $9,000 | $63,400 | $5,800 | $300, $300 |
| 178 | $154,860 | $18,700 | $173,560 | $5,960 | $850, $850 |

Son kolon kayıtsızlığı gösterir: A'nın MW'ı hangi üründe olursa olsun aynı marjı alır. D = 178'de yükün enerji faturası, üretimin enerji maliyetinin 26 katıdır. Bu fark maliyet değildir, kıtlık sinyalidir.

**Ayrı temizleme ne kadar pahalı?** Aynı D = 150 için rezervi enerjiden önce A'ya 30 MW, B'ye 5 MW sabitlediğimizi varsayalım. A en çok 70 MW enerji verir, B 80 MW. Enerji maliyeti $5,400 olur. Ortak çözümde $4,950'ydi. Fark saatte **$450**.
:::

::: dikkat
**Opportunity cost'u teklife yazma.** Optimizasyon vazgeçilen marjı kendisi ekler. D = 150'de A rezerv teklifini $0'dan $30'a çıkarırsa, dağıtım aynı kalır ama MCP $30'dan **$60**'a çıkar: 30 + (50 - 20). A'nın rezerv geliri $450'den $900'e yükselir. Teklife yazılan opportunity cost iki kez sayılmıştır. Rezerv teklifi, enerji marjının dışındaki gerçek maliyet olmalıdır.
:::

::: ornek
**Örnek 2: beş rejim, üç ünite.** Rakamlar öğretim amaçlıdır. A 600 MW, enerji $20, rezerv $1, rezerv limiti 100 MW. B 400 MW, $35, $2, 100 MW. C 200 MW, $80, $3, 60 MW. Gereksinim 150 MW. İlk 50 MW eksiklik $300, daha derini $1,000 değerinde. Tek aralıklı bu modelde C sıfır enerjide de rezerv tutabilir.

| Yük | Enerji A, B, C | Rezerv A, B, C | Eksik | LMP | MCP | Rejim |
|---:|---|---|---:|---:|---:|---|
| 700 | 600, 100, 0 | 0, 100, 50 | 0 | 35 | 3 | Bol, fiyat C'nin teklifi |
| 950 | 600, 310, 40 | 0, 90, 60 | 0 | 80 | 47 | Opportunity cost: 2 + (80 - 35) |
| 1,060 | 600, 320, 140 | 0, 80, 60 | 10 | 333 | 300 | Birinci basamak: 35 + 300 - 2 |
| 1,120 | 600, 380, 140 | 0, 20, 60 | 70 | 1,033 | 1,000 | İkinci basamak: 35 + 1,000 - 2 |
| 1,170 | 600, 400, 170 | 0, 0, 30 | 120 | 1,077 | 1,000 | Marjinal ünite artık C: 80 + 1,000 - 3 |

Her LMP ve MCP, problemi bir MW fazlayla yeniden çözüp farkı alarak da aynı çıktı.

950 satırı dersin özüdür. Kıtlık yok, hiçbir ünite $3 üstünde rezerv teklifi vermedi, ama MCP $47. Marjinal rezerv MW'ı için B enerjiden çekilir, yerine $80'lik C çalışır. $47'nin yüzde 95.7'si vazgeçilen enerji marjıdır. Sıkı saatte rezerv teklifinin önemi azdır, enerji teklifleri belirleyicidir.

**Sınır rejimleri.**

- Yük 950, C ünitesi: 60 MW rezerv limitinde. $3+(80-80)=3$, fiyat 47. Fark limitin gölge fiyatıdır: $\kappa_C=44$.
- Yük 1,170, B ünitesi: 400 MW kapasitede, rezervi sıfır. Kirası $\nu_B=1{,}077-35=1{,}042$. Eşitlik uygulanmaz, çünkü $r_B=0$. Geçerli olan eşitsizliktir: $2+1{,}042=1{,}044\ge 1{,}000$. B rezerv satmak istemez.
- Yük 1,170, C ünitesi: sınır içinde. $3+(1{,}077-80)=1{,}000$, fiyata eşit.
:::

::: ornek
**Örnek 3: MISO'nun yayımladığı iki örnek.** Girdiler ve "yayımlanan" sonuçlar BPM-002 r27 §5.2.5.1 ve §5.2.5.2'den gelir. Bunlar kılavuz örnekleridir, piyasa verisi değildir. Aynı girdileri kendi LP'mizle çözdük, her fiyat tuttu. İkinci örnekte G1, Spin ve Supplemental'ı aynı $3'ten teklif eder, bu yüzden ikisi arasındaki pay eşitliktir; tablo MISO'nun payını gösterir, maliyeti aynıdır.

*§5.2.5.1, kıtlık yok.* G1 800 MW: enerji $20, Regulation $4, Spin $5, Supplemental $6. G2 800 MW: $25, $11, $10, $9. G3 çevrimdışı, 200 MW, Supplemental $8. Yük 1,300 MW. Gereksinimler: Regulation 50 MW, Regulation artı Spin 100 MW, Operating Reserve 150 MW.

| Büyüklük | Yayımlanan | Çözücü |
|---|---:|---:|
| G1, G2 enerji | 700, 600 | 700, 600 |
| G1 Regulation | 100 | 100 |
| G3 Supplemental | 50 | 50 |
| LMP | 25 | 25.00 |
| Regulation MCP | 9 | 9.00 |
| Spinning MCP | 9 | 9.00 |
| Supplemental MCP | 8 | 8.00 |

1. Gölge fiyatlar: $OR=8$, $RS=1$, $RR=0$.
2. Fiyatlar kısıt toplamıdır: Regulation 8 + 1 + 0 = 9, Spin 8 + 1 = 9, Supplemental 8.
3. Özdeşlik: Regulation MCP $=4+(25-20)=9$.
4. G1'in Regulation teklifi ($4), Spin teklifinden ($5) ucuzdur. Regulation, Spin'in yerine geçer ve 100 MW temizlenir. Temizlenen Spin sıfırdır, ama fiyatı yine $9'dur.

*§5.2.5.2, 1,100 dolarlık kıtlık.* G1: $20, $4, $3, $3. G2: $25, $10, $9, Supplemental teklifi yok. Yük 1,475 MW, aynı üç gereksinim.

| Büyüklük | Yayımlanan | Çözücü |
|---|---:|---:|
| G1, G2 enerji | 675, 800 | 675, 800 |
| G1 Regulation, Spin, Supplemental | 50, 50, 25 | 50, 50, 25 |
| LMP | 1,117 | 1,117.00 |
| Regulation MCP | 1,101 | 1,101.00 |
| Spinning ve Supplemental MCP | 1,100 | 1,100.00 |

1. Kapasite 1,600 MW, yük 1,475 MW, boş kalan 125 MW. Gereksinim 150 MW. Eksik 25 MW.
2. Gölge fiyatlar: $OR=1{,}100$, $RS=0$, $RR=1$.
3. Bir MW daha yük: G1 enerjisi +$20. G1 Supplemental'ı bir MW azalır, -$3. Eksiklik bir MW artar, +$1,100.
4. Toplam: 20 - 3 + 1,100 = **$1,117**. Bu, $\lambda=c_i+V_k-\rho_i$ formülünün ta kendisidir.
5. Regulation: $4+(1{,}117-20)=1{,}101$. Spin: $3+(1{,}117-20)=1{,}100$. Hepsi G1 üzerinde kapanır.
6. G2 tam kapasitede enerji üretir, kirası $1{,}117-25=1{,}092$'dir.
:::

## Laboratuvar

Yükü 150 MW'tan 178 MW'a çıkar ve LMP'nin 165 ve 175 MW eşiklerinde nasıl sıçradığını izle.

{{lab:rezerv-kitlik}}

## Veride nerede görürsün

::: veri
**MISO.** Girişsiz CSV: `docs.misoenergy.org/marketreports/YYYYMMDD_asm_expost_damcp.csv` gün öncesi, `_asm_rtmcp_prelim.csv` ve `_asm_rtmcp_final.csv` gerçek zaman. Satırda düğüm veya bölge, `MCP Type`, sonra `HE 1` ile `HE 24` gelir (saatler EST). Tipler: `GENREGMCP`, `GENSPINMCP`, `GENSUPPMCP`, `DEMREGMCP`, `DEMSPINMCP`, `DEMSUPPMCP`, `REGMILEAGEMCP` (yalnız gerçek zaman). İki gerçek zaman dosyası da "Not settlement quality data" notunu taşır. Prelim dosya birkaç hafta sonra kaldırılır. LMP aynı yerde: `_da_expost_lmp.csv`, `_rt_lmp_final.csv`.

Gerçek veri, 2026-10-30, MISO geneli, \$/MW-saat:

| Tip | Gün öncesi ort., en az, en çok | Gerçek zaman final ort., en az, en çok |
|---|---:|---:|
| `GENREGMCP` | 20.08, 17.16, 28.03 | 17.07, 12.57, 24.86 |
| `GENSPINMCP` | 2.82, 0.50, 7.00 | 1.16, 0.18, 3.85 |
| `GENSUPPMCP` | 0.26, 0.18, 1.35 | 0.16, 0.15, 0.17 |

Regulation, Spin ve Supplemental sırası iç içe yapıyı gösterir: üst ürün alt ürünün altında fiyatlanmaz.

**PJM.** Data Miner 2 beslemeleri `reserve_market_results` ve `da_reserve_market_results`. Alanlar `service`, `mcp`, `mcp_capped`, `as_req_mw`, `total_mw`, `as_mw`. Alan adları gridstatus kodundan gelir, yani ikincil kaynaktır. Regulation için M11 §3.7.6 `ancillary_services_fivemin_hrl` beslemesini adlandırır. `api.pjm.com` API anahtarı ister. LMP tarafı `rt_fivemin_hrl_lmps` ve `da_hrl_lmps`, enerji, tıkanıklık ve kayıp kolonlarıyla.

**ERCOT.** Gün öncesi: NP4-188-CD, `/np4-188-cd/dam_clear_price_for_cap`, `ancillaryType` ve `MCPC` alanları. Gerçek zaman: NP6-332-CD (rapor 24891) SCED aralığı başına MCPC, NP6-331-CD (24898) on beş dakikalık sürüm. Eğriler: NP4-212-CD (24893), kolonlar `ASType`, `DemandCurvePoint`, `Quantity`, `Price`. LMP: NP6-788-CD. Beş haneli rapor numaraları ve eğri kolonları gridstatus kodundan gelir, yani ikincil kaynaktır.

**ISO-NE.** `iso-ne.com/transform/csv/daasreservedata` gün öncesi temizleme fiyatları, `finalhourlyreserveprice` gerçek zaman nihai saatlik fiyat. Tarayıcıda giriş gerekmez. Düz bir betik indirmesi reddedilir (2026-12-28'de 403).

**NYISO.** `damasp` ve `rtasp` kümeleri (adlar gridstatus kodundan gelir, ikincil kaynaktır; NYISO'nun sitesi ağımızdan açılmıyor).

**SPP.** Portal sayfaları `da-mcp` ve `rtbm-mcp`, rezerv bölgesi başına saatlik ve beş dakikalık, kolonlar `RegUP`, `RegDN`, `Spin`, `Supp`, `RampUP`, `RampDN`, `UncUP`. Kolonlar SPP'nin Public Data Guide belgesindeki örnek dosyalardan gelir; portalın kendisi ağımızdan açılmıyor.

**LMP içinde kıtlığın ayrı kolonu yoktur.** Kıtlık enerji bileşenine düşer, PJM'de System Energy Price içindedir. Kaynağı görmek için LMP'yi MCP ile aynı aralıkta yan yana koy. Kapasite kirası $\nu_i$ hiçbir piyasada yayımlanmaz. Gecikmeyle yayımlanan ünite tekliflerinden $\lambda-c_i$ olarak bulunur.
:::
