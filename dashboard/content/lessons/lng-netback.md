---
id: lng-netback
track: gaz
title: "LNG: FOB fiyatı ve netback"
minutes: 20
status: taslak
as_of: 2026-11-01
labs: []
sources:
  - title: "Cheniere, uzun vadeli SPA basın bülteni (Ekim 2026)"
    url: "https://lngir.cheniere.com/news-events/press-releases/detail/348/cheniere-signs-long-term-sale-and-purchase-agreements-to"
    section: "Fiyat yapısı: Henry Hub endeksi artı sabit ücret, FOB"
  - title: "DOE, Natural Gas Imports and Exports Monthly, Ağustos 2026 (22 Ekim 2026'da yayımlandı)"
    url: "https://www.energy.gov/sites/default/files/2026-10/Natural%20Gas%20Imports%20and%20Exports%20Monthly%20August%202026.pdf"
    section: "Terminal bazında FOB ihraç fiyatları ve FOB tanımı"
  - title: "EIA, Today in Energy (2026-03-03): 2025 LNG SPA'ları"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67264"
    section: "SPA yapısı: FOB payı, süre, Henry Hub endeksi; 40 mtpa = 5,2 Bcf/d"
  - title: "EIA, Today in Energy (2026-04-28): Hormuz sonrası küresel fiyatlar"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67604"
    section: "TTF, JKM ve Henry Hub, 24 Nisan 2026'da biten hafta"
  - title: "EIA, Today in Energy (2026-09-01): 2026 ilk yarısı"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=68064"
    section: "1H26 TTF 14,74, JKM 15,56 USD/MMBtu; LNG ihracatı 17,4 Bcf/d"
  - title: "EIA, Henry Hub Natural Gas Spot Price, aylık seri"
    url: "https://www.eia.gov/dnav/ng/hist/rngwhhdM.htm"
    section: "Ocak-Haziran ve Ağustos 2026 aylık ortalamaları"
  - title: "NETL, Life Cycle GHG Perspective on Exporting LNG From the United States: 2019 Update"
    url: "https://www.energy.gov/sites/prod/files/2019/09/f66/2019%20NETL%20LCA-GHG%20Report.pdf"
    section: "Exhibit 5-9 ve 5-10: gemi parametreleri ve rotalar"
  - title: "ICE, Gulf Coast LNG (Platts) 1st Line Financial Future, sözleşme şartnamesi"
    url: "https://www.ice.com/api/productguide/spec/72270573/pdf"
    section: "Settlement: Platts FOB Gulf Coast Marker"
  - title: "ICE, TTF USD/MMBtu 1st Line, sözleşme şartnamesi"
    url: "https://www.ice.com/api/productguide/spec/68361290/pdf"
    section: "Settlement: günlük TTF settlement ortalaması, WM/Refinitiv kuru"
  - title: "ICE, JKM LNG, sözleşme şartnamesi"
    url: "https://www.ice.com/api/productguide/spec/6753280/pdf"
    section: "Settlement: Platts günlük değerlendirmesinin ortalaması"
  - title: "15 USC 717b, Natural Gas Act section 3"
    url: "https://www.law.cornell.edu/uscode/text/15/717b"
    section: "§717b(a) ve §717b(e)"
  - title: "DOE HGEO, doğal gaz ve LNG ihracat izni"
    url: "https://www.energy.gov/hgeo/how-obtain-authorization-import-andor-export-natural-gas-and-lng"
    section: "NGA section 3 izni"
  - title: "DOE, Rescission of Policy Statement on Export Commencement Deadlines (2025-04-02)"
    url: "https://www.federalregister.gov/documents/2025/04/02/2025-05592/rescission-of-policy-statement-on-export-commencement-deadlines-in-authorizations-to-export-natural"
    section: "2023 politikasının kaldırılması"
  - title: "FERC NOPR, RM26-2-001, Authorizations for Certain Activities at LNG Plants (2026-10-20, öneri)"
    url: "https://www.federalregister.gov/documents/2026/10/20/2026-21443/authorizations-for-certain-activities-at-liquefied-natural-gas-plants"
    section: "LNG blanket programı; görüş son tarihi 21 Aralık 2026"
  - title: "EIA, U.S. Liquefaction Capacity File, 3. çeyrek 2026 (dosya tarihi 2026-10-01)"
    url: "https://www.eia.gov/naturalgas/importsexports/liquefactioncapacity/U.S.liquefactioncapacity_2026_Q3.xlsx"
    section: "İnşa halindeki kapasite, terminal durumu"
  - title: "EIA, Natural Gas Weekly Update (son sayı 2026-01-22)"
    url: "https://www.eia.gov/naturalgas/weekly/"
    section: "Ocak 2026 feedgas boru hattı alımları; rapordan çıkış duyurusu"
  - title: "EIA, Today in Energy (2026-04-23): Golden Pass"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=67564"
    section: "Nominal ve peak kapasite"
  - title: "NGI, Freeport LNG feedgas kesintisi (2026-10-27, yalnız giriş paragrafı okundu)"
    url: "https://naturalgasintel.com/news/freeport-lng-feedgas-cuts-knock-us-demand-from-recent-highs/"
    section: "Giriş paragrafı"
quiz:
  - q: "Varış fiyatı 10,00 USD/MMBtu, regas 0,40, yield 0,96, freight yüklenen MMBtu başına 0,50. Netback kaçtır?"
    choices: ["9,100", "8,716", "8,736", "9,216"]
    answer: 1
    why: "Doğru sıra: önce regas düşülür, sonra yield uygulanır, freight en sonda ve tam düşülür. (10,00 − 0,40) × 0,96 − 0,50 = 8,716. 9,100 yield'i atlar. 9,216 freight'i atlar. 8,736 freight'i de yield ile çarpar, oysa freight yüklenen enerji üzerinden hesaplandı ve gemi kiralandığı için tam ödenir."
  - q: "Henry Hub 3,00, α 1,15, β 2,50 USD/MMBtu. β iptalde de ödeniyor. Kargonun netback'i 5,00. Alıcı ne yapar?"
    choices: ["İptal eder, çünkü toplam maliyet 5,95 netback'in üstünde", "Kaldırır, çünkü 5,00 > 3,45", "Kayıtsızdır, çünkü iki yolda da zarar eder", "İptal eder, çünkü 5,00 < 2,50 + 3,00"]
    answer: 1
    why: "β iki yolda da ödenir, yani karara girmez. Karşılaştırma N ile αHH arasındadır: 5,00 > 1,15 × 3,00 = 3,45. Kaldırınca sonuç 5,00 − 3,45 − 2,50 = −0,95 olur. İptal edince −2,50 olur. Zarar eden kargo bile kaldırılır, çünkü kaldırmak ödenmiş ücretin bir kısmını geri getirir. 5,95 uzun vadeli sözleşme kârlılığının eşiğidir, kargo kararının değil."
  - q: "Örnekteki gemide charter 60.000'den 90.000 USD/gün'e çıkıyor. Diğer girdiler aynı. Rotterdam netback'i ile Şanghay netback'i nasıl sıralanır?"
    choices: ["Asya 0,043 önde kalır, çünkü charter iki rotayı da eşit vurur", "Asya 0,120 öne geçer, çünkü fiyatı yüksektir", "İki rota eşitlenir", "Avrupa 0,120 öne geçer, çünkü uzun rota charter'ı daha çok gün öder"]
    answer: 3
    why: "Charter gün başına ödenir. Rotterdam turu 24,05, Şanghay turu 45,36 gündür. Freight 0,552 ve 1,296 olur. Netback 13,281 ve 13,161 çıkar, fark Avrupa lehine 0,120. Yüksek gemi kiraları kargoyu kısa rotaya iter. Asya'nın 0,043'lük üstünlüğü zaten çok inceydi."
  - q: "Ağustos 2026'da DOE'nin ortalama FOB fiyatı 7,63, Henry Hub 2,78 idi. α = 1,15 ile örtük β 4,433 çıkıyor. Bundan ne çıkarırsın?"
    choices: ["Tipik sıvılaştırma ücreti 4,43 USD/MMBtu'dur", "Terminaller Ağustos'ta ücretlerini artırdı", "Ortalamada spot fiyatlı satışlar ve devreye alma kargoları olabilir, bu sayı saf sözleşme ücreti değildir", "DOE fiyatı navlunu içeriyor"]
    answer: 2
    why: "Ortalama, sözleşme ve piyasa satışlarının karışımıdır. Aynı ay Calcasieu Pass 4,84, Plaquemines 10,64 yazdı. EIA Plaquemines'i hâlâ Commissioning olarak listeliyor. DOE farkın nedenini açıklamıyor, bu yüzden bu bir çıkarımdır, kanıt değildir. DOE fiyatı FOB'dur, yani navlun içermez. Ayrıca α = 1,15 varsayımdır."
  - q: "2026'da Hormuz kapandıktan sonra TTF ve JKM yükseldi, Henry Hub %9 düştü. Netback bunu nasıl açıklar?"
    choices: ["Terminaller zaten dolu çalışıyordu, yüksek netback ek feedgas talebi yaratamadı", "ABD LNG ihracatı durduruldu", "Yüksek netback Henry Hub'ı formül gereği düşürür", "FERC ihracat izinlerini sınırladı"]
    answer: 0
    why: "Netback, marjı ne olursa olsun terminal kapasitesini aşan gaz çekemez. 9 USD/MMBtu civarı marjla terminaller zaten doluydu. Ek marj kargo sahibinde kaldı, Henry Hub'a talep olarak geçmedi. EIA, sınırlı ihracat artışı imkânını ve bol stok ile arzı neden olarak yazıyor. Bu kısa vade içindir. Yeni kapasite geldikçe bağ değişebilir."
---

FOB (free on board) fiyatı, LNG alıcısının ABD terminalinde gemiye teslimde ödediği fiyattır. LNG, sıvılaştırılmış doğal gazdır. Netback ise aynı kargo bir varış pazarında satılsaydı yükleme limanına geri kalacak değerdir. İki sayı da USD/MMBtu ile yazılır. Aralarındaki fark, esnek bir kargonun nereye gideceğini ve kaldırılıp kaldırılmayacağını söyler. Konu güç piyasası için de önemlidir. ABD LNG ihracatı 2026'nın ilk yarısında ortalama 17,4 Bcf/d oldu ve %23 arttı (EIA, 2026-09-01). Bu gaz ABD içinden çekilen bir talep kalemidir. Henry Hub ise gaz santrali yakıt maliyetinin temel referansıdır. Netback, küresel fiyatın bu referansa ulaşıp ulaşmadığını anlamanın aracıdır.

## Nasıl çalışır

**Zincir.** Terminal gazı boru hattından alır, sıvılaştırır ve gemiye yükler. Gemi varış pazarına gider, yolda kargonun bir kısmı buharlaşır. Varışta kargo boşaltılır ve yeniden gaza çevrilir (regasification, kısaca regas). Sonra boş gemi geri döner.

**Sözleşme.** Bu ticaretin temeli SPA'dır (sale and purchase agreement, uzun vadeli satış sözleşmesi). SPA hacmi, süreyi, fiyatı ve sıvılaştırma ücretini belirler. Proje için nihai yatırım kararının (FID) da şartıdır. EIA'ya göre 2025'te imzalanan hacimlerin %90'ından fazlası FOB'du, yaklaşık %95'i 20 yıllıktı. Hacmin %56'sı Henry Hub endeksli olarak teyit edildi, 2024'te bu oran %67 idi (EIA, 2026-03-03). Güncel bir örnek Cheniere'in Ekim 2026 bülteninde geçer: "A purchase price indexed to the Henry Hub price plus a fixed fee".

**Kim ne kazanır.** FOB'da gemi ve navlun alıcının maliyetidir. Terminal geliştiricisi sabit sıvılaştırma ücreti kazanır. Henry Hub riski formül üzerinden alıcıya geçer. Varış fiyatı ile FOB maliyeti arasındaki fark da alıcıda kalır. Bu yüzden netback yükselince terminalin ücreti değişmez.

**Netback ne sorar.** Soru şudur: bu kargoyu Rotterdam'a ya da Şanghay'a götürürsem, regas, kayıp ve navlun sonrası yükleme limanında elimde ne kalır? En yüksek netback'li rota kazanır. Çok düşük varış fiyatında bir soru daha doğar: kargoyu kaldırmaya değer mi?

**Kaldırma kararı.** Yaygın yapıda sabit ücret, kargo iptal edilse de ödenir. Bu bilgi notlarda ikincil kaynağa dayanır, sözleşme metninden okunmadı. Bu yapıda sabit ücret batık maliyettir ve kargo kararına girmez. Karar yalnızca netback ile Henry Hub'a bağlı değişken maliyeti karşılaştırır.

**Henry Hub'a neden yansımaz.** 2026-02-28'de Hormuz Boğazı kapandı. Bu, 10 Bcf/d'den fazla LNG'yi, yani küresel LNG'nin yaklaşık %20'sini etkiledi. Avrupa referansı TTF ve Asya referansı JKM yükseldi. Henry Hub ise %9 düştü. EIA nedeni şöyle yazar: "due to limited opportunities for increasing LNG exports in the near term and ample domestic seasonal natural gas storage and supply". Mekanizma basittir. Terminaller doluysa daha yüksek netback daha fazla feedgas (terminale giren gaz) çekemez. Ek değer kargo sahibinde kalır. Bu sonuç kısa vade içindir. Yaklaşık 15 Bcf/d nominal kapasite inşa halindedir (EIA Liquefaction File, 2026-10-01). LNG'nin uzun vadede Henry Hub'ı ne kadar yükselttiği açık bir tartışmadır ve notlar bunu çözmez.

**İki federal kapı.** Gazın ihracatına DOE izin verir (Natural Gas Act section 3). Terminalin yerine ve inşasına FERC karar verir (15 USC 717b(e)). Ağustos 2026 LNG'sinin yaklaşık %86'sı serbest ticaret anlaşması (FTA) olmayan ülkelere gitti. Bu yüzden ticari açıdan belirleyici izin non-FTA iznidir.

**Son değişiklikler.**

| Tarih | Olay | Durum |
|---|---|---|
| 2025-04-02 | DOE, 2023 tarihli ihracata başlama süresi politikasını kaldırdı, uzatmalara artık tek tek bakıyor | Yürürlükte |
| 2026-02-28 | Hormuz Boğazı kapandı | EIA, 2026-04-28 |
| 2026-04-24'te biten hafta | TTF 14,80, JKM 16,02 USD/MMBtu | EIA, 2026-04-28 |
| 2026 ilk yarısı | LNG ihracatı ortalama 17,4 Bcf/d, %23 artış | EIA, 2026-09-01 |
| 2026-10-20 | FERC, LNG tesisleri için blanket programı önerdi (RM26-2-001). Görüşler 21 Aralık'a kadar | Öneri, yürürlükte değil |
| 2026-10-26 ve 27 | Freeport feedgas'ı neredeyse durdu, sonra sert kısıtlı kaldı. Henry Hub spot 26 Ekim'de 2,52 yazdı | NGI girişi ve EIA; neden-sonuç notlarda kanıtlanmadı |

## Hesap

Burada tarife yoktur. Fiyat özel sözleşmede yazar. Aşağıdaki formüller, kamuya açık yapıyı ve gemi parametrelerini birleştirir.

**1. FOB fiyatı.** Terminale ödenen fiyat, endeks ayağı ile sabit ücretin toplamıdır.

::: formul
$$P_{FOB} = \alpha \cdot HH + \beta$$
:::

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $P_{FOB}$ | Gemiye teslim fiyatı | USD/MMBtu | DOE tanımı: "free on board (FOB) and include all costs of the LNG up to the point of export, including commodity costs and liquefaction fees" |
| $HH$ | Henry Hub referansı | USD/MMBtu | Cheniere bülteni; aylık seri EIA |
| $\alpha$ | Endeks katsayısı | oran | Sözleşmeye özel. 1,15 değeri doğrulanmadı, aşağıya bak |
| $\beta$ | Sabit ücret | USD/MMBtu | Sözleşmeye özel. Yaygın yapıda iptalde de ödenir, sözleşme metninden okunmadı |

**2. Netback.** Önce gemi yolculuğu hesaplanır, sonra kalan enerji, sonra navlun.

::: formul
$$d_L = \frac{km}{v_L \cdot 44{,}448}, \qquad d_B = \frac{km}{v_B \cdot 44{,}448}, \qquad T_{RT} = d_L + d_B + d_{port}$$

$$y = 1 - b\,d_L - h, \qquad f = \frac{Ch \cdot T_{RT} + C}{V_L}, \qquad V_L = Cap \cdot a \cdot e$$

$$N = (P_{DES} - g)\,y - f$$
:::

| Terim | Anlamı | Birim | Kaynak veya değer |
|---|---|---|---|
| $P_{DES}$ | Varış fiyatı, destination price | USD/MMBtu | TTF, JKM; EIA |
| $g$ | Regas maliyeti | USD/MMBtu | Temsili 0,40 |
| $y$ | Yield, yüklenen enerjinin teslim edilen payı | oran | Formülle |
| $b$ | Boil-off, günlük buharlaşma kaybı | 1/gün | NETL 2019: 0,001 |
| $h$ | Heel, boşaltmada gemide kalan pay | oran | NETL 2019: 0,025 |
| $km$ | Tek yön mesafe | km | NETL 2019: New Orleans-Rotterdam 8.990; Şanghay, Panama yoluyla 18.544 |
| $v_L$, $v_B$ | Laden (dolu) ve ballast (boş) hız | knot | NETL 2019: 19,5 ve 20,9 |
| $44{,}448$ | Knot başına km/gün, yani 1,852 × 24 | km/gün | Birim dönüşümü |
| $d_L$, $d_B$ | Dolu ve boş seyir süresi | gün | Formülle |
| $d_{port}$ | Limanda geçen toplam süre | gün | Temsili 4 |
| $T_{RT}$ | Tur süresi | gün | Formülle |
| $Ch$ | Charter, gemi kirası | USD/gün | Temsili 60.000 |
| $C$ | Kanal geçiş maliyeti | USD | Temsili 1.000.000 (yalnız Panama) |
| $V_L$ | Yüklenen enerji | MMBtu | Formülle |
| $Cap$ | Gemi kapasitesi | m³ | NETL aralığı 150.000-180.000; temsili 174.000 |
| $a$ | Kullanılabilir hacim | oran | NETL 2019: 0,98 |
| $e$ | Enerji yoğunluğu | MMBtu/m³ | Temsili 23,0 |
| $f$ | Freight, yüklenen MMBtu başına navlun | USD/MMBtu | Formülle |
| $N$ | FOB eşdeğeri netback | USD/MMBtu | Formülle |

Regas teslim edilen enerji üzerinden ödenir, bu yüzden yield ile çarpılır. Freight ise gemi başına sabittir. Bu formülde ayrı yakıt kalemi, liman ücreti ve sigorta yoktur. Eklenirse netback düşer.

**3. Kaldırma testi ve başabaş.** β batıksa kargo, soldaki koşul sağlanınca kaldırılır. Sağdaki ifade aynı koşulu varış fiyatı için çözer.

::: formul
$$N > \alpha \cdot HH \qquad\qquad P^{*}_{DES} = \frac{\alpha \cdot HH + f}{y} + g$$
:::

$P^{*}_{DES}$, kargoyu kaldırmayı anlamlı kılan en düşük varış fiyatıdır. Marj iki biçimde okunur. Kargo kararı için $N - \alpha HH$, sözleşmenin tamamı için $N - \alpha HH - \beta$ kullanılır.

**4. İki rota arasında kayıtsızlık.** A rotasının netback'i $N_A$ ise, B pazarının yetişmesi gereken fiyat şudur:

::: formul
$$P^{*}_{B} = \frac{N_A + f_B}{y_B} + g$$
:::

**Pazarlar nasıl ayrılır.**

| Konu | Fark | Kaynak |
|---|---|---|
| Terminal | Ağustos 2026 FOB ortalaması 4,84 ile 10,64 USD/MMBtu arasında değişti | DOE |
| Rota | Uzun rota daha çok kargo kaybeder: yield Rotterdam'a 0,9646, Şanghay'a 0,9536 | Hesap |
| TTF | Sanal bir noktadır, EUR/MWh ile işlem görür. USD/MMBtu 1st-line sözleşmesi, günlük settlement ortalamasını WM/Refinitiv kuruyla çevirir | ICE |
| JKM | Platts'ın günlük değerlendirmesidir, final settlement ortalama alır | ICE |
| ABD Körfezi FOB | ICE sözleşmesi "the Platts FOB Gulf Coast Marker (GCM)" üzerinden settle olur | ICE |

TTF'yi çevirirken birim şudur: $P_{USD/MMBtu} = P_{EUR/MWh} \cdot k / 3{,}41214$. Burada $k$ USD/EUR kurudur, 3,41214 ise MWh başına MMBtu'dur.

::: dikkat
**%115 doğrulanmış bir sayı değildir.** Notlardaki α = 1,15 değeri bellektendir. SEC dosyalarına ve CME'ye erişilemedi, Cheniere bülteni katsayıyı yazmıyor. Örnekteki β = 2,50 de varsayımdır. Her ikisini gerçek sözleşme değeri gibi kullanma.
:::

## Örnek

::: ornek
**Bu bir örnektir.** Fiyatlar gerçektir: 2026 ilk yarısı TTF 14,74 ve JKM 15,56 (EIA, 2026-09-01), Henry Hub Ocak-Haziran 2026 aylık ortalamalarının ortalaması 3,87 (EIA). Gemi hızı, boil-off, heel ve mesafeler NETL 2019'dandır. Charter, regas, kanal, gemi boyu, enerji yoğunluğu ve liman süresi temsilidir. α = 1,15 ve β = 2,50 varsayımdır. Sayılar Python ile çalıştırıldı.

**Adım 1, yüklenen enerji.** $V_L$ = 174.000 × 0,98 × 23,0 = 3.921.960 MMBtu.

**Adım 2, kaldırma maliyeti.** $\alpha HH$ = 1,15 × 3,87 = 4,4505 USD/MMBtu.

**Adım 3, yolculuk.**

| | Rotterdam | Şanghay (Panama) |
|---|---:|---:|
| Tek yön mesafe, km | 8.990 | 18.544 |
| $d_L$, gün | 10,37 | 21,40 |
| $d_B$, gün | 9,68 | 19,96 |
| $T_{RT}$, gün | 24,05 | 45,36 |

**Adım 4, yield.** Rotterdam: $y$ = 1 − 0,001 × 10,37 − 0,025 = 0,9646. Şanghay: 1 − 0,001 × 21,40 − 0,025 = 0,9536. Rotterdam yolunda 40.680 MMBtu boil-off olur, 98.049 MMBtu heel kalır. Teslim edilen enerji 3.783.231 MMBtu'dur. Şanghay yolunda boil-off 83.911 MMBtu, teslim 3.740.000 MMBtu'dur.

**Adım 5, freight.** Rotterdam: 60.000 × 24,0497 = 1.442.982 USD, yani 1.442.982 / 3.921.960 = 0,368 USD/MMBtu. Şanghay: 60.000 × 45,3573 + 1.000.000 = 3.721.435 USD, yani 0,949 USD/MMBtu. Bu toplamın 0,255'i kanaldır.

**Adım 6, netback.**

| | Rotterdam | Şanghay (Panama) |
|---|---:|---:|
| Varış fiyatı | TTF 14,74 | JKM 15,56 |
| $P_{DES} - g$ | 14,34 | 15,16 |
| $(P_{DES} - g)\,y$ | 13,833 | 14,457 |
| $f$ | 0,368 | 0,949 |
| **$N$** | **13,465** | **13,508** |
| Yield kaybının değeri | 0,507 | 0,703 |

Rotterdam'da yield kaybı freight'ten büyüktür. Şanghay'da uzun tur ve kanal freight'i öne geçirir. Yield kaybı fiyatla ölçeklenir. TTF 5,00 olsaydı Rotterdam yolunda 0,163'e inerdi, freight ise aynı kalırdı.

**Adım 7, marj.** Rotterdam: 13,465 − 4,4505 = 9,014 USD/MMBtu. Bir kargoda 9,014 × 3.921.960 = 35,35 milyon USD. Şanghay: 9,057 USD/MMBtu, kargoda 35,52 milyon USD. β = 2,50 düşünce marj 6,514 ve 6,557 olur.

**Adım 8, Asya primi nereye gitti.** JKM, TTF'nin 0,82 üstündedir. Ek yield kaybı 0,196, ek freight 0,581 tutar. Geriye 0,82 − 0,196 − 0,581 = 0,043 kalır. Kargo neredeyse kayıtsızdır. Kayıtsızlık fiyatı $P^{*}_{B}$ = (13,465 + 0,949) / 0,9536 + 0,40 = 15,515 çıkar. Yani JKM'nin TTF'yi 0,775 geçmesi gerekir. Charter 90.000 USD/gün olursa Rotterdam 13,281, Şanghay 13,161 olur ve sıralama döner. Her 10.000 USD/gün, Rotterdam'da 0,061, Şanghay'da 0,116 USD/MMBtu tutar.

**Adım 9, iptal eşiği.** Ağustos 2026 Henry Hub'ı 2,78 ile $\alpha HH$ = 3,197 olur. Rotterdam rotasında $P^{*}_{DES}$ = (3,197 + 0,368) / 0,9646 + 0,40 = 4,096 USD/MMBtu. Henry Hub 3,87 iken eşik 5,395'tir. Şimdi varsayımsal bir kargo düşün: TTF 3,50 ve Henry Hub 2,78. Netback (3,50 − 0,40) × 0,9646 − 0,368 = 2,622. Kaldırırsan 2,622 − 3,197 − 2,50 = −3,075 olur. İptal edersen −2,50 olur. İptal 0,575 daha iyidir. β'yı da karşılamak istersen eşik 6,687'dir, ama kargo kararı bu eşiğe bakmaz.

**Adım 10, DOE fiyatını geriye aç.** Ağustos 2026'da gerçek ortalama FOB 7,63, Henry Hub 2,78 idi. $\alpha$ = 1,15 ile örtük $\beta$ = 7,63 − 3,197 = 4,433 olur. $\alpha$ = 1,00 ile 4,85 olur. Varsayımsal 1,15 × 2,78 + 2,50 ise 5,70 verir. Terminal bazında tablo şöyledir. FOB sütunu gerçektir, son sütun α = 1,15 varsayımına dayanır.

| Terminal | FOB, USD/MMBtu | Örtük β |
|---|---:|---:|
| Plaquemines | 10,64 | 7,443 |
| Corpus Christi | 8,05 | 4,853 |
| Cameron | 7,70 | 4,503 |
| Cove Point | 6,87 | 3,673 |
| Freeport | 6,50 | 3,303 |
| Sabine Pass | 6,44 | 3,243 |
| Elba | 6,35 | 3,153 |
| Golden Pass | 5,30 | 2,103 |
| Calcasieu Pass | 4,84 | 1,643 |

Bu farklar sözleşme ücreti değildir. Ortalama, spot fiyatlı satışları ve devreye alma kargolarını da içerir. EIA Plaquemines'i Commissioning olarak listeliyor. DOE farkın nedenini yazmıyor, yani bu açıklama çıkarımdır.
:::

::: dikkat
**Batık ücreti karara katma.** 5,70 FOB maliyeti, 5,00 netback ile karşılaştırılıp "kargo iptal edilir" denemez. β iki yolda da ödenir. Eşik $\alpha HH$'dir.

**Netback, Henry Hub tahmini değildir.** 9 USD/MMBtu marj Henry Hub'ı yukarı çekmez. Kapasite doluyken bu marj kargo sahibinin kârıdır.

**Ortalamalar aynı ana ait değildir.** Örnekteki fiyatlar altı aylık ortalamadır. Tek bir kargonun marjı değildir, yönü gösterir.
:::

## Veride nerede görürsün

::: veri
**DOE, Natural Gas Imports and Exports Monthly.** Terminal bazında FOB ihraç fiyatını ve varış ülkelerini verir. Ağustos 2026 verisi 22 Ekim'de yayımlandı: ortalama 7,63 USD/MMBtu, ihracat 514,6 Bcf, yani 16,6 Bcf/d.

**EIA, Henry Hub Natural Gas Spot Price (`RNGWHHD`).** $HH$ için aylık ve günlük seri.

**EIA, Today in Energy.** TTF ve JKM'nin haftalık ön ay değerleri makalelerde geçer.

**EIA, Natural Gas Weekly Update (sona erdi).** Son sayısı 22 Ocak 2026'dır. Ocak ortası feedgas'ı için boru hattı alımlarını kullandı: 16,3 Bcf/d. Yerine 29 Ocak'tan beri Weekly Storage Report Supplement geliyor. Notlar bu yeni ekin içeriğini okumadı, yani feedgas alanı taşıyıp taşımadığı bilinmiyor.

**EIA, U.S. Liquefaction Capacity File.** Üç ayda bir yayımlanır. Terminal durumu, nominal ve peak kapasite buradadır. EIA'nın kuralı: 40 mtpa = 5,2 Bcf/d, yani 1 mtpa yaklaşık 0,13 Bcf/d'dir. Nominal ile peak farklıdır: Golden Pass 2,0 nominal, 2,4 peak.

**ICE ve Platts.** JKM, TTF ve Gulf Coast Marker sözleşmeleri ICE'tadır. Değerlendirmeler ücretlidir.

**Netback'in kendisi.** Kamuya açık bir serisi yoktur. Çoğunlukla analistin bu derste yaptığı hesaptır. Yayımlanan istisna Platts'ın değerlendirdiği marker'dır.
:::
