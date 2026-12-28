---
id: piyasa-takvimi
track: gecis
title: "Bir piyasa günü: day-ahead'den beş dakikalık dağıtıma"
minutes: 20
status: dogrulandi
as_of: 2026-12-28
labs: []
sources:
  - title: "PJM Manual 11: Energy & Ancillary Services Market Operations, Rev. 138, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m11.pdf"
    section: "Bölüm 1 (PDF s. 12: sonuç saati), §2.3.1 (s. 22-23: zaman çizelgesi), §2.5.1 (s. 59: ASO), §2.5.2 (s. 59: IT SCED), §2.5.3.3 (s. 61: target time, ATM), §2.5.3.4 (s. 64), §2.5.4 (s. 66: intra-day RAC tablosu), §5.2.6 (s. 154-155: RSC, SPD, SFT), revizyon kaydı (s. 223, 233)"
  - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 105, yürürlük 2026-12-01"
    url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
    section: "§1A.1, PDF s. 15-18 (sayaç verisi; yükün saatlik verisi her beş dakikalık aralığa aynı değerle yazılır)"
  - title: "MISO BPM-002 Energy and Operating Reserve Markets, r27, yürürlük 2026-09-30"
    url: "https://cdn.misoenergy.org/BPM-002%20Energy%20and%20Operating%20Reserve%20Markets49546.zip"
    section: "Ana metnin r27 redline dosyası okundu: Exhibit 2-1 (PDF s. 37: zaman çizelgesi), Exhibit 9-2 (s. 318: UDS ve Ex-Post Calculator), §9.1.5.1 (s. 321: saatlik ortalama LMP), §9.1.7 (s. 327: preliminary ve final)"
  - title: "MISO BPM-005 Market Settlements, MS-OP-029 r61, yürürlük 2026-11-11"
    url: "https://cdn.misoenergy.org/BPM-005%20Market%20Settlements49550.zip"
    section: "D.1, PDF s. 185 ve 193 (RT_ASSET_EN_HR, saatlik real-time LMP)"
  - title: "SPP Integrated Marketplace Protocols 121 (Active Version), 2026-11-03"
    url: "https://www.spp.org/Documents/78244/Integrated%20Marketplace%20Procots%20121%20-%20Active%20Version.zip"
    section: "§3.1.1 (PDF s. 42-43: dispatch ve pricing solution), §4.3.1 (s. 160-161), §4.3.2 (s. 169), §4.4.1 (s. 176-177), §4.4.2 (s. 183), D.6.2 (s. 382: sayaç işareti)"
  - title: "SPP Integrated Marketplace Settlements Calculation Guide 3.1, 2026-09-17"
    url: "https://www.spp.org/Documents/78118/Integrated%20Marketplace%20Settlements%20Calculation%20Guide%203.1.zip"
    section: "§2.7.1, PDF s. 295 (beş dakikalık real-time enerji tutarı)"
  - title: "SPP Markets Public Data Guide and Samples v36, 2026-09-17"
    url: "https://www.spp.org/Documents/75871/SPP%20Markets%20Public%20Data%20Guide%20and%20Samples%20v36%201.zip"
    section: "Dosya adları, GMTIntervalEnd sütunu, Daylight Savings Time bölümü (sonbaharda d eki), Headroom and Floorroom, Operator Initiated Commitments"
  - title: "NYISO Market Services Tariff, yayım 2026-12-07"
    url: "https://nyisoviewer.etariff.biz/ViewerDocLibrary/MasterTariffs/9FullTariffNYISOMST.pdf"
    section: "§2.18 tanımları (PDF s. 57: RTC ve RTD), §4.2.1.1 (s. 107), §4.2.5 (s. 123), §17.1.2.1.1 (s. 571)"
  - title: "ISO-NE Market Rule 1, Section III.1-III.12, sayfalar yürürlük 2026-11-01"
    url: "https://www.iso-ne.com/static-assets/documents/2014/12/mr1_sec_1_12.pdf"
    section: "III.1.10.1A (PDF s. 74), III.1.10.8(b) (s. 93), III.1.10.9 (s. 94-95), III.2.5(b) (s. 107), III.3.2.1 (s. 120-126)"
  - title: "ISO-NE, Day-Ahead ve beş dakikalık LMP dosyaları"
    url: "https://www.iso-ne.com/static-transform/csv/histRpts/da-lmp/WW_DALMP_ISO_20261104.csv"
    section: "WW_DALMP_ISO dosyaları, 2026-09-14 ile 2026-12-28 arası 106 işletme günü (yayın damgası); lmp_5min_20261015_16-20.csv; lmp_rt_final_20261015.csv; 2026-12-28'de indirildi"
  - title: "MISO, market report dosyaları"
    url: "https://docs.misoenergy.org/marketreports/20261228_da_exante_lmp.csv"
    section: "da_exante_lmp, da_expost_lmp, rt_lmp_prelim, rt_lmp_final; işletme günü 2026-11-01 ile 2026-12-28 arası; Last-Modified damgaları 2026-12-28'de okundu"
  - title: "FERC Order 825, 81 FR 42882, 2016-06-30"
    url: "https://www.govinfo.gov/content/pkg/FR-2016-06-30/pdf/2016-15196.pdf"
    section: "Uzlaştırma aralığının dağıtım aralığına eşitlenmesi, kıtlık fiyatı tetiği"
  - title: "18 CFR 35.28, Cornell LII"
    url: "https://www.law.cornell.edu/cfr/text/18/35.28"
    section: "(g)(1)(vi) (uzlaştırma aralığı kuralı; kapsam: Commission-approved ISO ve RTO)"
  - title: "FERC NOPR, Coordination of the Scheduling Processes of Interstate Natural Gas Pipelines and Public Utilities, 79 FR 18223, 2014-04-01"
    url: "https://www.govinfo.gov/content/pkg/FR-2014-04-01/pdf/2014-06757.pdf"
    section: "Tablo 2, PDF s. 11 (2014 teklif ve sonuç saatleri, CCT; CAISO ve PJM satırları)"
  - title: "Potomac Economics, 2025 State of the Market Report for ERCOT"
    url: "https://www.potomaceconomics.com/wp-content/uploads/2026/06/2025-State-of-the-Market-Report-for-ERCOT.pdf"
    section: "PDF s. 74, 100 (DRUC, HRUC); s. 27 (15 dakikalık uzlaştırma); s. 160 (beş dakikalık real-time, 2025-12-05 ortak optimizasyon)"
  - title: "ERCOT, Reliability Plan for the ERCOT Reliability Coordinator Area, Şubat 2026 (nerc.com kopyası)"
    url: "https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/rtos/ercot_reliability_plan_feb_2026.pdf"
    section: "PDF s. 6 (Day Ahead Process 06:00-18:00)"
  - title: "ERCOT Nodal Protocols, Section 4: Day-Ahead Operations, 2026-12-01"
    url: "https://www.ercot.com/files/docs/2024/06/28/04-120126_Nodal.docx"
    section: "4.5.1(1), s. 4-85 (teklif kapanışı 10:00); 4.5.2(1) ve (2), s. 4-90 (sonuç en geç 13:30); 2026-12-28'de okundu"
  - title: "ERCOT Nodal Protocols, Section 6: Adjustment Period and Real-Time Operations, 2026-12-01"
    url: "https://www.ercot.com/files/docs/2024/06/28/06-120126_Nodal.docx"
    section: "6.6.3.1(4) (sayaçtan geçen üretim), 6.6.3.2, s. 6-182 (yük); 2026-12-28'de okundu"
  - title: "CAISO tarifesi, Appendix A, Master Definition Supplement, 2026-05-29"
    url: "https://www.caiso.com/documents/appendix-a-master-definition-supplement-as-of-may-29-2026.pdf"
    section: "Market Close tanımı, PDF s. 128; 2026-12-28'de okundu"
  - title: "CAISO BPM for Market Instruments, v96, 2026-12-07"
    url: "https://bpmcm.caiso.com/BPM%20Document%20Library/Market%20Instruments/BPM_for_Market%20Instruments_V96_Clean.doc"
    section: "PDF s. 37-38 (teklif 10:00, sonuç 13:00), s. 133 (sonuç yaklaşık 13:00); 2026-12-28'de okundu"
  - title: "ERCOT public API spec"
    url: "https://raw.githubusercontent.com/ercot/api-specs/main/pubapi/pubapi-apim-api.json"
    section: "NP4-190-CD, NP6-788-CD, NP6-905-CD alanları, DSTFlag, repeatHourFlag"
  - title: "BPA, EIM 101 Workshop, 2018-09-13 (batı piyasası saat içi akışı)"
    url: "https://www.bpa.gov/-/media/Aep/projects/energy-imbalance-market/20180913-september-13-2018-eim-101-workshop.pdf"
    section: "Slayt 49-53 (T-75, T-55, T-40, T-37.5, T-22.5, T-20, T-7.5, T-2.5)"
  - title: "gridstatus, caiso.py ve pjm.py (ikincil kaynak: koşu kodları ve alanlar)"
    url: "https://github.com/gridstatus/gridstatus/blob/e464ba1ffd9ecfa9ee3a3242ad27288e98fe01d3/gridstatus/caiso/caiso.py"
    section: "market_run_id değerleri, INTERVALSTARTTIME_GMT"
  - title: "PJM, Data Miner 2 API Guide"
    url: "https://www.pjm.com/-/media/DotCom/etools/data-miner-2/data-miner-2-api-guide.pdf"
    section: "Feed listesi (unverified, verified ve settlements verified LMP), version_nbr"
  - title: "Monitoring Analytics, PJM Q3 2026 State of the Market, Section 1"
    url: "https://www.monitoringanalytics.com/reports/PJM_State_of_the_Market/2026/2026q3-som-pjm-sec1.pdf"
    section: "PDF s. 27, 36 (DLMP ve PLMP, 2026 ilk dokuz ay)"
  - title: "FERC Order 809, 80 FR 23198, 2015-04-24"
    url: "https://www.govinfo.gov/content/pkg/FR-2015-04-24/pdf/2015-09275.pdf"
    section: "Tablo 7 ve 8, PDF s. 16-18 (gaz nomination döngüleri)"
  - title: "REglobal, 2026-08-03 (basın: CAISO day-ahead süreleri ve EDAM)"
    url: "https://reglobal.org/new-us-western-grid-edam-markets-redefining-wholesale-power-across-the-west/"
    section: "Mayıs 2026'da 13:00 hedefinin kaçırılması, CAISO'nun 2026-06-01 raporundan aktarım"
  - title: "Utility Dive, 2026 (basın: EDAM başlangıcı)"
    url: "https://www.utilitydive.com/news/edam-is-solid-and-stable-so-far-says-caiso/819579/"
    section: "EDAM 2026-05-01'de PacifiCorp ile başladı"
  - title: "RTO Insider, 2026 (basın: PGE'nin EDAM'e girişi)"
    url: "https://www.rtoinsider.com/147173-pge-edam-entry-smooth-huge-opportunities"
    section: "PGE 2026-10-01'de katıldı"
  - title: "Tennessee Gas Pipeline tarifesi, NAESB WGQ 1.3.2 aktarımı"
    url: "https://pipeline2.kindermorgan.com/Documents/TGP/TGP_EntireTariff.pdf"
    section: "GT&C Art. IV §2, PDF s. 181-183, sayfalar yürürlük 2016-04-01"
quiz:
  - q: "MISO'da 2026-07-15 işletme günü için day-ahead kapısı bir önceki gün 10:30 EPT'dir. MISO'nun günü yıl boyu EST ile sayılır. Kapıdan HE1'in başına kaç saat vardır?"
    choices:
      - "13.0 saat"
      - "13.5 saat"
      - "14.5 saat"
      - "15.5 saat"
    answer: 2
    why: "Yazın EPT, EDT demektir. HE1 00:00 EST'de başlar, bu da 01:00 EDT eder. 10:30 EDT'den ertesi gün 01:00 EDT'ye 14.5 saat vardır. Kasımda aynı hesap 13.5 saat verir, çünkü iki saat çakışır. 13.5 şıkkı kapı saatiyle dosya saatinin farklı dilimde olduğunu atlar."
  - q: "PJM'de sonuçlar 13:20'de çıktı. Saat 15:00, işletme gününden bir önceki gün. Ertesi günün HE1 teklifini değiştirmek istiyorsun. Ne olur?"
    choices:
      - "Değiştirebilirsin, çünkü son sınır HE1'den 65 dakika önceki 22:55'tir"
      - "Şimdi değiştiremezsin. Rebid penceresi 14:15'te kapandı. Pencere 18:30'da yeniden açılır ve HE1 için 22:55'e kadar sürer"
      - "Değiştiremezsin, çünkü day-ahead kapısından sonra teklif hiç değişmez"
      - "Değiştirebilirsin, ama yalnız RAC koşusu başladıktan sonra"
    answer: 1
    why: "Manual 11 §2.3.1 iki pencere tanımlar. Birincisi sonuçların yayımından 14:15'e kadardır. İkincisi 18:30'da başlar ve işletme saatinden 65 dakika önce biter. Aradaki 4.25 saatte RAC koşusu güncel tekliflerle çalışır. 65 dakika kuralı tek başına okunursa ilk şıkka düşülür."
  - q: "Örnekteki santral 100 MW day-ahead sattı, 94.583 MWh üretti. Saatlik ortalama RT LMP $58.25. Basit hesap (94.583 − 100) × 58.25 = −$315.52 verir. Beş dakikalık gerçek bakiye −$372.92'dir. Fark neden doğar?"
    choices:
      - "Yuvarlama hatası"
      - "Sapma, fiyatın yüksek olduğu aralıklarda toplandı. Sapmanın kendi ağırlıklı fiyatı yaklaşık $68.85'tir"
      - "Day-ahead fiyatı $50 olduğu için fark oradan gelir"
      - "PJM beş dakikalık fiyatları saate çevirirken ağırlık kullanmaz"
    answer: 1
    why: "Bakiye her aralıkta sapma ile o aralığın fiyatını çarpar. Santral 85 MW'a $72 ve $75 aralıklarında düştü. Basit ortalama bu eşzamanlılığı siler. Fark −$57.40'tır. Yük için durum farklıdır: PJM yükün saatlik MWh'ini aralıklara düz böler, bu yüzden yükte saatlik ortalama doğru sonucu verir."
  - q: "2026-11-01'de ISO-NE saatleri HE01, HE02, HE02X, HE03 diye gelir. MISO dosyasında aynı anı hangi etiket taşır: ISO-NE HE02X?"
    choices:
      - "MISO HE1"
      - "MISO HE2"
      - "MISO HE3"
      - "MISO'da bu saat yoktur, çünkü MISO günü 24 saattir"
    answer: 1
    why: "HE02X, 01:00 EST ile başlar, yani 06:00 UTC. MISO'da başlangıç d + (h − 1) + 5 saattir. h = 2 için 06:00 UTC çıkar. ISO-NE HE02 ise MISO HE1 ile çakışır. Etiketleri int(hour) ile birleştirirsen o gün her satır bir saat kayar."
  - q: "SPP day-ahead sonuçlarını en geç 13:00 CPT'de verir. Gazda Timely döngüsü 13:00 CCT'de kapanır. Sınır durumda santralin elinde kaç dakika kalır?"
    choices:
      - "0 dakika"
      - "30 dakika"
      - "60 dakika"
      - "120 dakika"
    answer: 0
    why: "CPT ile CCT aynı saattir, ikisi de ABD Merkez saatidir. Fark sıfırdır. 13:30 EPT sonuç veren PJM ve MISO'da 30 dakika kalır, çünkü 13:00 CCT, 14:00 EPT eder. 60 dakika şıkkı saati Doğu'ya çevirip SPP'yi çevirmeyi unutan hesaptır. SPP ayrıca LMP'yi dispatch sonucundan sonra yayımlar."
---

ABD'nin organize elektrik piyasalarında bir gün tek bir fiyat üretmez. Aynı saat için arka arkaya birkaç hesap çalışır: day-ahead (gün öncesi) temizleme, güvenilirlik için ek ünite seçimi, beş dakikada bir dağıtım ve fiyat, sonra doğrulama ve uzlaştırma. Her adımın kendi kapanış saati, kendi girdisi ve kendi fiyat dosyası vardır. Bu takvimi bilmezsen bir fiyatın hangi koşudan (run) geldiğini, bir teklifin hâlâ değişip değişmediğini ya da iki piyasanın dosyalarını nasıl eşleyeceğini söyleyemezsin. Hata doğrudan paraya da döner. Bu dersin örneğinde saatlik kısayol, bir santralin bakiyesini \$57.40 yanlış hesaplar.

## Nasıl çalışır

Bu derste **D**, işletme günüdür (operating day). **D-1** ondan önceki gündür. Saatler **HE** ile sayılır (hour ending, saat bitişi): HE1, 00:00 ile 01:00 arasıdır. EPT ve CPT, Doğu ve Merkez bölgelerinin o günkü yürürlükteki saatidir. Yazın yaz saatini, kışın standart saati gösterirler.

Beş büyük piyasa aynı iskeleti kullanır: PJM, MISO, SPP, NYISO ve ISO-NE. Önce day-ahead temizleme gelir. Sonra işletmecinin kendi yük tahminine göre güvenilirlik kontrolü yapılır. En son beş dakikalık dağıtım çalışır. Hesaplanan iki temel problem aynıdır. SCUC (security-constrained unit commitment) hangi ünitenin çalışacağını seçer, tamsayılı bir problemdir. SCED (security-constrained economic dispatch) bu seçimi sabit alır, megavatları bulur, doğrusal bir programdır ve fiyatlar onun dual değişkenleridir. Ayrıntı "SCUC ve SCED" dersindedir. Burada sıra ve saat önemlidir.

Referans olarak PJM'i al. Takvim Manual 11 Rev. 138'den gelir (yürürlük 2026-12-01), bütün saatler EPT'dir.

| Ne zaman | Adım | Ne olur |
|---|---|---|
| D-1, 11:00 | Day-ahead kapısı | Enerji ve rezerv teklifleri, sabit ve fiyata duyarlı talep, increment offer ve decrement bid (finansal sanal pozisyonlar), Up-to Congestion işlemleri, talep azaltma ve interchange burada kapanır |
| 11:00 ile 13:30 arası | Temizleme | RSC, 48 saatlik taahhüdü karma tamsayılı çözücüyle kurar. SPD, bu taahhüdü alır ve doğrusal programla MW, LMP ve rezerv fiyatını üretir. SFT, AC contingency analizi yapar ve ihlalleri kısıt olarak SPD'ye geri verir |
| 13:30'dan önce | Sonuç | Saatlik programlar ve LMP'ler yayımlanır |
| Sonuçtan 14:15'e | Rebid penceresi | Generation Rebidding Period. Katılımcı real-time için teklifini değiştirir. Day-ahead'de self-schedule ettiği üniteyi economic statüsüne çeviremez |
| 14:15 | RAC koşusu | Reliability Assessment and Commitment. Güncel teklif, kullanılabilirlik ve PJM yük tahminiyle ikinci taahhüt. Amaç, eklenen ünitelerin startup ve no-load maliyetini en aza indirmektir |
| 18:30'dan saatten 65 dakika öncesine | İkinci teklif penceresi | Teklifler yeniden değişir |
| D boyunca | Intra-day RAC | Hedef saatler 09:00, 14:15, 18:00. Üçü de NAESB gaz döngülerine denk getirilir |
| Yarım saat önceden | ASO | Regülasyonu ve esnek olmayan rezervi seçer. Fiyat hesaplamaz |
| Sürekli | IT SCED | İki saatlik ileri bakışla çok aralıklı çözüm üretir. Taahhüt önerisi verir |
| Beş dakikada bir | RT SCED, sonra LPC | SCED dağıtım sinyalini üretir. LPC (Locational Price Calculator) kısa süre sonra fiyatı hesaplar |
| Günden sonra | Doğrulama | Fiyatlar unverified, verified ve settlements-verified katmanlarından geçer |

Üç şey bu sırayı açıklar.

**Day-ahead finansal bir pozisyondur.** Temizlenen miktar, day-ahead fiyatından kilitlenir. Sonraki bütün adımlar bu miktarı değiştirmez, yalnız sapmayı fiyatlar. RAC bir üniteyi sonradan çalıştırırsa, üniteye eklenen tek şey real-time programıdır. Piyasa geliri as-bid maliyetini karşılamazsa ünite make-whole ödemesi alır. Bu ödeme MISO'da RT RSG raporlarında görünür.

**Güvenilirlik koşusu başka bir soruyu cevaplar.** Day-ahead, katılımcıların bid ettiği talebe göre temizlenir. RAC ve benzerleri işletmecinin kendi yük tahminine bakar. Fark varsa ünite eklerler. Amaç fonksiyonu da farklıdır. RAC enerji maliyetini değil, ek ünitelerin başlangıç ve boşta çalışma maliyetini küçültür.

**Real-time'da dağıtım ve fiyat iki ayrı hesaptır.** PJM'de RT SCED dağıtır, LPC fiyatlar. SPP'de "dispatch solution" ile "pricing solution" birbirinden bağımsız çalışır, miktar birinciden, fiyat ikinciden gelir. Fark küçük değildir. PJM'in piyasa izleyicisi 2026'nın ilk dokuz ayında pricing-run LMP'yi \$74.98, dispatch LMP'yi \$66.07 olarak verdi. Farkı \$8.90/MWh, yani %13.5 olarak yazdı. Yılın ilk yarısında fark \$5.32/MWh idi. Sebebini "Dispatch run, pricing run ve fast-start" dersi anlatır.

FERC Order 825 (2016), her RTO ve ISO'nun real-time enerjiyi dağıttığı aralıkta uzlaştırmasını ister. Bu yüzden real-time uzlaştırması beş dakikalıktır. Kural metni olan 18 CFR 35.28(g)(1)(vi), "Commission-approved" ISO ve RTO'ları kapsar. ERCOT'un piyasası bir FERC tarifesiyle değil, PUCT denetiminde çalışır, bu yüzden kural ona uzanmaz. ERCOT beş dakikada bir dağıtır, 15 dakikada bir uzlaştırır.

::: dikkat
**PJM'in kapısı 11:00'dir.** Eski eğitim metinlerinde başka bir saat görebilirsin, çünkü kapı yer değiştirdi. FERC 2014'te PJM'in son saatini 11:00 Merkez saati, yani 12:00 EPT olarak yazdı. Sonra kapı 10:30 oldu, Manual 11 Rev. 99 (2018-12-06) onu 11:00'e aldı. Güncel metni kullan.

**13:30 sabit bir an değildir.** Manuelin genel bakış bölümü sonuçların 13:30'da, olmazsa ardından mümkün olan en kısa sürede yayımlandığını söyler. ISO-NE'nin kuralı "en geç 13:30" der. ISO-NE'nin 2026-09-14 ile 2026-12-28 arasındaki işletme günlerine ait 106 dosyasında medyan damga yerel saatle 13:00'tür. En erkeni 12:22, en geçi 15:01'dir ve altı dosya 13:30'dan sonra geldi. MISO'nun açık ex-ante dosyası 2026-11-01 ile 2026-12-28 arasındaki 58 işletme gününün 55'inde yerel saatle 13:49'da geldi. Otomasyonunu sabit saate değil, dosyanın gelişine bağla.
:::

## Hesap

Bu dersin hesabı fiyat değil, zamandır. Bir saate kaç saat kala karar kilitlenir, bir fiyat hangi anı gösterir, bir bakiye hangi aralıkta hesaplanır. Yedi küçük formül bunu tamamlar.

**1. Kapı süresi.** İşletme saatinin başından day-ahead kapısını çıkar. İki saati de önce UTC'ye çevir.

::: formul
$$L_{m,h}=t^{UTC}_{m}(D,1)+(h-1)\ \text{saat}-t^{UTC}_{m}(\text{gate})$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $L_{m,h}$ | $m$ piyasasında kapıdan $h$ saatinin başına kalan süre | saat |
| $t^{UTC}_{m}(D,1)$ | $D$ gününün HE1 başlangıcı, piyasanın kendi gün tanımıyla | an |
| $h$ | Hour ending, 24 saatlik günde 1 ile 24 arası | tamsayı |
| $t^{UTC}_{m}(\text{gate})$ | D-1'deki kapanış anı | an |

Piyasalar burada ayrılır:

| Piyasa | Kapı | Sonuç | Güvenilirlik adımı | Real-time | Kural |
|---|---|---|---|---|---|
| PJM | 11:00 EPT | 13:30'dan önce | 14:15'e kadar rebid, sonra RAC | ASO yarım saatte bir, IT SCED, RT SCED ve LPC beş dakikada bir | M11 §2.3.1, §2.5 |
| MISO | 10:30 EPT | 13:30 ex-ante, 16:30'a kadar ex-post | Yeniden teklif 13:30 ile 14:30 arası, Post-DA RAC 18:00 EPT'ye kadar, 20:00 EST'den sonra Intraday RAC | Teklif saatten 30 dakika önce kapanır. UDS beş dakikada bir, setpoint yaklaşık dört saniyede bir | BPM-002 r27 Exhibit 2-1 |
| SPP | 09:30 CPT | En geç 13:00 CPT dispatch, LMP ve MCP ardından | Day-Ahead RUC 13:45 CPT'de ya da sonuçtan 45 dakika sonra başlar, hangisi geçse, ve 2.5 saat içinde sonuç verir. Intra-Day RUC en az dört saatte bir, gerçek zamana 15 dakika kalana kadar | Teklif saatten 30 dakika önce kapanır. RTBM beş dakikada bir | Protocols 121 §4.3.1, §4.3.2, §4.4.1, §4.4.2 |
| NYISO | 05:00 EPT; bazı dış işlemler için 04:50; yakıt fiyatı güncellemesi 04:45 | 11:00 EPT | RTC 15 dakikada bir, 2 saat 15 dakikaya yayılan on zaman noktası | RTD beş dakikada bir, beş zaman noktası, yalnız ilki bağlayıcı | MST §2.18, §4.2.1.1, §4.2.5, §17.1.2.1.1 |
| ISO-NE | 10:30 EPT | En geç 13:30 EPT | Yayından 14:00 EPT'ye kadar Re-Offer Period, sonra ilk Reserve Adequacy Analysis | Bu analizden sonra teklif saatten 30 dakika öncesine kadar değişir. Beş dakikalık Unit Dispatch System | MR1 III.1.10.1A, III.1.10.8(b), III.1.10.9, III.2.5 |
| ERCOT | 10:00 CPT | En geç 13:30 CPT | DRUC ve HRUC. ERCOT'un reliability planı bütün day-ahead sürecini 06:00 ile 18:00 arasına koyar | SCED beş dakikada bir, uzlaştırma 15 dakika | Protocols (2026-12-01) 4.5.1(1), 4.5.2; IMM raporu, PDF s. 27, 74, 100, 160; Reliability Plan (Şubat 2026), PDF s. 6 |
| CAISO | 10:00 PT | 13:00 PT | RUC koşusu var | HASP, 15 dakikalık FMM, beş dakikalık RTD. Kod adları istemci kodundan | Tarife Appendix A, "Market Close"; BPM for Market Instruments v96, PDF s. 37-38; gridstatus |

CAISO'nun manueli sonuç saati için "yaklaşık" 13:00 de der (PDF s. 133) ve bu kelime önemlidir. Basın, CAISO'nun 2026-06-01 tarihli raporuna dayanarak 2026 Mayıs'ında sonuçların birkaç gün 13:00 hedefini kaçırdığını yazdı. İki saatin kendisi eskidir: FERC'in 2014 tablosu CAISO'nun tekliflerini 12:00, sonuçlarını 15:00 Merkez saatiyle zaten verir. Bu, Pasifik saatiyle 10:00 ve 13:00 eder.

BPA'nın 2018 çalıştay slaytları batı real-time piyasasında saatin içini gösterir, T saatin başıdır. Teklifler T-75'te kilitlenir. Base schedule T-75, T-55 ve T-40'ta verilir. 15 dakikalık piyasa (FMM) T-37.5'te başlar ve T-22.5'te sonuç yayımlar, e-Tag'in son anı T-20'dir. RTD, T-7.5'te durumu okur ve ilk rampa T-2.5'te başlar. Day-ahead tarafı daha yenidir: EDAM (Extended Day-Ahead Market) 2026-05-01'de PacifiCorp ile başladı, PGE 2026-10-01'de katıldı (ikisi de basından). Saat içi zamanlar 2018'den kalmadır, bunlara iş kurmadan önce CAISO'nun güncel metnine bak.

**2. Teklifte son değişiklik anı.**

::: formul
$$t^{\text{last}}_{h}=t^{\text{start}}_{h}-\Delta_m$$
:::

| Terim | Anlam | Birim | Kaynak |
|---|---|---|---|
| $t^{\text{last}}_{h}$ | $h$ saati için son teklif değişikliği | an | |
| $t^{\text{start}}_{h}$ | $h$ saatinin başı | an | |
| $\Delta_{PJM}$ | PJM kapanış payı, 65 | dakika | M11 §2.3.1 |
| $\Delta_{MISO}$ | MISO kapanış payı, 30 | dakika | BPM-002 Exhibit 2-1 |
| $\Delta_{SPP}$ | SPP kapanış payı, 30 | dakika | Protocols 121, PDF s. 102, 145 |
| $\Delta_{\text{ISO-NE}}$ | ISO-NE kapanış payı, 30 | dakika | MR1 III.1.10.9(c) |

Bu formül yalnız pencere açıkken geçerlidir. PJM'de pencere D-1 14:15 ile 18:30 arasında kapalıdır. ISO-NE'de 14:00'ten ilk Reserve Adequacy Analysis bitene kadar kapalıdır.

**3. Real-time target time ve ulaşılabilir MW.** RT SCED bugünü değil, geleceği dağıtır. Manual 11 §2.5.3.3 hedefi şöyle tanımlar: çalışma anından 8 ila 10 dakika sonrası, en yakın beş dakikalık dilime yukarı yuvarlanır. İlk beş dakikalık dilimde Achievable Target MW bulunur, ikincisinde ünite bu noktadan rampa yapar.

::: formul
$$T=5\left\lceil\frac{t_{\text{run}}+\delta}{5}\right\rceil,\qquad \delta\in[8,10]$$

$$ATM=\min\big(\max(D_{\text{prev}},\ SE-RR^{dn}\times 5),\ SE+RR^{up}\times 5\big)$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $T$ | Hedef an | dakika |
| $t_{\text{run}}$ | Programın çalıştığı an | dakika |
| $\delta$ | Öne alma payı | dakika |
| $ATM$ | Ünitenin ilk beş dakika sonunda bulunacağı nokta | MW |
| $D_{\text{prev}}$ | Onaylı son SCED dağıtım sinyali | MW |
| $SE$ | State estimator çıkışı, ünitenin şu anki yeri | MW |
| $RR^{up}, RR^{dn}$ | Güncel yukarı ve aşağı rampa | MW/dakika |

Yukarı yuvarlama formülü benim yazımımdır, kural metni sözlüdür. Dakikası beşin katı olmayan bir çalışma anında 8 ve 10 farklı dilime düşebilir. ATM formülü doğrudan manuelden gelir.

Öteki piyasalarda biçim değişir. NYISO'da her RTD 50 ila 60 dakikaya yayılan beş zaman noktası çözer. MISO'da RT-10 ile RT-5 arasında UDS çalışır ve ex-ante LMP verir. Ardından Ex-Post Calculator, SCED-Pricing'i çalıştırır.

**4. Aralıktan saate.** Beş dakikalık bir aralıkta 1 MW, 1/12 MWh eder. Saatlik fiyat aralıkların zaman ağırlıklı ortalamasıdır.

::: formul
$$E_y=\frac{q_y\,\tau_y}{60},\qquad LMP^{RT}_{hour}=\frac{\sum_y \tau_y\,LMP_y}{\sum_y \tau_y}$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $y$ | Saat içindeki aralık | |
| $\tau_y$ | Aralığın uzunluğu | dakika |
| $q_y$ | Aralıktaki ortalama güç | MW |
| $E_y$ | Aralıktaki enerji | MWh |
| $LMP_y$ | Aralık fiyatı | \$/MWh |

Kaynak MISO BPM-002 §9.1.5.1'dir: her aralığa beş dakikalık ağırlık verilir, eksik aralığın ağırlığını iki komşusu paylaşır. Bir aralık eksikse her komşu 7.5 dakika sayılır. Art arda iki aralık eksikse her komşu 10 dakika sayılır. Saatin ilk ya da son aralığı eksikse tek komşusu 10 dakika sayılır. ISO-NE III.2.5(b) de saatlik fiyatı beş dakikalık fiyatların integrali sayar. 12 temiz aralıkta bu formül basit ortalamadır.

**5. İki aşamalı uzlaştırma.** Takvimin parası burada toplanır. Bir hour ending için üretici hesabı:

::: formul
$$\text{Net}_{g,h}=q^{DA}_{g,h}\,\lambda^{DA}_{g,h}+\sum_{i=1}^{12}\big(q^{RT}_{g,i}-q^{DA}_{g,h}\big)\,\lambda^{RT}_{g,i}\,\frac{1}{12}$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $q^{DA}_{g,h}$ | Day-ahead'de temizlenen miktar, saat boyunca sabit | MW |
| $\lambda^{DA}_{g,h}$ | Day-ahead LMP | \$/MWh |
| $q^{RT}_{g,i}$ | $i$ aralığının ölçülen ortalama gücü | MW |
| $\lambda^{RT}_{g,i}$ | $i$ aralığının real-time LMP'si | \$/MWh |

Çerçeve ortaktır, ayrı bir dengesizlik fiyatı yoktur. Farklar şunlardır:

| Piyasa | Fark |
|---|---|
| PJM | Üretici saatlik ya da beş dakikalık sayaç verisi verebilir, bakiye beş dakikalık aralıkta hesaplanır (M28 §1A.1). Yükün saatlik MWh'i aralıklara eşit yazılır (M28 §1A.1). Üç kalem ayrı görünür: enerji, tıkanıklık, kayıp |
| MISO | Yük saatlik real-time LMP ile uzlaşır (`RT_ASSET_EN_HR`, MS-OP-029 r61 §D.1) |
| SPP | Uzlaştırma aralığı beş dakikadır. SPP şebekeye verilen enerjiyi negatif sayar, bu yüzden pozitif tutar borçtur: işaret yukarıdaki formülün tersidir, para aynıdır (Settlements Guide 3.1 §2.7.1, Protocols D.6.2) |
| ISO-NE | Uzlaştırma aralığı beş dakikadır. Üretim pozitif, yük negatif sayılır, tek formül iki tarafa da yeter (MR1 III.3.2.1) |
| ERCOT | Uzlaştırma aralığı 15 dakikadır, yükte de öyledir (Protocols 6.6.3.2). Üreticinin sayaçtan geçen enerjisi, base point ve saniye ile ağırlıklı bir fiyattan uzlaşır (Protocols 6.6.3.1(4)) |

**6. Saat dizini.** MISO dosyalarında saat yıl boyu EST'dir, kapı saatleri ise EPT'dir. Bu yüzden MISO'da saatin UTC başlangıcı her gün aynı formüldür:

::: formul
$$t^{UTC}_{start}=d+(h-1)\ \text{saat}+5\ \text{saat},\qquad I_d=\frac{60}{\tau}\,N_d$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $d$ | Tarih, 00:00 UTC olarak | an |
| $h$ | Hour ending | tamsayı |
| $N_d$ | Günün saat sayısı. Normal gün 24, ilkbahar geçişi 23, sonbahar geçişi 25 | saat |
| $\tau$ | Aralık uzunluğu | dakika |
| $I_d$ | Günün aralık sayısı | adet |

Yerel etiket taşıyan piyasalarda bu formül çalışmaz. Gün dönüşümü piyasaya göre değişir:

| Piyasa | Sonbahar geçişi | Anahtar |
|---|---|---|
| ISO-NE | 25 saat, `02X` etiketi | Yerel etiket, DST fold ile (canlı test) |
| MISO | 24 saat, yıl boyu EST | Sabit fark (canlı test) |
| PJM | `datetime_beginning_utc` | UTC (istemci kodu) |
| SPP | `GMTIntervalEnd`, dosya adında `d` eki | UTC, ama aralığın sonunu gösterir (veri rehberi v36) |
| NYISO | `Time Zone` sütunu | Sütun (istemci kodu) |
| ERCOT | `DSTFlag` (NP4-190-CD, NP6-905-CD), `repeatHourFlag` (NP6-788-CD) | Bayrak, adı rapora göre değişir (API tanımı) |
| CAISO | `INTERVALSTARTTIME_GMT` | UTC (istemci kodu) |

**7. Gaz saatine kalan pay.** Gaz nomination saatleri ulusaldır, elektrik saatleri değildir. Timely döngüsü 13:00 CCT'de kapanır (CCT, Merkez saati). Sonuç gelince santralin kalan süresi:

::: formul
$$S_m=t^{UTC}_{Timely}-t^{UTC}_{m,\text{res}}$$
:::

| Terim | Anlam | Birim |
|---|---|---|
| $S_m$ | Sonuçtan gaz kapısına pay. Negatifse sonuç kapıdan sonra gelir | dakika |
| $t^{UTC}_{Timely}$ | Timely nomination kapısı, 13:00 CCT | an |
| $t^{UTC}_{m,\text{res}}$ | Piyasanın en geç sonuç anı | an |

Döngü saatleri FERC Order 809 ile NAESB WGQ 1.3.2'den gelir. Gazın hesabı "Gaz günü" dersindedir. Burada yalnız iki saatin çakışması lazım.

## Örnek

::: ornek
**Örnektir.** Santral, bakiye ve teklif rakamları hayalidir. İşletme günü çarşamba 2026-11-04 olarak seçildi. "Gerçek" yazan fiyatlar yayımlanmış verilerdir. Bütün sayılar kodla hesaplandı.

**Adım 1. Kapı süresi.** D = 2026-11-04, kış saati. Her piyasa kendi günüyle:

| Piyasa | Kapı (EST) | Sonuç (EST) | Temizleme payı | $L_{m,1}$ | $L_{m,24}$ |
|---|---|---|---:|---:|---:|
| PJM | 11:00 | 13:30 | 150 dk | 13.0 saat | 36.0 saat |
| MISO | 10:30 | 13:30 | 180 dk | 13.5 saat | 36.5 saat |
| SPP | 10:30 | 14:00 | 210 dk | 14.5 saat | 37.5 saat |
| NYISO | 05:00 | 11:00 | 360 dk | 19.0 saat | 42.0 saat |
| ISO-NE | 10:30 | 13:30 | 180 dk | 13.5 saat | 36.5 saat |
| ERCOT | 11:00 | 14:30 | 210 dk | 14.0 saat | 37.0 saat |
| CAISO | 13:00 | 16:00 | 180 dk | 14.0 saat | 37.0 saat |

SPP, ERCOT ve CAISO burada Doğu saatine çevrildi: SPP'nin 09:30 CPT'si 10:30 EST, CAISO'nun 10:00 PT'si 13:00 EST eder. Süreleri kendi gece yarılarına kadar sayıldı.

Yazın MISO değişir. D = 2026-07-15 için kapı 10:30 EDT'dir, HE1 ise 00:00 EST yani 01:00 EDT'de başlar. $L_{m,1}$ 14.5 saat olur. Aynı piyasa, kışa göre bir saat daha uzun bakar.

**Adım 2. Teklif pencereleri, PJM.** Sonuç 13:30'da gelirse rebid penceresi 14:15'e kadar 45 dakikadır. Sonraki 4.25 saat pencere kapalıdır. 18:30'dan sonra sınır saat başına kayar:

| Saat | Başlangıç | Son değişiklik |
|---|---|---|
| HE1 | 11-04 00:00 | 11-03 22:55 |
| HE8 | 11-04 07:00 | 11-04 05:55 |
| HE19 | 11-04 18:00 | 11-04 16:55 |

**Adım 3. Target time ve ATM.** RT SCED 14:00'te çalışırsa $\delta=8$ de $\delta=10$ da 14:10 verir. 14:05 çalışması 14:15 verir. 14:01 çalışmasında $\delta=8$ 14:10, $\delta=10$ 14:15 verir.

Bir ünite şu anda $SE=100$ MW'ta, önceki sinyal 120 MW, iki yönde rampa 3 MW/dakika. Ulaşılabilir bant 85 ile 115 MW'tır. Önceki sinyal bandın üstünde kaldığı için:

$$ATM=\min(\max(120,\ 85),\ 115)=115\ \text{MW}$$

Hedef anda ünite en fazla 130 MW'a çıkabilir. Önceki sinyal 105 MW olsaydı banda düşerdi ve ATM 105 MW olurdu.

**Adım 4. Saatlik fiyat, gerçek veri.** ISO-NE Internal Hub, HE18, 2026-10-15. On iki yayımlanmış beş dakikalık LMP (\$/MWh): 74.84, 64.17, 62.56, 64.44, 90.14, 96.24, 96.24, 95.40, 101.92, 104.73, 99.57, 83.78.

Toplam 1,034.03. On ikiye bölünce **\$86.1692** çıkar, yayımlanan saatlik nihai fiyat \$86.17'dir. Saat içinde fiyat \$62.56 ile \$104.73 arasında gezdi.

MISO kuralını aynı diziye sentetik olarak uygula: 9. aralık kaybolsun, ağırlığını komşuları paylaşsın. Yani $\tau_8=\tau_{10}=7.5$ ve $\tau_9=0$. Sonuç \$86.0146 olur, \$0.1546 aşağıda.

**Adım 5. İki aşamalı hesap, hayali santral.** Santral bu saat için day-ahead'de 100 MW sattı, fiyat \$50.00. Real-time fiyat yükselirken santral geri kaldı.

Day-ahead kredisi: 100 × 50.00 = **\$5,000.00**

| $i$ | $q^{RT}_i$ (MW) | $\lambda^{RT}_i$ (\$/MWh) | $(q^{RT}_i-100)\lambda^{RT}_i/12$ (\$) |
|---:|---:|---:|---:|
| 1 | 100 | 48 | 0.000 |
| 2 | 100 | 47 | 0.000 |
| 3 | 100 | 50 | 0.000 |
| 4 | 90 | 62 | −51.667 |
| 5 | 90 | 70 | −58.333 |
| 6 | 85 | 75 | −93.750 |
| 7 | 85 | 72 | −90.000 |
| 8 | 90 | 66 | −55.000 |
| 9 | 95 | 58 | −24.167 |
| 10 | 100 | 52 | 0.000 |
| 11 | 100 | 50 | 0.000 |
| 12 | 100 | 49 | 0.000 |

Bakiye toplamı **−\$372.92**. Net gelir 5,000.00 − 372.92 = **\$4,627.08**. Santral 94.583 MWh üretti, yani MWh başına \$48.92 kazandı. Day-ahead fiyatının altında kaldı, çünkü en pahalı aralıklarda açıktaydı.

**Adım 6. Saatlik kısayol neden yanlış.** Ortalama RT LMP \$58.25'tir. Kısayol: (94.583 − 100) × 58.25 = −\$315.52. Hata **\$57.40**. Sapmanın gerçek ağırlıklı fiyatı \$68.85'tir.

Yükte kısayol doğrudur. Yük 108 MWh'lik saati 100 MW day-ahead pozisyonuna karşı tüketsin. PJM saatlik veriyi aralıklara eşit yazar, yani her aralık 8/12 MWh sapma taşır. Beş dakikalık toplam \$466.00'dır, (108 − 100) × 58.25 de \$466.00'dır.

**Adım 7. Saat dizini, gerçek gün.** 2026-07-15 MISO HE18: UTC 22:00 ile 23:00 arası, yani 18:00 ile 19:00 EDT. Bu saat PJM'de ve ISO-NE'de **HE19**'dur.

2026-11-01 sonbahar geçişidir. Günde 25 saat, 300 beş dakikalık aralık, 100 on beş dakikalık aralık vardır. İlkbahar geçişi 2027-03-14'te 23 saat ve 276 aralık verir. ISO-NE o gün için dört etiketin gerçek hub fiyatlarını yayımladı:

| ISO-NE etiketi | Fiyat (\$/MWh, gerçek) | Başlangıç (UTC) | Yerel saat | Aynı an, MISO |
|---|---:|---|---|---|
| HE01 | 40.33 | 04:00 | 00:00 EDT | Önceki günün HE24'ü |
| HE02 | 37.10 | 05:00 | 01:00 EDT | HE1 |
| HE02X | 39.49 | 06:00 | 01:00 EST | HE2 |
| HE03 | 39.33 | 07:00 | 02:00 EST | HE3 |

O gün ISO-NE'nin 30,175 satırlık dosyası doğrudur, kopya değildir: 1,207 nokta × 25 saat = 30,175.

**Adım 8. Gaz payı.** 13:00 CCT, 14:00 EST eder.

| Piyasa | En geç sonuç | $S_m$ |
|---|---|---:|
| NYISO | 11:00 EST | +180 dk |
| PJM | 13:30 EST | +30 dk |
| MISO | 13:30 EST | +30 dk |
| ISO-NE | 13:30 EST | +30 dk |
| SPP | 13:00 CST | 0 dk |
| ERCOT | 13:30 CST | −30 dk |
| CAISO | 13:00 PST | −120 dk |

ERCOT ve CAISO'da ilan edilen saat Timely kapısından sonraya düşer. Oradaki bir gaz santrali aldığı işi bilmeden nomination vermek ya da sonraki bir döngüyü kullanmak zorunda kalabilir. Tam bu günün dosyaları kuralla saatin nasıl ayrıldığını gösterir. ISO-NE'nin dosyası 2026-11-03'te 13:31:54 EST damgası taşıdı, geriye 28 dakika kaldı. MISO'nun açık ex-ante dosyası 13:49:43 EST'de geldi, geriye 10 dakika kaldı. Yukarıdaki ISO-NE örnekleminde medyan pay 59 dakikadır, 106 günün dördünde dosya gaz kapısından sonra geldi.

Bir de güç gününün başı var. Gaz günü 09:00 CCT'de, yani 10:00 EST'de başlar. Bu yüzden Doğu'da D'nin **HE1 ile HE10 arası on saati** (24 saatin %41.7'si) D-1 gaz gününe aittir. Merkez saatli bir piyasada bu pay dokuz saattir. O gaz gününün Timely kapısı 2026-11-02 14:00 EST'dir, PJM'in D için sonucundan **23.5 saat** önce.

PJM bu yüzden intra-day RAC hedeflerini gaz döngülerinin önüne koyar. Manual 11 §2.5.4'teki tablodan:

| RAC hedefi (Doğu) | Gaz döngüsü | Gaz kapısı (Doğu) | Pay | Hedeflenen dönem |
|---|---|---|---:|---|
| 09:00 | Intraday 1 | 11:00 | 120 dk | Aynı gün akşam zirvesi |
| 14:15 | Intraday 2 | 15:30 | 75 dk | Aynı gün akşam zirvesi |
| 18:00 | Intraday 3 | 20:00 | 120 dk | Ertesi gün sabah zirvesi |
:::

::: dikkat
**Saatlik real-time fiyatı yalnız "referans" değildir.** Bazı metinler öyle yazar. MISO'da yük tam bu fiyatla uzlaşır. PJM'de düz yük sonuçta aynı sayıyı öder. Üretici bakiyesi ise beş dakikalıktır. Hangi tarafın hesabını yaptığını önce söyle.

**Bir fiyatın iki anı olabilir.** MISO hem ex-ante hem ex-post day-ahead dosyası yayımlar. Real-time'da PJM unverified, verified ve settlements-verified katmanları sunar. MISO'da preliminary dosya, final gelince kaldırılır. Bir analizi iki farklı katmanla kurarsan fark seni piyasa sinyali gibi yanıltır.

**Etiketleri `int(hour)` ile birleştirme.** 2026-07-15'te MISO HE18 ile PJM HE18 farklı saatlerdir. Sonbahar geçişinde ISO-NE'nin `02X` satırı tamsayıya çevrilemez. Önce UTC'ye dön, sonra birleştir.
:::

## Veride nerede görürsün

::: veri
| Sistem | Day-ahead | Real-time | Düzeltme ve saat alanı |
|---|---|---|---|
| PJM Data Miner | `da_hrl_lmps`, `da_marginal_value`, `da_transconstraints` | `five_min_itsced_lmps` (ileri bakış), `rt_unverified_fivemin_lmps`, `rt_unverified_hrl_lmps`, sonra `rt_fivemin_hrl_lmps`, `rt_hrl_lmps` | `version_nbr` satırları, `datetime_beginning_utc`. Aylık `rt_fivemin_mnt_lmps` |
| MISO market reports | `YYYYMMDD_da_exante_lmp.csv`, `_da_expost_lmp.csv` | `_5min_exante_lmp.xlsx`, `GetRealTimeFiveMinExPost`, `_rt_lmp_prelim.csv`, `_rt_lmp_final.csv` | Dosya saatleri EST. Preliminary normalde D+1 12:00 EST'ye kadar. Final en geç 5. iş günü 17:00 EST (BPM-002 §9.1.7) |
| SPP Marketplace | `DA-LMP-SL`, `DA-LMP-B`, `DA-MCP`, `DA-BC` | `RTBM-LMP-SL`, `RTBM-LMP-B`, `RTBM-MCP`, `RTBM-BC` | `GMTIntervalEnd`, Doğu ile Batı'yı ayırmak için `BAA`. Sonbahar dosyalarında `d` eki |
| NYISO | `damlbmp_zone`, `damlbmp_gen` | `realtime_zone`, `realtime_gen`, `rtlbmp` | `Time Zone` sütunu. Günlük real-time dosyası RTD satırlarının ardından 15 dakikalık RTC satırları taşır |
| ISO-NE | `WW_DALMP_ISO_YYYYMMDD.csv` | `lmp_5min_YYYYMMDD_HH-HH.csv`, `lmp_rt_prelim_...`, `lmp_rt_final_YYYYMMDD.csv` | `Hour Ending`, `02X`. `Local Time` |
| ERCOT | `NP4-190-CD` | `NP6-788-CD` (`SCEDTimestamp`), `NP6-905-CD` (`deliveryDate`, `deliveryHour`, `deliveryInterval`, `settlementPointPrice`) | `DSTFlag`; `NP6-788-CD` içinde `repeatHourFlag` |
| CAISO OASIS | `PRC_LMP`, `market_run_id=DAM` | `PRC_HASP_LMP`, `PRC_RTPD_LMP` (FMM), `PRC_INTVL_LMP` (RTD) | `INTERVALSTARTTIME_GMT`, `PRC_CORR_GRP` |

Taahhüt koşularının sonucu genelde kamuya açık değildir. PJM'de RAC ve intra-day RAC sonucu ilgili kaynağa gider, Data Miner API rehberi bunlar için bir feed saymaz. SPP'de `Headroom-Floorroom` ve `OPERATOR_INITATED_COMMITMENTS` (kaynaktaki yazımıyla) iz bırakır. MISO'da izi sonraki RSG raporunda ararsın, `YYYYMMDD_ms_rsg_srw.xlsx`; 2026-12-27'de yayımlanan rapor 2026-12-19 işletme gününe kadar geliyordu.

Canlı erişim 2026-12-28'de denendi. MISO açık dosyaları ve ISO-NE CSV'leri çalıştı. MISO'nun preliminary dosyası D+1'de 06:19 EST'de gelir. 2026-11-01 ile 2026-12-22 arasındaki günlerin final dosyaları beş iş günü içinde geldi, o günlerin preliminary dosyaları kalkmıştı. PJM API ve ERCOT 403 döndü, CAISO ve NYISO DNS'te kaldı, `portal.spp.org` zaman aşımına uğradı. Bu sistemlerdeki alan adları dokümandan ya da istemci kodundan gelir, bu ağdan çekilerek denenmedi.
:::
