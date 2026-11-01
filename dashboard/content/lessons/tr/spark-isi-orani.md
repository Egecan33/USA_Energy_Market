---
id: spark-isi-orani
track: gaz
title: "Spark spread ve ısı oranı"
minutes: 25
status: taslak
as_of: 2026-11-01
labs: [spark-spread]
sources:
  - title: "EIA, Today in Energy, 2013-02-08"
    url: "https://www.eia.gov/todayinenergy/detail.php?id=9911"
    section: "Spark spread tanımı, 7,000 Btu/kWh kıyas değeri, 3,412 Btu/kWh, dışarıda kalan maliyetler"
  - title: "EIA, Today in Energy Daily Prices, not 2013-02-04"
    url: "https://www.eia.gov/todayinenergy/prices.php"
    section: "Spot tablosu, 2026-11-01'de okundu, tabloda teslim tarihi yok"
  - title: "EIA Electric Power Annual"
    url: "https://www.eia.gov/electricity/annual/html/epa_08_02.html"
    section: "Table 8.2, 2025 test edilmiş heat rate değerleri"
  - title: "EIA Wholesale Electricity and Natural Gas Market Data"
    url: "https://www.eia.gov/electricity/wholesale/"
    section: "ICE dosyası ice_electric-2026.xlsx, sütun adları ve hub listesi, 2026-11-01'de okundu"
  - title: "ICE product list"
    url: "https://www.ice.com/api/productguide/info/codes/all/csv"
    section: "Elektrik grubu, ERCOT Panhandle Heat Rate, 2026-11-01'de okundu"
  - title: "ISO-NE IMM, 2025 Annual Markets Report"
    url: "https://www.iso-ne.com/static-assets/documents/100035/2025-annual-markets-report.pdf"
    section: "Table 4-2, dipnot 131 ve 132, s. 106; RGGI ortalamaları s. 107; dipnot 133 ve Figure 4-7"
  - title: "Potomac Economics, 2025 State of the Market Report for the NYISO, 2026-05-19"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/05/NYISO-2025-SOM-Report__5-19-2026-final.pdf"
    section: "Figure A-3 ve A-5, 8 ve 11 MMBtu/MWh eşikleri"
  - title: "16 Texas Administrative Code §25.509"
    url: "https://www.law.cornell.edu/regulations/texas/16-Tex-Admin-Code-SS-25-509"
    section: "Peaking Operating Cost, Cornell kopyası, son listelenen değişiklik 2023-12-20"
  - title: "RGGI, Elements"
    url: "https://www.rggi.org/program-overview-and-design/elements"
    section: "Bir allowance bir short ton"
  - title: "RGGI, Auction 73 sonuç bildirisi, 2026-09-11"
    url: "https://www.rggi.org/sites/default/files/Uploads/Auction-Materials/73/PR091126_Auction73.pdf"
    section: "2026-09-09 clearing price"
  - title: "EIA, Carbon dioxide emissions coefficients"
    url: "https://www.eia.gov/environment/emissions/co2_vol_mass.php"
    section: "Doğal gaz 116.65 lb CO2/MMBtu"
  - title: "EPA, GHG Emission Factors Hub 2025"
    url: "https://www.epa.gov/system/files/documents/2025-01/ghg-emission-factors-hub-2025.pdf"
    section: "Gaz 53.06 kg CO2/MMBtu, elektrik sektörü kömürü 95.52 kg CO2/MMBtu"
  - title: "MISO day-ahead ex-post LMP dosyası, 2026-10-30"
    url: "https://docs.misoenergy.org/marketreports/20261030_da_expost_lmp.csv"
    section: "INDIANA.HUB saatlik LMP, 2026-11-01'de okundu"
quiz:
  - q: "Güç 50 $/MWh. Hub gazı 4.00 $/MMBtu, baz artı taşıma 0.50 $/MMBtu. Heat rate 7.8 MMBtu/MWh, VOM 2 $/MWh. Karbon programı yok. Santralin spark spread'i kaç $/MWh olur?"
    choices: ["18.80", "14.90", "12.90", "13.00"]
    answer: 2
    why: "Yakıt teslim fiyatıyla hesaplanır: 7.8 × (4.00 + 0.50) = 35.10. Sonra 50 - 35.10 - 2 = 12.90. 18.80, EIA tarzı brüt spark'tır, baz ve VOM yoktur. 14.90 yalnız VOM'u atlar. Brüt sayı piyasa gözlemidir, santralin marjı değildir."
  - q: "Aynı fiyatlarda (güç 50, hub gazı 4.00, teslim gaz 4.50, VOM 2) 10,975 Btu/kWh'lik bir gaz türbini saatte para kazanır mı?"
    choices: ["Evet, çünkü 50 / 4.00 = 12.5 ve 10.975 bundan düşüktür", "Hayır, çünkü doğru eşik (50 - 2) / 4.50 = 10.67'dir ve spark -1.39 $/MWh olur", "Evet, çünkü gaz türbini hızlı başlar ve EIA kıyası 7.0'dır"]
    answer: 1
    why: "Brüt oran 12.5, santralin gördüğü maliyetleri içermez. Net implied heat rate 10.67'dir. Bu eşiğin altındaki ünite kazanır, üstündeki kaybeder. Sağlama: 50 - 10.975 × 4.50 - 2 = -1.39. Aynı fiyatlarda 7.8'lik CC 12.90 kazanır."
  - q: "RGGI eyaletinde 7.5 MMBtu/MWh'lik bir gaz ünitesi var. Allowance fiyatı 37.65 $/short ton. Karbon maliyeti kaç $/MWh olur?"
    choices: ["14.97", "16.46", "13.59"]
    answer: 1
    why: "RGGI short ton ile fiyatlar. Bu yüzden katsayı 116.65 / 2,000 = 0.0583 short ton/MMBtu olmalı: 7.5 × 0.0583 × 37.65 = 16.46. 14.97, metrik 0.053 katsayısını short ton fiyatıyla çarpar ve yaklaşık yüzde 10 düşük kalır."
  - q: "Bir yıllık raporda on-peak spread 7.0 heat rate'te 28, 10.0 heat rate'te 10 $/MWh. Gaz 4.50 $/MMBtu. Spread, heat rate'in doğrusal fonksiyonudur. Emisyon ayarlı implied heat rate ve emisyon katkısı nedir?"
    choices: ["15.56 MMBtu/MWh, emisyon 0", "11.67 MMBtu/MWh, emisyon 1.50 $/MMBtu", "11.67 MMBtu/MWh, emisyon 6.00 $/MMBtu"]
    answer: 1
    why: "Eğim (28 - 10) / 3 = 6.00, yani etkin yakıt gaz artı emisyondur. Emisyon 6.00 - 4.50 = 1.50 eder. Kesişim 28 + 7 × 6 = 70, yani güç fiyatıdır. Oran 70 / 6 = 11.67 verir. 15.56, 70'i yalnız gaza böler ve karbonu atlar. Aynı yöntem ISO-NE Table 4-2'de 2025 için 10,645 Btu/kWh'i verir."
  - q: "EIA tablosunda PJM Western Hub 46.99 $/MWh, TETCO M3 gazı 1.34 $/MMBtu. Oran 35.07 çıkıyor. Henry Hub 2.68 ile aynı oran 17.53. En doğru okuma hangisi?"
    choices: ["Bölgede 35 MMBtu/MWh heat rate'li bir santral fiyatı koyuyor", "Henry Hub oranı doğrudur, çünkü ulusal referanstır", "Bu sayı bir santral değil, bir orandır. Hub seçimi sonucu değiştirir ve bu kadar yüksek oran, gazın o gün o hub fiyatıyla marjinal olmadığını düşündürür"]
    answer: 2
    why: "Gaz ünitelerinin testli heat rate'i 7.5 ile 11 arasındadır. 35, fiziksel bir ünite değildir. Oran iki fiyatın bölümüdür ve seçtiğin gaz noktasıyla iki kat değişir. Bu tablo baz, kıtlık ve başka yakıt nedenlerini birbirinden ayıramaz."
---

Spark spread, bir gaz santralinin bir MWh elektrik satıp o MWh için gereken gazı aldığında elinde kalan paradır. Heat rate (ısı oranı), bir MWh üretmek için yakılan yakıttır. Implied heat rate (örtük ısı oranı) soruyu tersine çevirir: bu elektrik ve gaz fiyatında hangi verimdeki santral başa baş kalır? Bu sayılar ABD'de gaz ile elektrik arasındaki standart çeviridir. Santral sahibi marjını, trader kotasyonunu, piyasa izleyicisi rejimi bunlarla okur. New England'da gaz, fiyat koyan marjinal yakıt olmayı sürdürüyor (ISO-NE IMM, 2025 raporu). 2025'te orada on-peak fiyat \$80.69/MWh, etkin yakıt \$7.58/MMBtu idi. Bölümleri 10,645 Btu/kWh eder. Hiçbiri uzlaştırma fiyatı değildir, kimse spark spread faturası ödemez. Bu ders formülleri, birimleri ve yayımlanan tabloları adım adım çözer.

## Nasıl çalışır

**Heat rate.** Bir santral MMBtu yakar, MWh üretir. Heat rate bu dönüşümün oranıdır. Yazılışı iki türlüdür: 7,000 Btu/kWh ile 7.0 MMBtu/MWh aynı sayıdır. Düşük heat rate daha verimli demektir. 1 kWh, 3,412 Btu ısıya denktir. Bu yüzden 7.0'lık bir ünite yaklaşık yüzde 48.7 verimle çalışır.

**Spark spread.** Elektrik fiyatından yakıt maliyetini çıkarırsın. EIA'nın tanımı en sade halidir ve yalnız iki fiyat kullanır. EIA kendi sınırını da yazar: boru hattı maliyetleri, yakıt finansmanı ve diğer değişken maliyetler dışarıdadır. Santralin gerçek marjı için üç şey eklenir: gazın santrale teslim farkı (basis, hub ile teslim noktası arasındaki fark), VOM (variable O&M, değişken bakım ve işletme maliyeti) ve varsa karbon.

**Dark spread.** Kömür santrali için aynı yapıdır. Kömür ton ile satılır, santral MMBtu yakar. Bu yüzden önce fiyatı ısı içeriğine bölersin. Karbonlu halleri piyasada clean spark ve clean dark diye geçer.

**Implied heat rate.** Spark spread'i sıfıra eşitleyip heat rate'i çekersin. Sonuç bir eşiktir. Heat rate'i bunun altında kalan ünite kazanır, üstünde kalan kaybeder. Sayı bir santral değil, iki fiyatın oranıdır. Yine de rejim okumaya yarar. 7 ile 11 arası, gazın marjinal olabileceğini düşündürür. Çok üstü kıtlığa, başka yakıta veya yanlış hub çiftine işaret eder. Çok altı yenilenebilirin marjda olduğunu ya da gazın piyasanın ödeyemeyeceği kadar pahalandığını düşündürür. Bu aralık bizim okumamızdır, bir tarife kuralı değildir.

**İki bacak.** ICE'ın elektrik listesinde ABD için tek parça listelenen bir spark spread ürünü görünmüyor. ABD spark spread'i iki bacaktan kurulur: bir güç pozisyonu, bir gaz pozisyonu. Listedeki istisna NGX üzerindeki "ERCOT Panhandle Heat Rate" kontratlarıdır. Gaz bacağı santralin teslim noktasıyla eşleşmelidir. PJM Western Hub spark'ı Henry Hub'la değil, bölgesel gaz endeksiyle kurulur.

**Fiyata geçiş.** Gaz ünitesi marjinal olduğunda LMP yaklaşık olarak heat rate çarpı teslim gaz artı adder'lardır. Bu yüzden gaz 1 dolar artınca güç, marjinal ünitenin heat rate'i kadar artar. Bağlantının mekaniği bir sonraki dersin konusudur.

## Hesap

::: formul
$$SS = P - HR\,(G + B_g) - V - HR\,e_g\,A$$

$$DS = P - HR_c\,\frac{p_c}{h_c} - V_c - HR_c\,e_c\,A$$

$$IHR = \frac{P}{G}, \qquad IHR^{net} = \frac{P - V}{G + B_g}, \qquad IHR^{tam} = \frac{P - V}{G + B_g + e_g A}$$

$$\eta = \frac{3{,}412}{HR \times 1000} = \frac{3.412}{HR}$$

$$E = e_g A, \qquad IHR^{e} = \frac{P}{G + E}, \qquad SS(HR) = P - HR\,(G + E)$$

$$LMP^{adj} = LMP \times \frac{G_{ref}}{G}$$
:::

$IHR^{tam}$, ilk denklemde $SS = 0$ koyup $HR$'yi çözmekten gelir. EIA'nın formülü, ilk denklemin $B_g = V = A = 0$ ve $HR = 7.0$ halidir. Beşinci satır ISO-NE monitörünün emisyon ayarlı formudur. VOM ve baz içermez. $SS(HR)$ heat rate'e göre bir doğrudur: kesişimi $P$, eğimi $-(G + E)$. Yayımlanan tablodan gizli girdileri bu doğru sayesinde geri çıkarırız.

| Terim | Anlamı | Birim | Kaynak |
|---|---|---|---|
| $SS$ | Spark spread | \$/MWh | EIA, 2013-02-08. Baz, VOM ve karbon terimleri aynı yapının genişlemesidir |
| $DS$ | Dark spread | \$/MWh | Aynı yapı, kömür için. EIA tanımı değildir |
| $P$ | Güç fiyatı. Hub veya bölge | \$/MWh | ICE veya ISO fiyatı |
| $HR$ | Gaz ünitesinin heat rate'i | MMBtu/MWh | EIA Table 8.2, kıyas değerleri aşağıda |
| $G$ | Gaz hub fiyatı | \$/MMBtu | Bölgesel spot endeks |
| $B_g$ | Gaz bazı artı taşıma | \$/MMBtu | Santrale özel |
| $V$, $V_c$ | VOM | \$/MWh | Santrale özel |
| $e_g$, $e_c$ | Emisyon katsayısı | t CO2/MMBtu | EIA 116.65 lb/MMBtu; EPA 53.06 ve 95.52 kg/MMBtu |
| $A$ | Allowance fiyatı | \$/t | RGGI short ton, batı programları metrik ton |
| $p_c$ | Kömür fiyatı | \$/short ton | Kömüre özel, örnekte temsili |
| $h_c$ | Kömürün ısı içeriği | MMBtu/short ton | Kömüre özel |
| $HR_c$ | Kömür ünitesinin heat rate'i | MMBtu/MWh | EIA Table 8.2 |
| $IHR$ | Brüt implied heat rate | MMBtu/MWh | EIA'nın iki fiyatından |
| $IHR^{net}$ | VOM ve teslim gaz dahil eşik | MMBtu/MWh | $SS$ denkleminden, karbonsuz |
| $IHR^{e}$ | Emisyon ayarlı implied heat rate | MMBtu/MWh | ISO-NE AMR, dipnot 131, 132 |
| $\eta$ | Verim, gross | oran | 3,412 Btu/kWh, EIA |
| $E$ | MMBtu başına karbon maliyeti | \$/MMBtu | ISO-NE AMR Table 4-2 |
| $LMP^{adj}$ | Gaz fiyatına göre düzeltilmiş LMP | \$/MWh | ISO-NE AMR, dipnot 133 |
| $G_{ref}$ | Referans yılın gaz fiyatı | \$/MMBtu | ISO-NE AMR, dipnot 133 |

**Birim kuralı.** $e_g$ ile $A$ aynı tonu kullanmalıdır. Gazda short ton katsayısı 116.65 / 2,000 = 0.058325'tir. Metrik katsayı EPA'dan 0.05306'dır. Aradaki fark yaklaşık yüzde 10'dur. RGGI'da bir allowance bir short ton eder. Batı programları metrik ton kullanır.

**Kıyas heat rate'leri yayıncıya göre değişir.**

| Yayıncı | Değer, Btu/kWh | Ne için | Verim |
|---|---:|---|---:|
| EIA kıyası | 7,000 | "Fairly new and efficient" combined cycle | %48.7 |
| ISO-NE IMM | 6,451 | Yeni giriş ünitesi | %52.9 |
| ISO-NE IMM | 7,800 | Tipik gaz ünitesi | %43.7 |
| EIA Table 8.2, 2025 | 7,535 | Combined cycle, test edilmiş | %45.3 |
| EIA Table 8.2, 2025 | 10,293 | Gas steam | %33.1 |
| EIA Table 8.2, 2025 | 10,975 | Gas turbine | %31.1 |
| EIA Table 8.2, 2025 | 13,145 | Petroleum gas turbine | %26.0 |
| EIA Table 8.2, 2025 | 10,319 | Petroleum steam | %33.1 |
| EIA Table 8.2, 2025 | 10,040 | Coal steam | %34.0 |
| NYISO monitörü | 8,000 ve 11,000 | Saat sayılan eşikler | |
| Texas, 16 TAC §25.509 | 10,000 | Peaking Operating Cost = 10 × gaz endeksi | %34.1 |

**Piyasalar nerede ayrılır.** Referans heat rate tablodaki gibi yayıncıya göre değişir. Texas'ta 10 sayısı kuraldır, tahmin değildir. Kuralın Cornell kopyası 2023-12-20 değişikliğine kadar gider ve metin piyasa tasarımının gerisinde kalmış olabilir. Karbon yalnız bir program varsa girer: RGGI eyaletleri ve California gibi. Program dışında $A = 0$'dır. Gaz ayağı bölgeye göre değişir, güç hub'ı da öyle.

## Örnek

::: ornek
**Örnek 1: PJM Western Hub, gerçek güç, örnek gaz.** Güç, ICE'ın next-day PJM WH Real Time Peak ürünündeki \$64.89 ağırlıklı ortalamadır (2026-10-27'den bir önceki işlem günü). Gaz \$3.10, baz \$0.45, heat rate 7.0, VOM \$3, karbon $e_g$ 0.053 t/MMBtu ve \$22/metrik ton temsilidir.

1. EIA tarzı brüt: $64.89 - 7 \times 3.10 = 64.89 - 21.70 = 43.19$ \$/MWh.
2. Teslim gaz: $64.89 - 7 \times 3.55 = 64.89 - 24.85 = 40.04$ \$/MWh.
3. VOM sonrası: $40.04 - 3 = 37.04$ \$/MWh.
4. Emisyon: $7 \times 0.053 = 0.371$ t/MWh. Maliyet $0.371 \times 22 = 8.16$ \$/MWh. Clean spark **28.88 \$/MWh**.
5. Brüt implied heat rate: $64.89 / 3.10 = 20.93$ MMBtu/MWh.
6. Net eşik: $(64.89 - 3) / 3.55 = 17.43$ MMBtu/MWh.
7. Karbon dahil eşik: $61.89 / (3.55 + 0.053 \times 22) = 13.12$ MMBtu/MWh. Sağlama: bu heat rate'te clean spark 0.00 çıkar.
8. Verim: $3{,}412 / 7{,}000 = 48.7\%$.

Aynı \$22 RGGI'da short ton fiyatı olsaydı katsayı 0.058325 olurdu. Maliyet 8.98, clean spark 28.06 \$/MWh çıkardı. Fark 0.82 \$/MWh'tir.

Gerçek fiyatla: RGGI 2026-09-09 müzayedesi \$37.65/short ton kapandı. Bu, metrik tonda yaklaşık \$41.50 eder. 7.0'lık bir ünitede karbon $7 \times 0.058325 \times 37.65 = 15.37$ \$/MWh olur.
:::

::: ornek
**Örnek 2: dark spread ve gaz-kömür sırası, örnek girdiler.** Aynı güç \$64.89. Kömür \$52/short ton, 22 MMBtu/short ton, heat rate 10.5, VOM \$4.50, $e_c$ 0.0956 t/MMBtu, karbon \$22/metrik ton.

1. Yakıt: $52 / 22 = 2.364$ \$/MMBtu.
2. Dark spread: $64.89 - 10.5 \times 2.364 - 4.50 = 64.89 - 24.82 - 4.50 = 35.57$ \$/MWh.
3. Emisyon: $10.5 \times 0.0956 = 1.0038$ t/MWh. Maliyet $22.08$ \$/MWh. Clean dark **13.49 \$/MWh**.

Karbonsuz gaz 37.04, kömür 35.57 verir. Gaz zaten öndedir ve fark 1.47'dir. \$22 karbon farkı 15.39'a açar, çünkü kömür MWh başına gazın yaklaşık 2.7 katı CO2 salar.

Sıra ne zaman değişir? Karbonsuz iki spread, teslim gaz \$3.76'da eşitlenir. Gazı \$4.50 yapalım. Spark 30.39'a iner, kömür 35.57 ile öne geçer. Eşitleyen karbon fiyatı:

$$A^{*} = \frac{35.57 - 30.39}{1.0038 - 0.371} = 8.19 \text{ \$/t}$$

Bu fiyatta ikisi de 27.35 \$/MWh'tir. \$22'de sıra gazın lehine döner: 22.23 ve 13.49.
:::

::: ornek
**Örnek 3: EIA spot tablosu, gerçek veri.** 2026-11-01'de okundu. Tabloda teslim tarihi yok. Spark 7.0 sütunu bizim hesabımızdır, EIA sütunu yayımlanan değerdir. Son iki sütun, 2025 ortalama CC heat rate'i 7.535 ile yakıt maliyeti ve marjdır. Hepsi brüttür.

| Gaz / güç noktası | Gaz | Güç | Spark 7.0 | EIA | IHR | Yakıt 7.535 | Marj |
|---|---:|---:|---:|---:|---:|---:|---:|
| Algonquin / Mass Hub | 1.50 | 38.13 | 27.63 | 27.63 | 25.42 | 11.30 | 26.83 |
| Transco Z6 NY / Zone J | 1.45 | 39.89 | 29.74 | 29.74 | 27.51 | 10.93 | 28.96 |
| TETCO M3 / PJM Western Hub | 1.34 | 46.99 | 37.61 | 37.58 | 35.07 | 10.10 | 36.89 |
| Chicago / Illinois Hub | 2.35 | 39.44 | 22.99 | 23.02 | 16.78 | 17.71 | 21.73 |
| Henry Hub / Entergy | 2.68 | 31.00 | 12.24 | 12.26 | 11.57 | 20.19 | 10.81 |
| Ship Channel / Houston Zone | 2.03 | 40.75 | 26.54 | 26.57 | 20.07 | 15.30 | 25.45 |
| San Juan / Palo Verde | 1.96 | 53.50 | 39.78 | 39.75 | 27.30 | 14.77 | 38.73 |
| SoCal Border / SP15 | 2.63 | 50.40 | 31.99 | 31.99 | 19.16 | 19.82 | 30.58 |
| PG&E Citygate / NP15 | 3.62 | 52.93 | 27.59 | 27.61 | 14.62 | 27.28 | 25.65 |
| Sumas / Mid-Columbia | 2.74 | 84.50 | 65.32 | 65.32 | 30.84 | 20.65 | 63.85 |

Birinci satır: $7 \times 1.50 = 10.50$, $38.13 - 10.50 = 27.63$, $38.13 / 1.50 = 25.42$. Hesabımız on satırın hepsinde EIA'yı en çok \$0.03 farkla tutturur. Bu fark yuvarlanmış girdilerle uyumludur.

Medyan IHR 22.75, aralık 11.57 ile 35.07'dir. Her değer bir gaz ünitesinin fiziksel heat rate'inin çok üstündedir. Düz okursan hiçbir bölgede fiyatı, o hub'ın gazını yakan tipik bir CC koymamıştır. Muhtemel nedenler sonbaharda düşük hub fiyatları, başka boru hatlarındaki santraller, kıtlık veya başka yakıtlardır. Bu veri onları ayıramaz.
:::

::: ornek
**Örnek 4: New England 2021-2025, gerçek veri.** ISO-NE IMM Table 4-2, day-ahead on-peak LMP ve yıllık gaz fiyatı üzerinden altı heat rate'te spread yayımlar: 6.451, 7.0, 7.8, 8.0, 9.0, 10.0. Emisyon maliyetini basmaz. Onu spread doğrusundan çıkarırız.

2025 için iki nokta yeter. 7.0'da 27.63, 10.0'da 4.89.

1. Eğim: $(27.63 - 4.89) / 3 = 7.58$ \$/MMBtu. Bu, etkin yakıttır.
2. Kesişim: $27.63 + 7 \times 7.58 = 80.69$ \$/MWh. Bu, güç fiyatıdır.
3. Emisyon: $7.58 - 6.27 = 1.31$ \$/MMBtu.
4. Emisyon sağlaması: RGGI 2025 ortalaması \$22.38/short ton. $22.38 \times 116.65 / 2{,}000 = 1.305$ \$/MMBtu. Türetilen 1.310'a \$0.005 mesafededir.
5. $IHR^{e}$: $80.69 / 7.58 = 10.645$ MMBtu/MWh, yani 10,645 Btu/kWh, verim %32. Yayımlanan değer aynıdır.
6. Sağlama, 7,800'de: $80.69 - 7.8 \times 7.58 = 21.57$ \$/MWh. Yayımlanan değer aynıdır. Bu heat rate'te karbon $7.8 \times 1.31 = 10.22$ \$/MWh eder.

Beş yıl, altı noktaya doğrusal uyumla (en büyük artık 0.006):

| Yıl | Gaz | Kesişim | Eğim | Türetilen $E$ | Türetilen $IHR^{e}$ | Yayımlanan | Brüt $P/G$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2021 | 4.62 | 51.77 | 5.185 | 0.565 | 9,985 | 9,985 | 11.21 |
| 2022 | 9.28 | 92.17 | 10.074 | 0.794 | 9,150 | 9,150 | 9.93 |
| 2023 | 3.04 | 41.02 | 3.830 | 0.790 | 10,711 | 10,710 | 13.49 |
| 2024 | 3.06 | 46.62 | 4.286 | 1.226 | 10,878 | 10,878 | 15.24 |
| 2025 | 6.27 | 80.69 | 7.580 | 1.310 | 10,645 | 10,645 | 12.87 |

Brüt oran 2025'te 12.87, emisyon ayarlı oran 10.645'tir. Karbon, gerçek eşiği yaklaşık 2,200 Btu/kWh aşağı çeker.

**Geçiş katsayısı.** Gaz 2024'ten 2025'e 3.21 arttı, on-peak fiyat 34.07 arttı. Oran 10.61 \$/MWh, dolar başına. Ama 2025 fiyatı FERP (Forecast Energy Requirement Price, 2025'te gelen day-ahead rezerv piyasasıyla fiyata giren kalem) içerir, 2024 içermez. FERP'siz 2025 fiyatı 75.67'dir. Artış 29.05, oran 9.05 olur. Dürüst aralık 9 ile 10.6'dır ve tek bir yıl farkına dayanır.

**Gaz fiyatına göre düzeltilmiş LMP.** Monitör, gaz etkisini ayırmak için LMP'yi referans yıl gazının cari gaza oranıyla çarpar. Yıllık ortalamalarla ve 2021 referansıyla yaklaşık: $80.69 \times 4.62 / 6.27 = 59.46$ \$/MWh. Bu yalnız yöntemi gösterir, monitörün yayımladığı değer değildir. Monitörün metni referans yılı 2020, Figure 4-7 ise 2021 yazar.
:::

::: dikkat
**Implied heat rate bir santral değildir.** Aynı PJM Western Hub fiyatı TETCO M3 ile 35.07, Henry Hub 2.68 ile 17.53 verir. İkisi de aritmetik olarak doğrudur. Hub çifti sonucu fiyat kadar belirler. Oranı yazarken iki noktayı da yaz.
:::

::: dikkat
**Brüt oran, gaz marjinalken bile gerçek heat rate'i abartır.** VOM ve karbon fiyatın içindedir, ama brüt oran ikisini de ayıklamaz. New England 2025'te yalnız karbon düzeltmesi 12.87'yi 10.645'e indirir.
:::

::: dikkat
**Spark spread santral değeri değildir.** Spread bazı saatlerde pozitif olsa da santral start ve no-load maliyeti öder, minimum çalışma süresine uyar. MISO INDIANA.HUB'ın 2026-10-30 day-ahead fiyatlarında temsili 500 MW'lık bir ünite (gaz \$5.10, marjinal maliyet \$38.70) sürtünmesiz \$59,105 görür. Start \$18,000, no-load \$450/saat ve 4 saat minimum çalışma ile değer \$25,303'e iner. Sürtünme yüzde 57 alır. Oran bu girdilere özgüdür, yön geneldir.
:::

## Laboratuvar

Gazı \$3.10'da tutup bazı \$1.40'a çıkar, teslim gazı \$4.50 yap ve karbonu 0 ile \$22 arasında değiştirerek spark ile dark'ın yer değiştirdiği noktayı bul.

{{lab:spark-spread}}

## Veride nerede görürsün

::: veri
**EIA Daily Prices.** [Spot tablosu](https://www.eia.gov/todayinenergy/prices.php) on bölge için gaz fiyatı, güç fiyatı ve 7,000 Btu/kWh'te spark spread verir. Hesap burada hazırdır. Tablo teslim tarihi taşımaz.

**EIA, ICE güç dosyası.** `ice_electric-2026.xlsx`, [wholesale sayfasından](https://www.eia.gov/electricity/wholesale/). Alanlar: `Price hub`, `Trade date`, `Delivery start date`, `Delivery end date`, `High price $/MWh`, `Low price $/MWh`, `Wtd avg price $/MWh`, `Change`, `Daily volume MWh`, `Number of trades`, `Number of counterparties`. Hub'lar: Indiana Hub RT Peak, Mid C Peak, NP15 EZ Gen DA LMP Peak, Nepool MH DA LMP Peak, PJM WH Real Time Peak, Palo Verde Peak, SP15 EZ Gen DA LMP Peak. Bu dosyada ERCOT hub'ı yok.

**ISO-NE IMM Annual Markets Report.** Table 4-2: yıl başına on-peak LMP, gaz, implied heat rate ve altı heat rate'te spread. 2025 satırı FERP dahil day-ahead on-peak LMP kullanır.

**NYISO State of the Market, Appendix.** Figure A-3 ve A-5. Figure A-5, 8 ve 11 MMBtu/MWh eşiklerini geçen saatleri izler.

**Heat rate.** EIA Electric Power Annual Table 8.2 filo ortalamalarını verir. Santral düzeyi için EIA-923 ve EIA-860'a bakılır. Bu ders için o dosyalar açılmadı.

**Yayımlanmayan.** Santralin gerçek teslim gaz maliyeti ve marjinal olduğu saatler özeldir. Tolling sözleşme koşulları da yayımlanmaz.
:::
