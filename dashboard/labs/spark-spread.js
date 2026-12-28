// Spark spread, dark spread and implied heat rate for one power price and one fuel pair.
// Formulas and numbers, from the research notes:
//   14-calc-ftr-virtuals-hedging.md, Calculation 16: the worked example.
//   16-calc-gas-fuel.md, Calculations 6.1 and 6.2: EIA and ISO-NE data.
//   15-calc-utility-retail-policy.md, RGGI Auction 73 and the short ton trap.
//   18-verification-calc-b.md, C15(j): 0.053 is metric tons, while RGGI prices short tons.
//     So the emission factor is entered in lb/MMBtu and converted to the allowance's ton.
(function () {
  'use strict';

  // EIA, Today in Energy: one kWh has a heat content of 3,412 Btu.
  const BTU_PER_KWH = 3412;
  const LB_PER_SHORT_TON = 2000;
  const LB_PER_METRIC_TON = 1 / 0.00045359237;
  const GAS_TURBINE_HR = 10.975; // EIA Electric Power Annual Table 8.2, 2025 tested heat rate.

  const CARBON_UNITS = {
    short: { label: 'short ton', lb: LB_PER_SHORT_TON },
    metric: { label: 'metric ton', lb: LB_PER_METRIC_TON },
  };

  // These bounds catch typing errors. They are not market rules.
  const LIMITS = {
    P: { label: 'Elektrik fiyatı', min: -1000, max: 10000, unit: '$/MWh' },
    G: { label: 'Gaz hub fiyatı', min: -10, max: 1500, unit: '$/MMBtu' },
    Bg: { label: 'Baz ve taşıma', min: -20, max: 1000, unit: '$/MMBtu' },
    hr: { label: 'Gaz birimi ısı oranı', min: 5, max: 20, unit: 'MMBtu/MWh' },
    V: { label: 'Gaz birimi VOM', min: 0, max: 50, unit: '$/MWh' },
    egLb: { label: 'Gaz CO₂ katsayısı', min: 0, max: 300, unit: 'lb/MMBtu' },
    A: { label: 'Karbon fiyatı', min: 0, max: 300, unit: '$/ton' },
    pc: { label: 'Kömür fiyatı', min: 0, max: 500, unit: '$/short ton' },
    hc: { label: 'Kömür ısıl değeri', min: 5, max: 35, unit: 'MMBtu/short ton' },
    hrc: { label: 'Kömür birimi ısı oranı', min: 8, max: 20, unit: 'MMBtu/MWh' },
    Vc: { label: 'Kömür birimi VOM', min: 0, max: 50, unit: '$/MWh' },
    ecLb: { label: 'Kömür CO₂ katsayısı', min: 0, max: 400, unit: 'lb/MMBtu' },
  };

  const shown = (value) => value.toLocaleString('tr-TR', { maximumFractionDigits: 3 });

  function validate(inputs) {
    for (const [key, { label, min, max, unit }] of Object.entries(LIMITS)) {
      const value = inputs[key];
      if (typeof value !== 'number' || !Number.isFinite(value)) {
        throw new Error(`${label} bir sayı olmalı.`);
      }
      if (value < min || value > max) {
        throw new Error(`${label} ${shown(min)} ile ${shown(max)} ${unit} arasında olmalı. Girilen: ${shown(value)}.`);
      }
    }
    if (!CARBON_UNITS[inputs.carbonUnit]) {
      throw new Error('Karbon fiyatının tonu short ton veya metric ton olmalı.');
    }
  }

  // A ratio of price to a fuel cost only reads as a heat rate when that cost is positive.
  const ratio = (top, bottom) => (bottom > 0 ? top / bottom : null);

  function compute(inputs) {
    validate(inputs);
    const {
      P, G, Bg, hr, V, egLb, A, pc, hc, hrc, Vc, ecLb, carbonUnit,
    } = inputs;
    const lbPerTon = CARBON_UNITS[carbonUnit].lb;

    const eg = egLb / lbPerTon;
    const delivered = G + Bg;
    const fuelHub = hr * G;
    const fuelBasis = hr * Bg;
    const fuel = hr * delivered;
    const spreadHub = P - fuelHub;
    const spreadDelivered = P - fuel;
    const spreadAfterVom = spreadDelivered - V;
    const emissions = hr * eg;
    const carbon = emissions * A;
    const carbonPerMmbtu = eg * A;
    const clean = spreadAfterVom - carbon;

    const ec = ecLb / lbPerTon;
    const coalPrice = pc / hc;
    const coalFuel = hrc * coalPrice;
    const dark = P - coalFuel - Vc;
    const coalEmissions = hrc * ec;
    const coalCarbon = coalEmissions * A;
    const cleanDark = dark - coalCarbon;

    // SS - DS is a line in A, so one carbon price at most puts the two units level.
    const extraEmissions = coalEmissions - emissions;
    const fuelGap = fuel + V - coalFuel - Vc;
    const switchCarbon = extraEmissions > 0 ? fuelGap / extraEmissions : null;

    let leader = 'tie';
    if (clean > cleanDark) leader = 'gas';
    else if (clean < cleanDark) leader = 'coal';

    return {
      eg, ec, delivered, fuelHub, fuelBasis, fuel,
      spreadHub, spreadDelivered, spreadAfterVom,
      emissions, carbon, carbonPerMmbtu, clean,
      runs: clean > 0,
      earned: Math.max(clean, 0),
      ihr: ratio(P, G),
      ihrNet: ratio(P - V, delivered),
      ihrCarbon: ratio(P - V, delivered + carbonPerMmbtu),
      efficiency: BTU_PER_KWH / (hr * 1000),
      coalPrice, coalFuel, dark, coalEmissions, coalCarbon, cleanDark,
      coalEfficiency: BTU_PER_KWH / (hrc * 1000),
      extraEmissions, fuelGap, switchCarbon, leader,
    };
  }

  const DEFAULTS = {
    P: 64.89,
    G: 3.1,
    Bg: 0.45,
    hr: 7,
    V: 3,
    egLb: 116.65,
    A: 22,
    pc: 52,
    hc: 22,
    hrc: 10.5,
    Vc: 4.5,
    ecLb: 205.57,
    carbonUnit: 'short',
  };

  const PRESETS = [
    { label: 'Karbon yok', values: { ...DEFAULTS, A: 0 } },
    { label: 'RGGI Auction 73, 37,65 $', values: { ...DEFAULTS, A: 37.65 } },
    { label: 'Gaz 4 $: karbon sırayı çevirir', values: { ...DEFAULTS, G: 4 } },
    {
      label: 'ISO-NE 2025 ortalaması',
      values: { ...DEFAULTS, P: 80.69, G: 6.27, Bg: 0, hr: 7.8, V: 0, A: 22.38 },
    },
    {
      // EIA Daily Prices, page dated 2026-12-23: PJM Western Hub and TETCO M3.
      label: 'PJM Western Hub, ucuz gaz günü',
      values: { ...DEFAULTS, P: 28.17, G: 1.22, Bg: 0, V: 0, A: 0 },
    },
    {
      label: 'Winter Storm Fern, gaz 100 $',
      values: { ...DEFAULTS, P: 1014.4, G: 100, Bg: 0, A: 0 },
    },
  ];

  // Chart ranges from zero that end on a tick at both the wide and the narrow tick count.
  const HR_AXIS_TOPS = [20, 30, 40];
  const CARBON_AXIS_TOPS = [60, 100, 200, 300];
  const roundTop = (tops, wanted) => tops.find((top) => top >= wanted) || tops[tops.length - 1];

  // Evenly spaced x values, plus the few that must sit exactly on a point of the line.
  function sweep(low, high, steps, exact) {
    const points = [];
    for (let i = 0; i <= steps; i += 1) points.push(low + ((high - low) * i) / steps);
    return [...new Set([...points, ...exact.filter((x) => x !== null && x >= low && x <= high)])]
      .sort((a, b) => a - b);
  }

  // The fewest decimals, up to most, that print the value without rounding it.
  function places(value, most) {
    for (let digits = 0; digits < most; digits += 1) {
      if (Math.abs(value - Number(value.toFixed(digits))) < 1e-9) return digits;
    }
    return most;
  }

  KB.registerLab({
    errorNumberLocale: 'tr',
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Amount",
        "c1": "Carbon",
        "c2": "Power price",
        "c3": "Gas hub price",
        "c4": "Basis and transport",
        "c5": "Gas unit heat rate",
        "c6": "Gas unit VOM",
        "c7": "Gas CO₂ factor",
        "c8": "Carbon price",
        "c9": "Coal price",
        "c10": "Coal heat content",
        "c11": "Coal unit heat rate",
        "c12": "Coal unit VOM",
        "c13": "Coal CO₂ factor",
        "c14": "{p0} must be a number.",
        "c15": "{p0} must be between {p1} and {p2} {p3}. Entered: {p4}.",
        "c16": "The carbon-price unit must be a short ton or metric ton.",
        "c17": "No carbon price",
        "c18": "RGGI Auction 73, $37.65",
        "c19": "$4 gas: carbon changes the order",
        "c20": "ISO-NE 2025 average",
        "c21": "PJM Western Hub, cheap gas day",
        "c22": "Winter Storm Fern, $100 gas",
        "c23": "Spark spread and heat rate",
        "c24": "{p0}Range: {p1} to {p2}.",
        "c25": "undefined",
        "c26": "Example: PJM Western Hub real-time peak price of 64.89 $/MWh (ICE, delivery 2026-10-27), with the EIA benchmark heat rate of 7.0. Gas, basis, VOM and carbon prices are illustrative.",
        "c27": "Power and gas",
        "c28": "Power price, P",
        "c29": "Hub or node price.",
        "c30": "Gas hub price, G",
        "c31": "Implied heat rate is undefined when the hub price is zero or negative.",
        "c32": "Basis and transport, Bg",
        "c33": "The spread between the hub and plant delivery point, plus pipeline costs.",
        "c34": "Gas unit",
        "c35": "Heat rate, HR",
        "c36": "EIA benchmark: 7.0. Tested 2025 values: combined cycle 7.535, gas turbine 10.975.",
        "c37": "CO₂ factor, gas",
        "c38": "EIA: 116.65 lb/MMBtu.",
        "c39": "Carbon price, A",
        "c40": "Enter zero where no carbon program applies. RGGI Auction 73, 2026-09-09: 37.65 $/short ton.",
        "c41": "Ton basis of price",
        "c42": "The emissions factor is converted to this ton basis. One short ton is 2,000 lb; one metric ton is 2,204.62 lb.",
        "c43": "Coal unit for comparison",
        "c44": "Coal price, pc",
        "c45": "Heat content, hc",
        "c46": "Heat rate, HRc",
        "c47": "CO₂ factor, coal",
        "c48": "EIA bituminous coal: 205.57 lb/MMBtu.",
        "c49": "Gas unit: from power price to clean spark spread, $/MWh",
        "c50": "Step",
        "c51": "Remaining margin",
        "c52": "Fuel at the hub price",
        "c53": "Clean spark spread",
        "c54": "Coal unit: from power price to clean dark spread, $/MWh",
        "c55": "Fuel at {p0} $/MMBtu",
        "c56": "Clean dark spread",
        "c57": "Implied heat rate and unit efficiency",
        "c58": "Metric",
        "c59": "Value",
        "c60": "Break-even heat rate with carbon, MMBtu/MWh",
        "c61": "Gas unit efficiency, HHV",
        "c62": "{p0}%",
        "c63": "Coal unit efficiency, HHV",
        "c64": "Gas unit emissions, {p0}/MWh",
        "c65": "Coal unit emissions, {p0}/MWh",
        "c66": "Clean spark spread is {p0} $/MWh.",
        "c67": "{p0} Delivered fuel plus carbon cost is zero or negative, so break-even heat rate is undefined.",
        "c68": "Break-even heat rate is {p0}; the unit heat rate is {p1} MMBtu/MWh.",
        "c69": "{p0} {p1} The unit runs and earns this margin.",
        "c70": "{p0} {p1} The unit is exactly at break-even.",
        "c71": "{p0} {p1} The unit does not run in this hour; its margin is zero.",
        "c72": "The break-even heat rate including delivered gas, VOM and carbon is {p0}, above even a gas turbine's {p1}. ",
        "c73": "A typical gas unit with these costs does not appear to set the price. The plant may use another pipeline, or another fuel or scarcity may be on the margin.",
        "c74": "Gas unit leads",
        "c75": "Coal unit leads",
        "c76": "Both units are tied",
        "c77": "{p0}: gas {p1}, coal {p2} $/MWh.",
        "c78": "{p0} The coal unit does not emit more CO₂ than the gas unit, so a carbon price cannot close the gap.",
        "c79": "{p0} Gas already leads without carbon; carbon only widens the gap.",
        "c80": "{p0} The carbon price needed to reverse the order lies outside this calculator's {p1} $/{p2} limit.",
        "c81": "{p0} The order changes at a carbon price of {p1} $/{p2}.",
        "c82": "Margin by heat rate, $/MWh. The zero crossing is the break-even heat rate",
        "c83": "Heat rate, MMBtu/MWh",
        "c84": "EIA-style gross",
        "c85": "After all costs",
        "c86": "Margin by carbon price, $/MWh. The coal line falls more steeply",
        "c87": "Carbon price, $/{p0}",
        "c88": "Coal unit",
        "c89": "Spark spread is an operating margin, not the plant's value. The EIA-style gross measure excludes pipeline costs, VOM and financing. Start-up cost, minimum run time and part-load efficiency are also omitted here.",
        "c90": "The gas leg must match the plant's delivery point. A Western Hub spark spread uses a regional gas index rather than Henry Hub. Carbon applies only where programs exist, such as the RGGI states and California.",
        "c91": "The ISO-NE 2025 preset is an annual day-ahead on-peak average (Annual Markets Report, Table 4-2). The published spark spread at a 7.8 heat rate is 21.57; this result differs by a few cents because of the EIA emissions factor. The Fern preset pairs Western Hub trades for 2026-01-27 delivery with gas above 100 $/MMBtu at Northeast hubs. These are different locations, so the comparison is approximate."
      },
      "tr": {
        "c0": "Tutar",
        "c1": "Karbon",
        "c2": "Elektrik fiyatı",
        "c3": "Gaz hub fiyatı",
        "c4": "Baz ve taşıma",
        "c5": "Gaz birimi ısı oranı",
        "c6": "Gaz birimi VOM",
        "c7": "Gaz CO₂ katsayısı",
        "c8": "Karbon fiyatı",
        "c9": "Kömür fiyatı",
        "c10": "Kömür ısıl değeri",
        "c11": "Kömür birimi ısı oranı",
        "c12": "Kömür birimi VOM",
        "c13": "Kömür CO₂ katsayısı",
        "c14": "{p0} bir sayı olmalı.",
        "c15": "{p0} {p1} ile {p2} {p3} arasında olmalı. Girilen: {p4}.",
        "c16": "Karbon fiyatının tonu short ton veya metric ton olmalı.",
        "c17": "Karbon yok",
        "c18": "RGGI Auction 73, 37,65 $",
        "c19": "Gaz 4 $: karbon sırayı çevirir",
        "c20": "ISO-NE 2025 ortalaması",
        "c21": "PJM Western Hub, ucuz gaz günü",
        "c22": "Winter Storm Fern, gaz 100 $",
        "c23": "Spark spread ve ısı oranı",
        "c24": "{p0}Aralık: {p1} ile {p2}.",
        "c25": "tanımsız",
        "c26": "Örnek: PJM Western Hub gerçek zamanlı peak fiyatı 64,89 $/MWh (ICE, 2026-10-27 teslimat), EIA kıyas ısı oranı 7,0. Gaz, baz, VOM ve karbon fiyatı temsilî.",
        "c27": "Elektrik ve gaz",
        "c28": "Elektrik fiyatı, P",
        "c29": "Hub veya düğüm fiyatı.",
        "c30": "Gaz hub fiyatı, G",
        "c31": "Hub fiyatı sıfır veya negatifse örtük ısı oranı tanımsız kalır.",
        "c32": "Baz ve taşıma, Bg",
        "c33": "Hub ile santral teslim noktası arasındaki fark ve boru hattı maliyeti.",
        "c34": "Gaz birimi",
        "c35": "Isı oranı, HR",
        "c36": "EIA kıyası 7,0. 2025 test değerleri: combined cycle 7,535, gaz türbini 10,975.",
        "c37": "CO₂ katsayısı, gaz",
        "c38": "EIA: 116,65 lb/MMBtu.",
        "c39": "Karbon fiyatı, A",
        "c40": "Karbon programı olmayan yerde 0 gir. RGGI Auction 73, 2026-09-09: 37,65 $/short ton.",
        "c41": "Fiyatın tonu",
        "c42": "Katsayı bu tona çevrilir. Short ton 2.000 lb, metric ton 2.204,62 lb.",
        "c43": "Karşılaştırma için kömür birimi",
        "c44": "Kömür fiyatı, pc",
        "c45": "Isıl değer, hc",
        "c46": "Isı oranı, HRc",
        "c47": "CO₂ katsayısı, kömür",
        "c48": "EIA, bitümlü kömür: 205,57 lb/MMBtu.",
        "c49": "Gaz birimi: fiyattan temiz spark spread’e, $/MWh",
        "c50": "Adım",
        "c51": "Kalan marj",
        "c52": "Yakıt, hub fiyatıyla",
        "c53": "Temiz spark spread",
        "c54": "Kömür birimi: fiyattan temiz dark spread’e, $/MWh",
        "c55": "Yakıt, {p0} $/MMBtu",
        "c56": "Temiz dark spread",
        "c57": "Örtük ısı oranı ve birim verimi",
        "c58": "Ölçü",
        "c59": "Değer",
        "c60": "Karbonlu başabaş ısı oranı, MMBtu/MWh",
        "c61": "Gaz birimi verimi, HHV",
        "c62": "%{p0}",
        "c63": "Kömür birimi verimi, HHV",
        "c64": "Gaz birimi emisyonu, {p0}/MWh",
        "c65": "Kömür birimi emisyonu, {p0}/MWh",
        "c66": "Temiz spark spread {p0} $/MWh.",
        "c67": "{p0} Teslim yakıt ve karbon toplamı sıfır veya negatif, bu yüzden başabaş ısı oranı tanımsız.",
        "c68": "Başabaş ısı oranı {p0}, birimin ısı oranı {p1} MMBtu/MWh.",
        "c69": "{p0} {p1} Birim çalışır ve bu marjı kazanır.",
        "c70": "{p0} {p1} Birim tam başabaşta.",
        "c71": "{p0} {p1} Birim bu saatte çalışmaz, marjı sıfır olur.",
        "c72": "Teslim gaz, VOM ve karbon dahil başabaş ısı oranı {p0}, bir gaz türbininin {p1} değerinin bile üstünde. ",
        "c73": "Fiyatı bu maliyetle çalışan tipik bir gaz birimi belirlemiş görünmüyor. Santral başka boru hattında olabilir ya da marjda başka yakıt veya kıtlık vardır.",
        "c74": "Gaz birimi önde",
        "c75": "Kömür birimi önde",
        "c76": "İki birim eşit",
        "c77": "{p0}: gaz {p1}, kömür {p2} $/MWh.",
        "c78": "{p0} Kömür birimi gazdan fazla CO₂ salmıyor, karbon fiyatı bu farkı kapatmaz.",
        "c79": "{p0} Gaz birimi karbonsuz da önde, karbon farkı yalnızca açar.",
        "c80": "{p0} Sırayı çevirecek karbon fiyatı bu hesabın {p1} $/{p2} sınırının dışında.",
        "c81": "{p0} Sıra {p1} $/{p2} karbon fiyatında değişir.",
        "c82": "Isı oranına göre marj, $/MWh. Çizginin sıfırı kestiği yer başabaş ısı oranıdır",
        "c83": "Isı oranı, MMBtu/MWh",
        "c84": "EIA tarzı brüt",
        "c85": "Tüm maliyetler sonrası",
        "c86": "Karbon fiyatına göre marj, $/MWh. Kömür çizgisi daha dik düşer",
        "c87": "Karbon fiyatı, $/{p0}",
        "c88": "Kömür birimi",
        "c89": "Spark spread işletme marjıdır, santralin değeri değildir. EIA tarzı brüt rakamda boru hattı maliyeti, VOM ve finansman yoktur. Burada start-up maliyeti, minimum çalışma ve kısmi yük verimi de yoktur.",
        "c90": "Gaz bacağı santralin teslim noktasıyla eşleşmeli. Western Hub spark’ı için Henry Hub değil, bölgesel gaz endeksi kullanılır. Karbon yalnızca RGGI eyaletleri ve California gibi program olan yerlerde işler.",
        "c91": "ISO-NE 2025 hazır ayarı yıllık day-ahead on-peak ortalamasıdır (Annual Markets Report, Tablo 4-2). 7,8 ısı oranında yayımlanan spark 21,57; buradaki sonuç EIA emisyon katsayısı yüzünden birkaç cent farklıdır. Fern ayarı 2026-01-27 teslimatlı Western Hub işlemini, kuzeydoğu hub’larında 100 $/MMBtu’yu aşan gazla eşler; ikisi farklı noktalardır, yaklaşık okunmalıdır."
      }
    },
    // END LANGUAGE COPY
    id: 'spark-spread',
    title: 'Spark spread ve ısı oranı',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const localNumber = (value) => api.format.num(value, Number.isInteger(value) ? 0 : 3);
      const { num } = api.format;
      const fieldHelp = (key, text) => {
        const { min, max } = LIMITS[key];
        return api.t('c24', { p0: text ? `${text} ` : '', p1: localNumber(min), p2: localNumber(max) });
      };
      const field = (key, label, decimals, step, text) => api.number(key, {
        label,
        unit: LIMITS[key].unit,
        min: LIMITS[key].min,
        max: LIMITS[key].max,
        step,
        decimals,
        help: fieldHelp(key, text),
      });
      const axisNumber = (x) => num(x, Number.isInteger(x) ? 0 : 2);
      const orNone = (value, decimals) => (value === null ? api.t('c25') : num(value, decimals));
      const tonName = (v) => CARBON_UNITS[v.carbonUnit].label;

      api.example(api.t('c26'));
      api.presets(PRESETS);

      api.group(api.t('c27'));
      api.slider('P', {
        label: api.t('c28'),
        unit: LIMITS.P.unit,
        min: (v) => Math.min(0, v.P),
        max: (v) => Math.max(200, v.P),
        step: 0.01,
        decimals: 2,
        help: fieldHelp('P', api.t('c29')),
      });
      api.slider('G', {
        label: api.t('c30'),
        unit: LIMITS.G.unit,
        min: (v) => Math.min(0, v.G),
        max: (v) => Math.max(15, v.G),
        step: 0.01,
        decimals: 2,
        help: fieldHelp('G', api.t('c31')),
      });
      field('Bg', api.t('c32'), 2, 0.01, api.t('c33'));

      api.group(api.t('c34'));
      api.slider('hr', {
        label: api.t('c35'),
        unit: LIMITS.hr.unit,
        min: LIMITS.hr.min,
        max: LIMITS.hr.max,
        step: 0.005,
        decimals: 3,
        help: fieldHelp('hr', api.t('c36')),
      });
      field('V', 'Variable O&M, V', 2, 0.01);
      field('egLb', api.t('c37'), 2, 0.01, api.t('c38'));

      api.group(api.t('c1'));
      api.slider('A', {
        label: api.t('c39'),
        unit: '$/ton',
        min: 0,
        max: LIMITS.A.max,
        step: 0.01,
        decimals: 2,
        help: fieldHelp('A', api.t('c40')),
      });
      api.choice('carbonUnit', {
        label: api.t('c41'),
        options: [
          { value: 'short', label: 'short ton (RGGI)' },
          { value: 'metric', label: 'metric ton (California)' },
        ],
        help: api.t('c42'),
      });

      api.group(api.t('c43'));
      field('pc', api.t('c44'), 2, 0.01);
      field('hc', api.t('c45'), 2, 0.1);
      field('hrc', api.t('c46'), 3, 0.1);
      field('Vc', 'Variable O&M, Vc', 2, 0.01);
      field('ecLb', api.t('c47'), 2, 0.01, api.t('c48'));

      api.formula((v, r, tex) => {
        const exact = (value, most) => tex(value, places(value, most === undefined ? 4 : most));
        const signed = (value, decimals) => (value < 0 ? `(${tex(value, decimals)})` : tex(value, decimals));
        const inner = (value) => (value < 0 ? `(${exact(value)})` : exact(value));
        const heatRate = (value) => (value === null ? String.raw`\text{tanımsız}` : tex(value, 2));
        const perTon = String.raw`\text{${tonName(v)}/MMBtu}`;
        const lbPerTon = exact(CARBON_UNITS[v.carbonUnit].lb, 2);
        return [
          String.raw`SS = P - HR\,(G + B_g) - V - HR\,e_g\,A`,
          String.raw`= ${inner(v.P)} - ${exact(v.hr)} \times (${inner(v.G)} + ${inner(v.Bg)}) - ${exact(v.V)} - ${exact(v.hr)} \times ${tex(r.eg, 6)} \times ${exact(v.A)}`,
          String.raw`= ${signed(v.P, 2)} - ${signed(r.fuel, 2)} - ${tex(v.V, 2)} - ${tex(r.carbon, 2)} = ${tex(r.clean, 2)}\ \text{\$/MWh}`,
          String.raw`e_g = \frac{${exact(v.egLb)}}{${lbPerTon}} = ${tex(r.eg, 6)}\ ${perTon}`,
          String.raw`IHR = \frac{P}{G} = \frac{${exact(v.P)}}{${exact(v.G)}} = ${heatRate(r.ihr)}`,
          String.raw`IHR^{net} = \frac{P - V}{G + B_g} = \frac{${exact(v.P - v.V)}}{${exact(r.delivered)}} = ${heatRate(r.ihrNet)}`,
          String.raw`\eta = \frac{3412}{HR \times 1000} = \frac{3412}{${exact(v.hr * 1000)}} = \%${tex(r.efficiency * 100, 1)}`,
          String.raw`DS = P - HR_c\,\frac{p_c}{h_c} - V_c - HR_c\,e_c\,A`,
          String.raw`= ${inner(v.P)} - ${exact(v.hrc)} \times \frac{${exact(v.pc)}}{${exact(v.hc)}} - ${exact(v.Vc)} - ${exact(v.hrc)} \times ${tex(r.ec, 6)} \times ${exact(v.A)}`,
          String.raw`= ${signed(v.P, 2)} - ${tex(r.coalFuel, 2)} - ${tex(v.Vc, 2)} - ${tex(r.coalCarbon, 2)} = ${tex(r.cleanDark, 2)}\ \text{\$/MWh}`,
        ];
      });

      api.table((v, r) => ({
        caption: api.t('c49'),
        columns: [api.t('c50'), api.t('c0'), api.t('c51')],
        rows: [
          [api.t('c2'), num(v.P, 2), num(v.P, 2)],
          [api.t('c52'), num(-r.fuelHub, 2), num(r.spreadHub, 2)],
          [api.t('c4'), num(-r.fuelBasis, 2), num(r.spreadDelivered, 2)],
          ['Variable O&M', num(-v.V, 2), num(r.spreadAfterVom, 2)],
          [api.t('c1'), num(-r.carbon, 2), num(r.clean, 2)],
          { total: true, cells: [api.t('c53'), '', num(r.clean, 2)] },
        ],
      }));

      api.table((v, r) => ({
        caption: api.t('c54'),
        columns: [api.t('c50'), api.t('c0'), api.t('c51')],
        rows: [
          [api.t('c2'), num(v.P, 2), num(v.P, 2)],
          [api.t('c55', { p0: num(r.coalPrice, 3) }), num(-r.coalFuel, 2), num(v.P - r.coalFuel, 2)],
          ['Variable O&M', num(-v.Vc, 2), num(r.dark, 2)],
          [api.t('c1'), num(-r.coalCarbon, 2), num(r.cleanDark, 2)],
          { total: true, cells: [api.t('c56'), '', num(r.cleanDark, 2)] },
        ],
      }));

      api.table((v, r) => ({
        caption: api.t('c57'),
        columns: [api.t('c58'), api.t('c59')],
        rows: [
          ['IHR = P / G, MMBtu/MWh', orNone(r.ihr, 2)],
          ['Net IHR = (P − V) / (G + Bg), MMBtu/MWh', orNone(r.ihrNet, 2)],
          [api.t('c60'), orNone(r.ihrCarbon, 2)],
          [api.t('c61'), api.t('c62', { p0: num(r.efficiency * 100, 1) })],
          [api.t('c63'), api.t('c62', { p0: num(r.coalEfficiency * 100, 1) })],
          [api.t('c64', { p0: tonName(v) }), num(r.emissions, 3)],
          [api.t('c65', { p0: tonName(v) }), num(r.coalEmissions, 3)],
        ],
      }));

      api.text((v, r) => {
        const margin = api.t('c66', { p0: num(r.clean, 2) });
        if (r.ihrCarbon === null) {
          return api.t('c67', { p0: margin });
        }
        const rate = api.t('c68', { p0: num(r.ihrCarbon, 2), p1: num(v.hr, 3) });
        if (r.runs) return api.t('c69', { p0: margin, p1: rate });
        if (r.clean === 0) return api.t('c70', { p0: margin, p1: rate });
        return api.t('c71', { p0: margin, p1: rate });
      });

      api.text((v, r) => {
        if (r.ihrCarbon === null || r.ihrCarbon <= GAS_TURBINE_HR) return '';
        return api.t('c72', { p0: num(r.ihrCarbon, 2), p1: num(GAS_TURBINE_HR, 3) })
          + api.t('c73');
      });

      api.text((v, r) => {
        const lead = { gas: api.t('c74'), coal: api.t('c75'), tie: api.t('c76') }[r.leader];
        const gap = api.t('c77', { p0: lead, p1: num(r.clean, 2), p2: num(r.cleanDark, 2) });
        if (r.switchCarbon === null) return api.t('c78', { p0: gap });
        if (r.switchCarbon < 0) return api.t('c79', { p0: gap });
        if (r.switchCarbon > LIMITS.A.max) return api.t('c80', { p0: gap, p1: localNumber(LIMITS.A.max), p2: tonName(v) });
        return api.t('c81', { p0: gap, p1: num(r.switchCarbon, 2), p2: tonName(v) });
      });

      // The axis runs to a round tick and the end labels sit there, so a line must reach it.
      api.chart((v, r) => {
        const breakEven = r.ihrCarbon === null ? 0 : r.ihrCarbon;
        const top = roundTop(HR_AXIS_TOPS, breakEven * 1.1);
        const points = sweep(0, top, 40, [v.hr, r.ihrCarbon]);
        const allIn = r.delivered + r.carbonPerMmbtu;
        return {
          type: 'line',
          title: api.t('c82'),
          x: { label: api.t('c83'), format: axisNumber },
          y: { format: (value) => num(value, 2) },
          series: [
            { name: api.t('c84'), points: points.map((x) => [x, v.P - x * v.G]) },
            { name: api.t('c85'), points: points.map((x) => [x, v.P - v.V - x * allIn]) },
          ],
          marker: v.hr,
        };
      });

      api.chart((v, r) => {
        const crossing = r.switchCarbon !== null && r.switchCarbon > 0 ? r.switchCarbon : 0;
        const top = roundTop(CARBON_AXIS_TOPS, Math.max(v.A, crossing * 1.1));
        const points = sweep(0, top, 40, [v.A, r.switchCarbon]);
        return {
          type: 'line',
          title: api.t('c86'),
          x: { label: api.t('c87', { p0: tonName(v) }), format: axisNumber },
          y: { format: (value) => num(value, 2) },
          series: [
            { name: api.t('c34'), points: points.map((x) => [x, r.spreadAfterVom - r.emissions * x]) },
            { name: api.t('c88'), points: points.map((x) => [x, r.dark - r.coalEmissions * x]) },
          ],
          marker: v.A,
        };
      });

      api.note(api.t('c89'));
      api.note(api.t('c90'));
      api.note(api.t('c91'));
    },
  });
})();
