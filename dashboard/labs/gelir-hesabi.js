// Revenue requirement, from rate base to an average price per kWh.
// Formulas and numbers: research note 15-calc-utility-retail-policy.md, Calculation 1,
//   worked examples A and B. 18-verification-calc-b.md corrects nothing in Calculation 1.
// Tax lines 34 and 35: PJM OATT Attachment H-26, Transource West Virginia, rate year 2027,
//   with p and TEP at zero as in that filing. Preferred stock is left out, as in example B.
(function () {
  'use strict';

  const MONEY = 'milyon $';

  // One place for each input's label, unit and range, read by the inputs and by compute.
  const LIMITS = {
    gross: {
      label: 'Brüt tesis (gross plant)',
      unit: MONEY,
      min: 0,
      max: 500000,
      step: 100,
    },
    accDep: {
      label: 'Birikmiş amortisman',
      unit: MONEY,
      min: 0,
      max: 500000,
      step: 100,
      help: 'Brüt tesisi aşamaz.',
    },
    adit: {
      label: 'ADIT',
      unit: MONEY,
      min: 0,
      max: 100000,
      step: 10,
      help: 'Ertelenmiş vergi. Müşterinin önden ödediği, maliyetsiz bir fon sayılır ve rate base\'den düşülür.',
    },
    materials: { label: 'Malzeme ve yedek parça', unit: MONEY, min: 0, max: 20000, step: 10 },
    prepay: { label: 'Ön ödemeler (prepayments)', unit: MONEY, min: 0, max: 20000, step: 10 },
    om: {
      label: 'O&M, yakıt hariç',
      unit: MONEY,
      min: 0,
      max: 50000,
      step: 10,
      help: 'Sekizde biri işletme sermayesi olarak rate base\'e de girer.',
    },
    fuel: { label: 'Yakıt', unit: MONEY, min: 0, max: 50000, step: 10 },
    dep: { label: 'Amortisman gideri', unit: MONEY, min: 0, max: 50000, step: 10 },
    otherTax: {
      label: 'Diğer vergiler',
      unit: MONEY,
      min: 0,
      max: 20000,
      step: 10,
      help: 'Emlak, bordro ve benzeri, gelir vergisi dışındaki vergiler.',
    },
    credits: {
      label: 'Gelir kredileri (revenue credits)',
      unit: MONEY,
      min: 0,
      max: 20000,
      step: 5,
      help: 'Kira gibi diğer gelirler. Gelir gereksiniminden düşülür.',
    },
    wd: {
      label: 'Borç payı',
      unit: '%',
      min: 0,
      max: 100,
      step: 1,
      help: 'Özkaynak payı kalan kısımdır: 100 eksi borç payı.',
    },
    kd: { label: 'Borç maliyeti', unit: '%', min: 0, max: 20, step: 0.05 },
    ke: {
      label: 'ROE',
      unit: '%',
      min: 0,
      max: 25,
      step: 0.05,
      decimals: 2,
      help: 'ABD\'de izin verilen ortalama elektrik ROE\'si 2026 ilk yarıda %9,84 (S&P, ikincil kaynak). H-26 şablonunda %10,50.',
    },
    fit: {
      label: 'Federal gelir vergisi (FIT)',
      unit: '%',
      min: 0,
      max: 50,
      step: 0.5,
    },
    sit: {
      label: 'Eyalet gelir vergisi (SIT)',
      unit: '%',
      min: 0,
      max: 20,
      step: 0.5,
    },
    sales: { label: 'Yıllık satış', unit: 'GWh', min: 1, max: 5000000, step: 100 },
  };

  // Worked example B of note 15. The company is illustrative, the rules are real.
  const DEFAULTS = {
    gross: 13000,
    accDep: 4500,
    adit: 1250,
    materials: 200,
    prepay: 30,
    om: 620,
    fuel: 900,
    dep: 416,
    otherTax: 130,
    credits: 40,
    wd: 47,
    kd: 5,
    ke: 9.8,
    fit: 21,
    sit: 6.5,
    sales: 24000,
  };

  const BP_50 = 0.005;

  const plain = (value) => new Intl.NumberFormat('tr-TR', { maximumFractionDigits: 2 }).format(value);

  function checkRanges(inputs) {
    const problems = [];
    for (const [key, limit] of Object.entries(LIMITS)) {
      const value = inputs[key];
      const range = `${plain(limit.min)} ile ${plain(limit.max)} ${limit.unit} arasında olmalı`;
      if (typeof value !== 'number' || !Number.isFinite(value)) {
        problems.push(`${limit.label}: sayı girilmedi. ${range}.`);
      } else if (value < limit.min || value > limit.max) {
        problems.push(`${limit.label}: ${range}, girilen ${plain(value)}.`);
      }
    }
    return problems;
  }

  // The arithmetic alone. Inputs here are already in range, except in the ROE sweep of the chart.
  function calculate(v) {
    const wd = v.wd / 100;
    const we = (100 - v.wd) / 100;
    const kd = v.kd / 100;
    const ke = v.ke / 100;
    const fit = v.fit / 100;
    const sit = v.sit / 100;

    const cwc = v.om / 8;
    const rb = v.gross - v.accDep - v.adit + cwc + v.materials + v.prepay;

    const debtCost = wd * kd;
    const equityCost = we * ke;
    const R = debtCost + equityCost;
    const T = 1 - (1 - sit) * (1 - fit);
    const grossUp = 1 / (1 - T);
    // With no cost of capital there is no return to tax, and R would divide by zero.
    const cit = R > 0 ? (T / (1 - T)) * (1 - debtCost / R) : 0;

    const interest = rb * debtCost;
    const equityReturn = rb * equityCost;
    const ret = rb * R;
    const tax = ret * cit;
    const rr = v.om + v.fuel + v.dep + v.otherTax + ret + tax - v.credits;

    const toCents = (amount) => (amount / v.sales) * 100;
    const roe50 = rb * we * BP_50 * grossUp;

    return {
      cwc, rb, wd, we, kd, ke, fit, sit, debtCost, equityCost, R, T, grossUp, cit,
      interest, equityReturn, ret, tax, rr,
      preTaxWacc: R + R * cit,
      price: toCents(rr),
      priceMwh: toCents(rr) * 10,
      taxCents: toCents(tax),
      roe50,
      roe50Cent: toCents(roe50),
      items: [
        { label: 'O&M', value: v.om },
        { label: 'Yakıt', value: v.fuel },
        { label: 'Amortisman', value: v.dep },
        { label: 'Diğer vergiler', value: v.otherTax },
        { label: 'Borç faizi', value: interest },
        { label: 'Özkaynak getirisi', value: equityReturn },
        { label: 'Gelir vergisi', value: tax },
        { label: 'Gelir kredileri', value: -v.credits },
      ],
    };
  }

  // Returns { ok, problems } and, only when ok, the numbers. Rejected inputs leave the screen
  // with messages and no figures, because a stale or NaN result is worse than none.
  function compute(inputs) {
    const problems = checkRanges(inputs);
    if (problems.length) return { ok: false, problems };

    if (inputs.accDep > inputs.gross) {
      return { ok: false, problems: ['Birikmiş amortisman brüt tesisi aşamaz.'] };
    }
    const result = calculate(inputs);
    if (result.rb < 0) {
      return {
        ok: false,
        problems: ['Rate base sıfırın altına düştü. Birikmiş amortisman ve ADIT birlikte brüt tesise göre çok yüksek.'],
      };
    }
    if (result.rr < 0) {
      return {
        ok: false,
        problems: ['Gelir kredileri tüm giderleri ve getiriyi aşıyor. Gelir gereksinimi sıfırın altına inemez.'],
      };
    }
    return { ok: true, problems: [], ...result };
  }

  const PRESETS = [
    { label: 'Örnek', values: { ...DEFAULTS } },
    { label: 'ROE +50 baz puan', values: { ...DEFAULTS, ke: 10.3 } },
    { label: 'ROE %10,50, H-26 şablonu', values: { ...DEFAULTS, ke: 10.5 } },
    { label: 'Borç payı %60', values: { ...DEFAULTS, wd: 60 } },
    { label: 'Tesis +1 milyar $', values: { ...DEFAULTS, gross: 14000 } },
  ];

  // Shortest form that keeps the number exact, up to `most` decimals, so the substituted
  // formula can be redone by hand from what the reader typed.
  function places(value, most = 3) {
    for (let digits = 0; digits < most; digits += 1) {
      if (Math.abs(value - Number(value.toFixed(digits))) < 1e-9) return digits;
    }
    return most;
  }

  function sweep(v) {
    const top = Math.min(LIMITS.ke.max, Math.max(15, v.ke * 1.25));
    const points = [v.ke];
    for (let roe = 0; roe <= top; roe += 0.5) points.push(roe);
    return [...new Set(points)].sort((a, b) => a - b);
  }

  KB.registerLab({
    id: 'gelir-hesabi',
    title: 'Gelir gereksinimi',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num } = api.format;
      const number = (key) => api.number(key, LIMITS[key]);

      api.example('Örnek: dikey entegre bir şirket. Sayılar temsilîdir, kurallar gerçek.');
      api.presets(PRESETS);

      api.group('Sermaye yapısı ve getiri');
      api.slider('ke', LIMITS.ke);
      api.slider('wd', LIMITS.wd);
      number('kd');

      api.group('Rate base');
      number('gross');
      number('accDep');
      number('adit');
      number('materials');
      number('prepay');

      api.group('Yıllık giderler');
      number('om');
      number('fuel');
      number('dep');
      number('otherTax');
      number('credits');

      api.group('Vergi ve satış');
      number('fit');
      number('sit');
      number('sales');

      api.text((v, r) => (r.ok ? '' : 'Hesap durdu. Aşağıdaki girdileri düzeltince sonuçlar geri gelir.'));

      api.formula((v, r, tex) => {
        if (!r.ok) return [];
        const x = (value) => tex(value, places(value));
        const share = (value) => tex(value, places(value, 4));
        const pct = (value, digits) => String.raw`${tex(value * 100, digits)}\,\%`;
        const typed = (value) => pct(value, Math.max(2, places(value * 100)));
        const money = (value) => tex(value, 1);
        const unit = String.raw`\ \text{milyon \$}`;
        const citValue = r.R > 0
          ? String.raw`= ${tex(r.T / (1 - r.T), 5)} \times \left(1 - \frac{${pct(r.debtCost, 3)}}{${pct(r.R, 3)}}\right) = ${pct(r.cit, 3)}`
          : String.raw`= 0 \quad (R = 0)`;
        return [
          String.raw`RB = GP - AD - ADIT + \frac{OM}{8} + MS + PP`,
          String.raw`= ${x(v.gross)} - ${x(v.accDep)} - ${x(v.adit)} + \frac{${x(v.om)}}{8} + ${x(v.materials)} + ${x(v.prepay)} = ${money(r.rb)}${unit}`,
          String.raw`R = w_d k_d + w_e k_e = ${share(r.wd)} \times ${typed(r.kd)} + ${share(r.we)} \times ${typed(r.ke)}`,
          String.raw`= ${pct(r.debtCost, 3)} + ${pct(r.equityCost, 3)} = ${pct(r.R, 3)}`,
          String.raw`T = 1 - (1 - SIT)(1 - FIT) = 1 - (1 - ${share(r.sit)})(1 - ${share(r.fit)}) = ${pct(r.T, 3)}`,
          String.raw`CIT = \frac{T}{1 - T}\left(1 - \frac{w_d k_d}{R}\right)`,
          citValue,
          String.raw`\text{Getiri} = RB \times R = ${money(r.rb)} \times ${pct(r.R, 3)} = ${money(r.ret)}${unit}`,
          String.raw`\text{Gelir vergisi} = \text{Getiri} \times CIT = ${money(r.ret)} \times ${pct(r.cit, 3)} = ${money(r.tax)}${unit}`,
          String.raw`RR = OM + \text{Yakıt} + Dep + T_{\text{diğer}} + \text{Getiri} + \text{Vergi} - RC`,
          String.raw`= ${x(v.om)} + ${x(v.fuel)} + ${x(v.dep)} + ${x(v.otherTax)} + ${money(r.ret)} + ${money(r.tax)} - ${x(v.credits)} = ${money(r.rr)}${unit}`,
          String.raw`p = \frac{RR}{\text{Satış}} = \frac{${money(r.rr)}}{${x(v.sales)}\ \text{GWh}} \times 100 = ${tex(r.price, 3)}\ \text{cent/kWh}`,
          String.raw`\Delta RR_{50\,bp} = \frac{RB \times w_e \times 0{,}005}{1 - T} = \frac{${money(r.rb)} \times ${share(r.we)} \times 0{,}005}{${tex(1 - r.T, 5)}} = ${money(r.roe50)}${unit}`,
        ];
      });

      api.table((v, r) => {
        if (!r.ok) {
          return {
            caption: 'Düzeltilecek girdiler',
            columns: ['Sorun'],
            rows: r.problems.map((problem) => [problem]),
          };
        }
        const cents = (value) => num((value / v.sales) * 100, 3);
        return {
          caption: 'Gelir gereksinimi, kalem kalem',
          columns: ['Kalem', MONEY, 'cent/kWh'],
          rows: [
            ...r.items.map((item) => [item.label, num(item.value, 1), cents(item.value)]),
            { total: true, cells: ['Gelir gereksinimi', num(r.rr, 1), num(r.price, 3)] },
          ],
        };
      });

      api.text((v, r) => {
        if (!r.ok) return '';
        const share = r.rr > 0 ? ` Getiri artı gelir vergisinin gereksinimdeki payı: %${num(((r.ret + r.tax) / r.rr) * 100, 1)}.` : '';
        return `Gereksinim ${num(r.rr, 1)} milyon $, ortalama fiyat ${num(r.price, 3)} cent/kWh, yani ${num(r.priceMwh, 2)} $/MWh.${share}`;
      });

      api.text((v, r) => {
        if (!r.ok) return '';
        if (r.we === 0) return 'Özkaynak payı sıfır. ROE de gelir vergisi de sonucu etkilemiyor.';
        return `ROE'de 50 baz puan ${num(r.roe50, 1)} milyon $ veya ${num(r.roe50Cent, 3)} cent/kWh ediyor. `
          + `Müşteri 1 $ özkaynak getirisi için ${num(r.grossUp, 2)} $ öder. Borç maliyeti bu vergi kalemini değiştirmez. `
          + `Rate base'e eklenen her 1 milyar $ ise yılda ${num(r.preTaxWacc * 1000, 1)} milyon $ getiri ve vergi ekler, amortisman hariç.`;
      });

      api.chart((v, r) => {
        if (!r.ok) return null;
        const points = sweep(v).map((roe) => [roe, calculate({ ...v, ke: roe })]);
        return {
          type: 'line',
          title: 'ROE\'ye göre ortalama fiyat, cent/kWh',
          x: { label: 'ROE, %', format: (roe) => num(roe, roe % 1 === 0 ? 0 : 2) },
          y: { format: (value) => `${num(value, 3)} cent/kWh`, tick: (value) => num(value, 2) },
          series: [
            { name: 'Gelir vergisi dahil', points: points.map(([roe, one]) => [roe, one.price]) },
            { name: 'Vergi eklenmeseydi', points: points.map(([roe, one]) => [roe, one.price - one.taxCents]) },
          ],
          marker: v.ke,
        };
      });

      api.chart((v, r) => (r.ok
        ? {
          type: 'bar',
          title: 'Gelir gereksinimi kalemleri, milyon $',
          items: r.items,
          format: (value) => num(value, 1),
        }
        : null));

      api.note('Kim düzenler: dağıtımı ve dikey entegre eyaletlerde üretimi eyaletler, iletimi FERC düzenler. '
        + 'Toplama aynıdır, ROE ve test yılı değişir. ROE açık davada tartışılır.');

      api.note('Yayımlanmış veride: kalemler FERC Form 1\'e kadar izlenir. H-26 şablonu iletim O&M\'ini 321.112.b, '
        + 'amortismanı 336.7.b&d, emlak vergisini 263.10.i satırlarından alır. '
        + 'PJM her iletim sahibinin doldurulmuş formül tarifesi çalışma sayfalarını yayımlar.');

      api.note('Basitleştirmeler: preferred stock, yapım halindeki tesis (CWIP) ve H-26\'daki p ile TEP terimleri yok. '
        + 'Bakiyeler dosyadaki 13 aylık ortalama yerine tek sayı. Burada fiyat tüm sınıfların ortalamasıdır, sınıflara dağıtım ayrı bir hesap.');
    },
  });
})();
