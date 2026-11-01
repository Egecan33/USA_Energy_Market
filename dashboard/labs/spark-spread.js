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
      label: 'PJM Western Hub, ucuz gaz günü',
      values: { ...DEFAULTS, P: 46.99, G: 1.34, Bg: 0, V: 0, A: 0 },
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
    id: 'spark-spread',
    title: 'Spark spread ve ısı oranı',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num } = api.format;
      const fieldHelp = (key, text) => {
        const { min, max } = LIMITS[key];
        return `${text ? `${text} ` : ''}Aralık: ${shown(min)} ile ${shown(max)}.`;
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
      const orNone = (value, decimals) => (value === null ? 'tanımsız' : num(value, decimals));
      const tonName = (v) => CARBON_UNITS[v.carbonUnit].label;

      api.example('Örnek: PJM Western Hub gerçek zamanlı peak fiyatı 64,89 $/MWh (ICE, 2026-10-28 teslimat), EIA kıyas ısı oranı 7,0. Gaz, baz, VOM ve karbon fiyatı temsilî.');
      api.presets(PRESETS);

      api.group('Elektrik ve gaz');
      api.slider('P', {
        label: 'Elektrik fiyatı, P',
        unit: LIMITS.P.unit,
        min: (v) => Math.min(0, v.P),
        max: (v) => Math.max(200, v.P),
        step: 0.01,
        decimals: 2,
        help: fieldHelp('P', 'Hub veya düğüm fiyatı.'),
      });
      api.slider('G', {
        label: 'Gaz hub fiyatı, G',
        unit: LIMITS.G.unit,
        min: (v) => Math.min(0, v.G),
        max: (v) => Math.max(15, v.G),
        step: 0.01,
        decimals: 2,
        help: fieldHelp('G', 'Hub fiyatı sıfır veya negatifse örtük ısı oranı tanımsız kalır.'),
      });
      field('Bg', 'Baz ve taşıma, Bg', 2, 0.01, 'Hub ile santral teslim noktası arasındaki fark ve boru hattı maliyeti.');

      api.group('Gaz birimi');
      api.slider('hr', {
        label: 'Isı oranı, HR',
        unit: LIMITS.hr.unit,
        min: LIMITS.hr.min,
        max: LIMITS.hr.max,
        step: 0.005,
        decimals: 3,
        help: fieldHelp('hr', 'EIA kıyası 7,0. 2025 test değerleri: combined cycle 7,535, gaz türbini 10,975.'),
      });
      field('V', 'Variable O&M, V', 2, 0.01);
      field('egLb', 'CO₂ katsayısı, gaz', 2, 0.01, 'EIA: 116,65 lb/MMBtu.');

      api.group('Karbon');
      api.slider('A', {
        label: 'Karbon fiyatı, A',
        unit: '$/ton',
        min: 0,
        max: LIMITS.A.max,
        step: 0.01,
        decimals: 2,
        help: fieldHelp('A', 'Karbon programı olmayan yerde 0 gir. RGGI Auction 73, 2026-09-09: 37,65 $/short ton.'),
      });
      api.choice('carbonUnit', {
        label: 'Fiyatın tonu',
        options: [
          { value: 'short', label: 'short ton (RGGI)' },
          { value: 'metric', label: 'metric ton (California)' },
        ],
        help: 'Katsayı bu tona çevrilir. Short ton 2.000 lb, metric ton 2.204,62 lb.',
      });

      api.group('Karşılaştırma için kömür birimi');
      field('pc', 'Kömür fiyatı, pc', 2, 0.01);
      field('hc', 'Isıl değer, hc', 2, 0.1);
      field('hrc', 'Isı oranı, HRc', 3, 0.1);
      field('Vc', 'Variable O&M, Vc', 2, 0.01);
      field('ecLb', 'CO₂ katsayısı, kömür', 2, 0.01, 'EIA, bitümlü kömür: 205,57 lb/MMBtu.');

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
        caption: 'Gaz birimi: fiyattan temiz spark spread’e, $/MWh',
        columns: ['Adım', 'Tutar', 'Kalan marj'],
        rows: [
          ['Elektrik fiyatı', num(v.P, 2), num(v.P, 2)],
          ['Yakıt, hub fiyatıyla', num(-r.fuelHub, 2), num(r.spreadHub, 2)],
          ['Baz ve taşıma', num(-r.fuelBasis, 2), num(r.spreadDelivered, 2)],
          ['Variable O&M', num(-v.V, 2), num(r.spreadAfterVom, 2)],
          ['Karbon', num(-r.carbon, 2), num(r.clean, 2)],
          { total: true, cells: ['Temiz spark spread', '', num(r.clean, 2)] },
        ],
      }));

      api.table((v, r) => ({
        caption: 'Kömür birimi: fiyattan temiz dark spread’e, $/MWh',
        columns: ['Adım', 'Tutar', 'Kalan marj'],
        rows: [
          ['Elektrik fiyatı', num(v.P, 2), num(v.P, 2)],
          [`Yakıt, ${num(r.coalPrice, 3)} $/MMBtu`, num(-r.coalFuel, 2), num(v.P - r.coalFuel, 2)],
          ['Variable O&M', num(-v.Vc, 2), num(r.dark, 2)],
          ['Karbon', num(-r.coalCarbon, 2), num(r.cleanDark, 2)],
          { total: true, cells: ['Temiz dark spread', '', num(r.cleanDark, 2)] },
        ],
      }));

      api.table((v, r) => ({
        caption: 'Örtük ısı oranı ve birim verimi',
        columns: ['Ölçü', 'Değer'],
        rows: [
          ['IHR = P / G, MMBtu/MWh', orNone(r.ihr, 2)],
          ['Net IHR = (P − V) / (G + Bg), MMBtu/MWh', orNone(r.ihrNet, 2)],
          ['Karbonlu başabaş ısı oranı, MMBtu/MWh', orNone(r.ihrCarbon, 2)],
          ['Gaz birimi verimi, HHV', `%${num(r.efficiency * 100, 1)}`],
          ['Kömür birimi verimi, HHV', `%${num(r.coalEfficiency * 100, 1)}`],
          [`Gaz birimi emisyonu, ${tonName(v)}/MWh`, num(r.emissions, 3)],
          [`Kömür birimi emisyonu, ${tonName(v)}/MWh`, num(r.coalEmissions, 3)],
        ],
      }));

      api.text((v, r) => {
        const margin = `Temiz spark spread ${num(r.clean, 2)} $/MWh.`;
        if (r.ihrCarbon === null) {
          return `${margin} Teslim yakıt ve karbon toplamı sıfır veya negatif, bu yüzden başabaş ısı oranı tanımsız.`;
        }
        const rate = `Başabaş ısı oranı ${num(r.ihrCarbon, 2)}, birimin ısı oranı ${num(v.hr, 3)} MMBtu/MWh.`;
        if (r.runs) return `${margin} ${rate} Birim çalışır ve bu marjı kazanır.`;
        if (r.clean === 0) return `${margin} ${rate} Birim tam başabaşta.`;
        return `${margin} ${rate} Birim bu saatte çalışmaz, marjı sıfır olur.`;
      });

      api.text((v, r) => {
        if (r.ihrCarbon === null || r.ihrCarbon <= GAS_TURBINE_HR) return '';
        return `Teslim gaz, VOM ve karbon dahil başabaş ısı oranı ${num(r.ihrCarbon, 2)}, bir gaz türbininin ${num(GAS_TURBINE_HR, 3)} değerinin bile üstünde. `
          + 'Fiyatı bu maliyetle çalışan tipik bir gaz birimi belirlemiş görünmüyor. Santral başka boru hattında olabilir ya da marjda başka yakıt veya kıtlık vardır.';
      });

      api.text((v, r) => {
        const lead = { gas: 'Gaz birimi önde', coal: 'Kömür birimi önde', tie: 'İki birim eşit' }[r.leader];
        const gap = `${lead}: gaz ${num(r.clean, 2)}, kömür ${num(r.cleanDark, 2)} $/MWh.`;
        if (r.switchCarbon === null) return `${gap} Kömür birimi gazdan fazla CO₂ salmıyor, karbon fiyatı bu farkı kapatmaz.`;
        if (r.switchCarbon < 0) return `${gap} Gaz birimi karbonsuz da önde, karbon farkı yalnızca açar.`;
        if (r.switchCarbon > LIMITS.A.max) return `${gap} Sırayı çevirecek karbon fiyatı bu hesabın ${shown(LIMITS.A.max)} $/${tonName(v)} sınırının dışında.`;
        return `${gap} Sıra ${num(r.switchCarbon, 2)} $/${tonName(v)} karbon fiyatında değişir.`;
      });

      // The axis runs to a round tick and the end labels sit there, so a line must reach it.
      api.chart((v, r) => {
        const breakEven = r.ihrCarbon === null ? 0 : r.ihrCarbon;
        const top = roundTop(HR_AXIS_TOPS, breakEven * 1.1);
        const points = sweep(0, top, 40, [v.hr, r.ihrCarbon]);
        const allIn = r.delivered + r.carbonPerMmbtu;
        return {
          type: 'line',
          title: 'Isı oranına göre marj, $/MWh. Çizginin sıfırı kestiği yer başabaş ısı oranıdır',
          x: { label: 'Isı oranı, MMBtu/MWh', format: axisNumber },
          y: { format: (value) => num(value, 2) },
          series: [
            { name: 'EIA tarzı brüt', points: points.map((x) => [x, v.P - x * v.G]) },
            { name: 'Tüm maliyetler sonrası', points: points.map((x) => [x, v.P - v.V - x * allIn]) },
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
          title: 'Karbon fiyatına göre marj, $/MWh. Kömür çizgisi daha dik düşer',
          x: { label: `Karbon fiyatı, $/${tonName(v)}`, format: axisNumber },
          y: { format: (value) => num(value, 2) },
          series: [
            { name: 'Gaz birimi', points: points.map((x) => [x, r.spreadAfterVom - r.emissions * x]) },
            { name: 'Kömür birimi', points: points.map((x) => [x, r.dark - r.coalEmissions * x]) },
          ],
          marker: v.A,
        };
      });

      api.note('Spark spread işletme marjıdır, santralin değeri değildir. EIA tarzı brüt rakamda boru hattı maliyeti, VOM ve finansman yoktur. Burada start-up maliyeti, minimum çalışma ve kısmi yük verimi de yoktur.');
      api.note('Gaz bacağı santralin teslim noktasıyla eşleşmeli. Western Hub spark’ı için Henry Hub değil, bölgesel gaz endeksi kullanılır. Karbon yalnızca RGGI eyaletleri ve California gibi program olan yerlerde işler.');
      api.note('ISO-NE 2025 hazır ayarı yıllık day-ahead on-peak ortalamasıdır (Annual Markets Report, Tablo 4-2). 7,8 ısı oranında yayımlanan spark 21,57; buradaki sonuç EIA emisyon katsayısı yüzünden birkaç cent farklıdır. Fern ayarı 2026-01-27 teslimatlı Western Hub işlemini, kuzeydoğu hub’larında 100 $/MMBtu’yu aşan gazla eşler; ikisi farklı noktalardır, yaklaşık okunmalıdır.');
    },
  });
})();
