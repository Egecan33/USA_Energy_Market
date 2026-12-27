// The PJM VRR curve with its collar, for the 2028/29 and 2029/30 Delivery Years.
// Formulas and numbers: research note 13-calc-capacity-adequacy.md, Calculations 1.1, 1.2, 1.3.
// Correction: research note 18-verification-calc-b.md, C2, on the FRR subtraction.
// Rule: OATT Attachment DD §5.10(a)(i), stamped 4/29/2026, ER26-1556-000.
(function () {
  'use strict';

  const DAYS = 365;
  const CAP_ICAP = 256.75;
  const FLOOR_ICAP = 138.25;

  const LIMITS = {
    cost: { min: 0, max: 2000000 },
    rref: { min: 0.05, max: 1 },
    rr: { min: 1, max: 500000 },
    supply: { min: 0, max: 600000 },
  };

  // The curve lives within a few percent of the requirement, so the slider stays near it.
  const SLIDER = { low: 0.9, high: 1.12 };

  const DEFAULTS = {
    coneYear: 233111,
    easYear: 137559,
    rref: 0.76,
    rr: 158712.4,
    supply: 158712.4,
    collar: 'var',
  };

  function within(value, limit, message) {
    if (typeof value !== 'number' || !Number.isFinite(value) || value < limit.min || value > limit.max) {
      throw new Error(message);
    }
  }

  function validate(inputs) {
    within(inputs.coneYear, LIMITS.cost, 'CONE 0 ile 2.000.000 $/MW-yr arasında olmalı.');
    within(inputs.easYear, LIMITS.cost, 'E&AS 0 ile 2.000.000 $/MW-yr arasında olmalı.');
    within(inputs.rref, LIMITS.rref, 'ELCC sınıf puanı 0,05 ile 1 arasında olmalı.');
    within(inputs.rr, LIMITS.rr, 'Güvenilirlik gereksinimi 1 ile 500.000 MW arasında olmalı.');
    within(inputs.supply, LIMITS.supply, 'Arz 0 ile 600.000 MW arasında olmalı.');
  }

  // The two sloped lines before any collar, flat at P1 to the left of Q1.
  function lineAt(curve, q) {
    const { p1, p2, q1, q2, q3 } = curve;
    if (q <= q1) return p1;
    if (q <= q2) return p1 - ((p1 - p2) / (q2 - q1)) * (q - q1);
    if (q <= q3) return (p2 * (q3 - q)) / (q3 - q2);
    return 0;
  }

  // The floor goes last, so a cap under the floor leaves the curve flat at the floor.
  const priceAt = (curve, q) => Math.max(curve.floor, Math.min(curve.cap, lineAt(curve, q)));

  // Where a price falls on the sloped lines. Works for a cap or floor on either line.
  function quantityAt(curve, p) {
    const { p1, p2, q1, q2, q3 } = curve;
    if (p >= p1) return q1;
    if (p <= 0) return q3;
    if (p >= p2) return q1 + ((p1 - p) / (p1 - p2)) * (q2 - q1);
    return q2 + ((p2 - p) / p2) * (q3 - q2);
  }

  // The corners PJM posts, in order. With the cap under P2 the kink is gone, so point (b)
  // becomes the floor intersection and point (c) the end of the curve. Note 13, 1.3, item 6.
  function postedPoints(curve) {
    const { cap, floor, p2, q2, q3, qa, qc, flat } = curve;
    const corners = [];
    if (flat) {
      corners.push({ price: Math.max(cap, floor), mw: q3 });
    } else {
      corners.push({ price: cap, mw: qa });
      if (floor < p2 && p2 < cap) corners.push({ price: p2, mw: q2 });
      corners.push({ price: floor, mw: qc });
      if (qc < q3) corners.push({ price: floor, mw: q3 });
    }
    return corners.map((corner, i) => ({ ...corner, id: 'abcd'[i] }));
  }

  function segmentOf(curve, q) {
    if (curve.flat) return 'flat';
    if (q <= curve.qa) return 'cap';
    if (q >= curve.qc) return 'floor';
    return q <= curve.q2 ? 'upper' : 'lower';
  }

  function compute(inputs) {
    validate(inputs);
    const { coneYear, easYear, rref, rr, supply } = inputs;
    const collared = inputs.collar !== 'yok';

    const coneDay = coneYear / DAYS;
    const easDay = easYear / DAYS;
    const branchNet = 1.15 * coneDay - 0.75 * easDay;
    const branchCone = 0.2 * coneDay;
    const p1 = Math.max(branchNet, branchCone) / rref;
    const p2 = 0.5 * p1;
    const dollarCap = CAP_ICAP / rref;

    const curve = {
      p1,
      p2,
      q1: 0.99 * rr,
      q2: 1.015 * rr,
      q3: 1.06 * rr,
      cap: collared ? Math.min(dollarCap, p1) : p1,
      floor: collared ? FLOOR_ICAP / rref : 0,
    };
    curve.flat = curve.floor >= curve.cap;
    curve.qa = curve.flat ? curve.q3 : quantityAt(curve, curve.cap);
    curve.qc = curve.flat ? curve.q3 : quantityAt(curve, curve.floor);

    const price = priceAt(curve, supply);
    const uncappedPrice = lineAt(curve, supply);
    const uncappedAtTarget = lineAt(curve, rr);
    const cleared = Math.min(supply, curve.q3);

    return {
      ...curve,
      points: postedPoints(curve),
      collared,
      coneDay,
      easDay,
      branchNet,
      branchCone,
      p1Branch: branchNet >= branchCone ? 'net' : 'cone',
      dollarCap,
      capIsPoint1: collared && p1 <= dollarCap,
      inverted: curve.floor > curve.cap,
      literalP2: p2 / rref,
      netConeIcap: coneDay - easDay,
      netConeUcap: (coneDay - easDay) / rref,
      grossConeUcap: coneDay / rref,
      rr,
      supply,
      segment: segmentOf(curve, supply),
      price,
      uncappedPrice,
      priceAtTarget: priceAt(curve, rr),
      uncappedAtTarget,
      capBindsAtTarget: collared && !curve.flat && uncappedAtTarget > curve.cap,
      cleared,
      shortfall: rr - cleared,
      beyondCurve: supply > curve.q3,
      annual: cleared * price * DAYS,
    };
  }

  const PRESETS = [
    { label: '2029/30 RTO, düzeltmesiz satır', values: { ...DEFAULTS } },
    { label: '2029/30, FRR düşülmüş (ilan edilen)', values: { ...DEFAULTS, rr: 147779.5, supply: 147779.5 } },
    {
      // Posted UCAP CONE 776.14 and E&AS 450.448, times 0.79 and 365, rounded to the dollar.
      label: '2028/29 gerçek sonuç',
      values: { coneYear: 223800, easYear: 129887, rref: 0.79, rr: 145149.085, supply: 138317.8, collar: 'var' },
    },
    { label: 'Bol arz, tabanda', values: { ...DEFAULTS, supply: 165000 } },
    { label: 'Collar yok, 2030/31 şekli', values: { ...DEFAULTS, collar: 'yok' } },
  ];

  function sweep(r) {
    const low = Math.min(0.97 * r.rr, r.supply);
    const high = Math.max(r.q3, r.supply);
    const steps = 64;
    const points = [];
    for (let i = 0; i <= steps; i += 1) points.push(low + ((high - low) * i) / steps);
    points.push(r.q1, r.q2, r.q3, r.qa, r.qc, r.rr, r.supply);
    return [...new Set(points)].filter((q) => q >= low && q <= high).sort((a, b) => a - b);
  }

  KB.registerLab({
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Item",
        "c1": "Point",
        "c2": "ratio",
        "c3": "Cost",
        "c4": "Unit",
        "c5": "CONE must be between 0 and 2,000,000 $/MW-yr.",
        "c6": "E&AS must be between 0 and 2,000,000 $/MW-yr.",
        "c7": "The ELCC class rating must be between 0.05 and 1.",
        "c8": "The reliability requirement must be between 1 and 500,000 MW.",
        "c9": "Supply must be between 0 and 600,000 MW.",
        "c10": "2029/30 RTO, unadjusted row",
        "c11": "2029/30, FRR deducted (as posted)",
        "c12": "2028/29 actual result",
        "c13": "Abundant supply, at the floor",
        "c14": "No collar, 2030/31 shape",
        "c15": "PJM VRR curve",
        "c16": "${p0} billion",
        "c17": "Example: PJM 2029/30 RTO parameters. Supply is illustrative, set equal to the requirement. The real 2029/30 BRA (posted 2026-12-22) cleared 131,466.2 MW at $337.83. To reproduce it, pick the FRR-deducted preset and type that supply.",
        "c18": "Reference resource: a CT with one GE 7HA turbine. The 2029/30 RTO value averages the five CONE areas.",
        "c19": "Energy and ancillary-service revenue of the reference plant. The RTO value is the 67th percentile of 21 zones.",
        "c20": "Curve position",
        "c21": "Reference resource ELCC class rating",
        "c22": "Converts an ICAP price to UCAP. A lower rating raises both cap and floor.",
        "c23": "The curve is positioned around this quantity. For an LDA, enter its own requirement, CONE and E&AS values.",
        "c24": "Supply and rule",
        "c25": "Offered supply",
        "c26": "All offers are assumed to lie below the curve, so the price is read from it. The slider spans 90–112% of the requirement; the number field accepts 0–600,000 MW.",
        "c27": "On: 2028/29 and 2029/30",
        "c28": "Off: 2030/31 onward",
        "c29": "The collar is the cap and floor. The tariff removes it from the 2030/31 delivery year onward.",
        "c30": "Annual value",
        "c31": "billion \\$",
        "c32": "Clearing price: {p0}/MW-day.",
        "c33": "{p0} The curve is flat at one price with these inputs.",
        "c34": "{p0} Supply is at or left of Q₁; the price stays at P₁.",
        "c35": "{p0} Supply is in the capped region. The uncollared curve gives {p1}; the cap limits it to {p2}.",
        "c36": "{p0} Supply reaches the end of the curve and the price falls to zero.",
        "c37": "{p0} Supply is in the floor region. The uncollared curve gives {p1}; the floor holds the price here.",
        "c38": "{p0} Supply is on the sloping segment.",
        "c39": "{p0} Supply is on the sloping segment; neither cap nor floor binds.",
        "c40": "Cleared quantity equals the requirement.",
        "c41": "below",
        "c42": "above",
        "c43": "Cleared quantity is {p0} MW {p1} the requirement.",
        "c44": "The cap binds at the target itself: the curve gives {p0} at the requirement; the capped price is {p1}.",
        "c45": "The cap is below Net CONE: {p0} versus {p1}, both on a UCAP basis.",
        "c46": "Supply exceeds Q₃ ({p0} MW). PJM's published curve ends here, so the excess is not counted as cleared.",
        "c47": "The cap ({p0}) is below the floor ({p1}). The tariff does not define this case. This model applies the floor, leaving a flat curve at the floor price.",
        "c48": "Clearing result",
        "c49": "Value",
        "c50": "Clearing price",
        "c51": "Uncollared curve price",
        "c52": "Cleared quantity",
        "c53": "Requirement minus cleared quantity",
        "c54": "cleared quantity × price × 365",
        "c55": "Curve points",
        "c56": "Price, $/MW-day",
        "c57": "Quantity, MW UCAP",
        "c58": "Point 1, RR × 0.99",
        "c59": "Point 2, RR × 1.015",
        "c60": "Point 3, RR × 1.06",
        "c61": "VRR with cap and floor",
        "c62": "Uncollared curve",
        "c63": "VRR curve, $/MW-day UCAP. The vertical line shows supply.",
        "c64": "Attachment DD §5.10 point (2) can be read as dividing Point 2's price by the ELCC rating twice: {p0}. PJM's published curves divide once; this model uses {p1}.",
        "c65": "FRR, checked 2026-11-04: PJM's 2029/30 parameters file (revision of 10/27/26, \"Added final FRR obligations\") keeps 158,712.4 MW as the unadjusted Reliability Requirement and posts 147,779.5 MW (less 10,932.9 MW FRR obligation) as the requirement adjusted for FRR. The default here is the unadjusted row, which reproduces the worked example; the FRR-deducted preset matches the posted curve, about 11,060 MW to the left at the same prices. Compare RPM-only supply only with the FRR-deducted points. The 2029/30 BRA ran on this requirement: PJM's results workbook of 2026-12-22 also shows 147,779.5 MW.",
        "c66": "Supply is a vertical line here: offer prices, LDA constraints and additional supply after collar removal are not modeled. Manual 18 also extends supply vertically when it misses the curve and reads the price from the VRR curve.",
        "c67": "Design: VRR pays a declining price even for quantity beyond the target. It is an administratively drawn piecewise linear curve rather than a vertical target. NYISO uses one line through Net CONE and the zero point; MISO and ISO-NE scale a convex marginal reliability curve."
      },
      "tr": {
        "c0": "Kalem",
        "c1": "Nokta",
        "c2": "oran",
        "c3": "Maliyet",
        "c4": "Birim",
        "c5": "CONE 0 ile 2.000.000 $/MW-yr arasında olmalı.",
        "c6": "E&AS 0 ile 2.000.000 $/MW-yr arasında olmalı.",
        "c7": "ELCC sınıf puanı 0,05 ile 1 arasında olmalı.",
        "c8": "Güvenilirlik gereksinimi 1 ile 500.000 MW arasında olmalı.",
        "c9": "Arz 0 ile 600.000 MW arasında olmalı.",
        "c10": "2029/30 RTO, düzeltmesiz satır",
        "c11": "2029/30, FRR düşülmüş (ilan edilen)",
        "c12": "2028/29 gerçek sonuç",
        "c13": "Bol arz, tabanda",
        "c14": "Collar yok, 2030/31 şekli",
        "c15": "PJM VRR eğrisi",
        "c16": "${p0} milyar",
        "c17": "Örnek: PJM 2029/30 RTO parametreleri. Arz temsilîdir, gereksinime eşit alındı. Gerçek 2029/30 BRA (2026-12-22'de yayımlandı) 131.466,2 MW'ı 337,83 $ ile temizledi. Yeniden üretmek için FRR düşülmüş hazır ayarı seç ve arza bu miktarı yaz.",
        "c18": "Referans santral: tek GE 7HA türbinli CT. 2029/30 RTO değeri beş CONE bölgesinin ortalaması.",
        "c19": "Referans santralin enerji ve yan hizmet geliri. RTO değeri 21 bölgenin 67. yüzdeliği.",
        "c20": "Eğrinin yeri",
        "c21": "Referans kaynağın ELCC sınıf puanı",
        "c22": "ICAP fiyatını UCAP fiyatına çevirir. Puan düşerse tavan ve taban yükselir.",
        "c23": "Eğri bu miktara göre yerleşir. Bir LDA için kendi gereksinimini, CONE ve E&AS değerini gir.",
        "c24": "Arz ve kural",
        "c25": "Teklif edilen arz",
        "c26": "Bütün teklifler eğrinin altında varsayılır, fiyat eğriden okunur. Kaydırıcı gereksinimin yüzde 90 ile 112 aralığını tarar, kutuya 0 ile 600.000 MW arası yazılabilir.",
        "c27": "Var: 2028/29, 2029/30",
        "c28": "Yok: 2030/31 ve sonrası",
        "c29": "Collar tavan ve taban demek. Tarife onu 2030/31 teslimat yılından itibaren kaldırıyor.",
        "c30": "Yıllık değer",
        "c31": "milyar \\$",
        "c32": "Takas fiyatı {p0}/MW-day.",
        "c33": "{p0} Eğri bu girdilerde tek fiyatta düz.",
        "c34": "{p0} Arz Q₁ noktasında ya da solunda, fiyat P₁ üzerinde duruyor.",
        "c35": "{p0} Arz tavan bölgesinde. Collar'sız çizgi {p1} derdi, tavan {p2} kesiyor.",
        "c36": "{p0} Arz eğrinin sonunda, fiyat sıfıra indi.",
        "c37": "{p0} Arz taban bölgesinde. Collar'sız çizgi {p1} derdi, taban fiyatı burada tutuyor.",
        "c38": "{p0} Arz eğik bölümde.",
        "c39": "{p0} Arz eğik bölümde, tavan ve taban bu noktada bağlayıcı değil.",
        "c40": "Temizlenen miktar gereksinime eşit.",
        "c41": "altında",
        "c42": "üstünde",
        "c43": "Temizlenen miktar gereksinimin {p0} MW {p1}.",
        "c44": "Tavan hedefin kendisinde bağlıyor: gereksinim noktasında çizgi {p0}, tavanlı fiyat {p1}.",
        "c45": "Tavan, Net CONE değerinin altında: {p0} ve {p1}, ikisi de UCAP.",
        "c46": "Arz Q₃ noktasını ({p0} MW) geçti. PJM'in ilan ettiği eğri burada bitiyor, bu yüzden fazlası temizlenmiş sayılmadı.",
        "c47": "Tavan ({p0}) tabanın ({p1}) altına düştü. Tarife bu durumu tanımlamıyor. Burada taban geçerli sayıldı, yani eğri taban fiyatında düz.",
        "c48": "Takas sonucu",
        "c49": "Değer",
        "c50": "Takas fiyatı",
        "c51": "Collar'sız çizginin fiyatı",
        "c52": "Temizlenen miktar",
        "c53": "Gereksinim eksi temizlenen",
        "c54": "temizlenen × fiyat × 365",
        "c55": "Eğrinin noktaları",
        "c56": "Fiyat, $/MW-day",
        "c57": "Miktar, MW UCAP",
        "c58": "Point 1, RR × 0,99",
        "c59": "Point 2, RR × 1,015",
        "c60": "Point 3, RR × 1,06",
        "c61": "VRR, tavan ve tabanlı",
        "c62": "Collar'sız çizgi",
        "c63": "VRR eğrisi, $/MW-day UCAP. Dikey çizgi arzı gösterir.",
        "c64": "Attachment DD §5.10 nokta (2) metni Point 2 fiyatını ikinci kez ELCC puanına böler gibi okunuyor: {p0}. PJM'in ilan ettiği eğriler tek böler, burada da {p1} kullanıldı.",
        "c65": "FRR, 2026-11-04'te kontrol edildi: PJM'in 2029/30 parametre dosyası (10/27/26 revizyonu, \"Added final FRR obligations\") 158.712,4 MW'ı düzeltmesiz güvenilirlik gereksinimi olarak tutuyor ve FRR'ye göre düzeltilmiş gereksinimi 147.779,5 MW (10.932,9 MW FRR yükümlülüğü düşülmüş) olarak ilan ediyor. Buradaki varsayılan düzeltmesiz satırdır ve çalışılmış örneği yeniden üretir; FRR düşülmüş hazır ayar ilan edilen eğriyle eşleşir, aynı fiyatlarda yaklaşık 11.060 MW soldadır. RPM'e özgü arzı yalnızca FRR düşülmüş noktalarla kıyasla. 2029/30 BRA bu gereksinimle yapıldı: PJM'in 2026-12-22 tarihli sonuç çalışma kitabı da 147.779,5 MW gösterir.",
        "c66": "Arz dikey bir çizgi olarak alındı: teklif fiyatları, LDA kısıtları ve collar kalkınca devreye girecek ek arz modelde yok. Manual 18 de arz eğriyi ıskaladığında arzı dikey uzatır ve fiyatı VRR eğrisinden okur.",
        "c67": "Tasarım: VRR hedefin ötesindeki miktara da düşen bir fiyat öder, bu yüzden dikey bir hedef çizgisi değil, yönetimsel olarak çizilmiş parça parça doğrusal bir eğridir. NYISO Net CONE ile sıfır noktasından geçen tek doğru kullanır, MISO ve ISO-NE dış bükey bir marjinal güvenilirlik eğrisini ölçekler."
      }
    },
    // END LANGUAGE COPY
    id: 'vrr-egrisi',
    title: 'PJM VRR eğrisi',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num } = api.format;
      const dollars = (value) => `$${num(value, 2)}`;
      const mw = (value) => num(value, 1);
      const billions = (value) => api.t('c16', { p0: num(value / 1e9, 2) });

      api.example(api.t('c17'));
      api.presets(PRESETS);

      api.group(api.t('c3'));
      api.number('coneYear', {
        label: 'Gross CONE',
        unit: '$/MW-yr ICAP',
        ...LIMITS.cost,
        step: 1,
        decimals: 0,
        help: api.t('c18'),
      });
      api.number('easYear', {
        label: 'Net E&AS Revenue Offset',
        unit: '$/MW-yr ICAP',
        ...LIMITS.cost,
        step: 1,
        decimals: 0,
        help: api.t('c19'),
      });

      api.group(api.t('c20'));
      api.slider('rref', {
        label: api.t('c21'),
        unit: api.t('c2'),
        ...LIMITS.rref,
        step: 0.01,
        decimals: 2,
        help: api.t('c22'),
      });
      api.number('rr', {
        label: 'Reliability Requirement',
        unit: 'MW UCAP',
        ...LIMITS.rr,
        step: 0.1,
        decimals: 1,
        help: api.t('c23'),
      });

      api.group(api.t('c24'));
      api.slider('supply', {
        label: api.t('c25'),
        unit: 'MW UCAP',
        min: (v) => Math.floor(SLIDER.low * v.rr),
        max: (v) => Math.ceil(SLIDER.high * v.rr),
        step: 0.1,
        decimals: 1,
        help: api.t('c26'),
      });
      api.choice('collar', {
        label: 'Collar',
        options: [
          { value: 'var', label: api.t('c27') },
          { value: 'yok', label: api.t('c28') },
        ],
        help: api.t('c29'),
      });

      api.formula((v, r, tex) => {
        const n = (value) => tex(value, 2);
        const q = (value) => tex(value, 1);
        const a = tex(1.15, 2);
        const b = tex(0.75, 2);
        const c = tex(0.2, 1);
        const unit = String.raw`\ \text{\$/MW-day}`;
        const lines = [
          String.raw`P_1 = \dfrac{\max(${a}\,\text{CONE} - ${b}\,\text{E\&AS},\ ${c}\,\text{CONE})}{R_{ref}}`,
          String.raw`= \dfrac{\max(${a} \times ${tex(r.coneDay, 3)} - ${b} \times ${tex(r.easDay, 3)},\ ${c} \times ${tex(r.coneDay, 3)})}{${n(v.rref)}}`,
          String.raw`= \dfrac{\max(${tex(1.15 * r.coneDay, 3)} - ${tex(0.75 * r.easDay, 3)},\ ${tex(r.branchCone, 3)})}{${n(v.rref)}} = ${n(r.p1)}${unit}`,
          String.raw`P_2 = ${tex(0.5, 1)} \times ${n(r.p1)} = ${n(r.p2)}${unit}`,
          String.raw`Q_1 = ${tex(0.99, 2)} \times ${q(v.rr)} = ${q(r.q1)}\ \text{MW}`,
          String.raw`Q_2 = ${tex(1.015, 3)} \times ${q(v.rr)} = ${q(r.q2)}\ \text{MW}`,
          String.raw`Q_3 = ${tex(1.06, 2)} \times ${q(v.rr)} = ${q(r.q3)}\ \text{MW}`,
        ];

        if (r.collared) {
          lines.push(
            String.raw`\overline P = \min\left(\dfrac{${tex(CAP_ICAP, 2)}}{${n(v.rref)}},\ ${n(r.p1)}\right) = \min(${n(r.dollarCap)},\ ${n(r.p1)}) = ${n(r.cap)}${unit}`,
            String.raw`\underline P = \dfrac{${tex(FLOOR_ICAP, 2)}}{${n(v.rref)}} = ${n(r.floor)}${unit}`,
          );
        }

        if (r.collared && !r.flat) {
          if (r.capIsPoint1) {
            lines.push(String.raw`Q_a = Q_1 = ${q(r.qa)}\ \text{MW}`);
          } else if (r.cap >= r.p2) {
            lines.push(String.raw`Q_a = Q_1 + \dfrac{P_1 - \overline P}{P_1 - P_2}(Q_2 - Q_1) = ${q(r.q1)} + \dfrac{${n(r.p1)} - ${n(r.cap)}}{${n(r.p1 - r.p2)}} \times ${q(r.q2 - r.q1)} = ${q(r.qa)}\ \text{MW}`);
          } else {
            lines.push(String.raw`Q_a = Q_2 + \dfrac{P_2 - \overline P}{P_2}(Q_3 - Q_2) = ${q(r.q2)} + \dfrac{${n(r.p2)} - ${n(r.cap)}}{${n(r.p2)}} \times ${q(r.q3 - r.q2)} = ${q(r.qa)}\ \text{MW}`);
          }
          if (r.floor >= r.p2) {
            lines.push(String.raw`Q_c = Q_1 + \dfrac{P_1 - \underline P}{P_1 - P_2}(Q_2 - Q_1) = ${q(r.q1)} + \dfrac{${n(r.p1)} - ${n(r.floor)}}{${n(r.p1 - r.p2)}} \times ${q(r.q2 - r.q1)} = ${q(r.qc)}\ \text{MW}`);
          } else {
            lines.push(String.raw`Q_c = Q_2 + \dfrac{P_2 - \underline P}{P_2}(Q_3 - Q_2) = ${q(r.q2)} + \dfrac{${n(r.p2)} - ${n(r.floor)}}{${n(r.p2)}} \times ${q(r.q3 - r.q2)} = ${q(r.qc)}\ \text{MW}`);
          }
        }

        const S = q(v.supply);
        const slope = String.raw`${n(r.p1)} - \dfrac{${n(r.p1 - r.p2)}}{${q(r.q2 - r.q1)}} \times (${S} - ${q(r.q1)})`;
        const tail = String.raw`\dfrac{${n(r.p2)} \times (${q(r.q3)} - ${S})}{${q(r.q3 - r.q2)}}`;
        if (r.segment === 'flat') {
          lines.push(String.raw`\text{VRR}(${S}) = ${n(r.price)}${unit}`);
        } else if (r.segment === 'cap') {
          const corner = r.collared ? 'Q_a' : 'Q_1';
          lines.push(String.raw`${S} \le ${corner} = ${q(r.qa)}\ \Rightarrow\ \text{VRR}(${S}) = ${n(r.price)}${unit}`);
        } else if (r.segment === 'upper') {
          lines.push(String.raw`\text{VRR}(${S}) = P_1 - \dfrac{P_1 - P_2}{Q_2 - Q_1}(Q - Q_1) = ${slope} = ${n(r.price)}${unit}`);
        } else if (r.segment === 'lower') {
          lines.push(String.raw`\text{VRR}(${S}) = P_2\,\dfrac{Q_3 - Q}{Q_3 - Q_2} = ${tail} = ${n(r.price)}${unit}`);
        } else {
          const corner = r.collared ? 'Q_c' : 'Q_3';
          lines.push(String.raw`${S} \ge ${corner} = ${q(r.qc)}\ \Rightarrow\ \text{VRR}(${S}) = ${n(r.price)}${unit}`);
        }

        lines.push(String.raw`\text{Yıllık değer} = ${q(r.cleared)} \times ${n(r.price)} \times ${tex(DAYS, 0)} = ${tex(r.annual / 1e9, 2)}\ \text{milyar \$}`);
        return lines;
      });

      api.text((v, r) => {
        const lead = api.t('c32', { p0: dollars(r.price) });
        if (r.segment === 'flat') return api.t('c33', { p0: lead });
        if (r.segment === 'cap') {
          if (!r.collared || r.capIsPoint1) return api.t('c34', { p0: lead });
          return api.t('c35', { p0: lead, p1: dollars(r.uncappedPrice), p2: dollars(r.uncappedPrice - r.price) });
        }
        if (r.segment === 'floor') {
          if (!r.collared) return api.t('c36', { p0: lead });
          return api.t('c37', { p0: lead, p1: dollars(r.uncappedPrice) });
        }
        if (!r.collared) return api.t('c38', { p0: lead });
        return api.t('c39', { p0: lead });
      });

      api.text((v, r) => {
        const gap = Math.abs(r.shortfall);
        if (gap < 0.05) return api.t('c40');
        const side = r.shortfall > 0 ? api.t('c41') : api.t('c42');
        return api.t('c43', { p0: mw(gap), p1: side });
      });

      api.text((v, r) => (r.capBindsAtTarget
        ? api.t('c44', { p0: dollars(r.uncappedAtTarget), p1: dollars(r.priceAtTarget) })
        : ''));

      api.text((v, r) => (r.collared && !r.flat && r.cap < r.netConeUcap
        ? api.t('c45', { p0: dollars(r.cap), p1: dollars(r.netConeUcap) })
        : ''));

      api.text((v, r) => (r.beyondCurve
        ? api.t('c46', { p0: mw(r.q3) })
        : ''));

      api.text((v, r) => (r.inverted
        ? api.t('c47', { p0: dollars(r.cap), p1: dollars(r.floor) })
        : ''));

      api.table((v, r) => ({
        caption: api.t('c48'),
        columns: [api.t('c0'), api.t('c49'), api.t('c4')],
        rows: [
          [api.t('c50'), num(r.price, 2), '$/MW-day UCAP'],
          ...(r.collared ? [[api.t('c51'), num(r.uncappedPrice, 2), '$/MW-day UCAP']] : []),
          [api.t('c52'), mw(r.cleared), 'MW UCAP'],
          [api.t('c53'), mw(r.shortfall), 'MW UCAP'],
          ['Net CONE', num(r.netConeUcap, 2), '$/MW-day UCAP'],
          ['Gross CONE', num(r.grossConeUcap, 2), '$/MW-day UCAP'],
          { total: true, cells: [api.t('c30'), billions(r.annual), api.t('c54')] },
        ],
      }));

      api.table((v, r) => ({
        caption: api.t('c55'),
        columns: [api.t('c1'), api.t('c56'), api.t('c57')],
        rows: [
          [api.t('c58'), num(r.p1, 2), mw(r.q1)],
          [api.t('c59'), num(r.p2, 2), mw(r.q2)],
          [api.t('c60'), num(0, 2), mw(r.q3)],
          ...r.points.map((point) => [`PJM Point (${point.id})`, num(point.price, 2), mw(point.mw)]),
        ],
      }));

      api.chart((v, r) => {
        const points = sweep(r);
        const at = (q) => compute({ ...v, supply: q });
        const collarLine = { name: api.t('c61'), points: points.map((q) => [q, at(q).price]) };
        const bareLine = { name: r.collared ? api.t('c62') : 'VRR', points: points.map((q) => [q, at(q).uncappedPrice]) };
        const lastQ = points[points.length - 1];
        return {
          type: 'line',
          title: api.t('c63'),
          // The axis rounds up past the data, and that last tick sits under the end label.
          x: { label: 'UCAP, MW', format: (q) => (q > lastQ ? '' : num(q, 0)) },
          y: { format: (value) => num(value, 2) },
          // Later series paint on top, and the two lines share the slope. The collared curve
          // goes last so it stays whole.
          series: r.collared ? [bareLine, collarLine] : [bareLine],
          marker: v.supply,
        };
      });

      api.text((v, r) => api.t('c64', { p0: dollars(r.literalP2), p1: dollars(r.p2) }));

      api.note(api.t('c65'));
      api.note(api.t('c66'));
      api.note(api.t('c67'));
    },
  });
})();
