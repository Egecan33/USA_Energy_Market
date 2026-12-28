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
      help: '2021-2025\'te izin verilen ortalama ROE CAISO\'da %10,2, PJM\'de %9,5, NYISO ve ISO-NE\'de %9,3 (LBNL, Temmuz 2026, S&P verisi). H-26 şablonunda %10,50.',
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
    errorNumberLocale: 'tr',
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Item",
        "c1": "Return",
        "c2": "Depreciation",
        "c3": "Tax",
        "c4": "Problem",
        "c5": "million $",
        "c6": "Gross plant",
        "c7": "Accumulated depreciation",
        "c8": "Cannot exceed gross plant.",
        "c9": "Deferred tax: treated as cost-free funds advanced by customers and deducted from rate base.",
        "c10": "Materials and spare parts",
        "c11": "Prepayments",
        "c12": "O&M, excluding fuel",
        "c13": "One eighth also enters rate base as working capital.",
        "c14": "Fuel",
        "c15": "Depreciation expense",
        "c16": "Other taxes",
        "c17": "Property, payroll and other taxes apart from income tax.",
        "c18": "Revenue credits",
        "c19": "Other income, such as rent, deducted from the revenue requirement.",
        "c20": "Debt share",
        "c21": "Equity is the remainder: 100 minus the debt share.",
        "c22": "Cost of debt",
        "c23": "Authorized ROEs averaged 10.2% in CAISO, 9.5% in PJM and 9.3% in NYISO and ISO-NE over 2021-2025 (LBNL, July 2026, from S&P data). The H-26 template uses 10.50%.",
        "c24": "Federal income tax (FIT)",
        "c25": "State income tax (SIT)",
        "c26": "Annual sales",
        "c27": "must be between {p0} and {p1} {p2}",
        "c28": "{p0}: no number entered. {p1}.",
        "c29": "{p0}: {p1}; entered {p2}.",
        "c30": "Debt interest",
        "c31": "Equity return",
        "c32": "Income tax",
        "c33": "Revenue credits",
        "c34": "Accumulated depreciation cannot exceed gross plant.",
        "c35": "Rate base is negative. Accumulated depreciation plus ADIT is too large relative to gross plant.",
        "c36": "Revenue credits exceed all expenses and return. The revenue requirement cannot be negative.",
        "c37": "Example",
        "c38": "ROE +50 basis points",
        "c39": "10.50% ROE, H-26 template",
        "c40": "60% debt share",
        "c41": "Plant +$1 billion",
        "c42": "Revenue requirement",
        "c43": "Example: a vertically integrated utility. The numbers are illustrative; the rules are real.",
        "c44": "Capital structure and return",
        "c45": "Annual expenses",
        "c46": "Taxes and sales",
        "c47": "Calculation stopped. Correct the inputs below to restore the results.",
        "c48": "million \\$",
        "c49": "other",
        "c50": "Sales",
        "c51": "Inputs to correct",
        "c52": "Revenue requirement, item by item",
        "c53": " Return plus income tax accounts for {p0}% of the requirement.",
        "c54": "The requirement is {p0} million $, giving an average rate of {p1} cent/kWh, or {p2} $/MWh.{p3}",
        "c55": "The equity share is zero. Neither ROE nor income tax changes the result.",
        "c56": "A 50-basis-point ROE change means {p0} million $, or {p1} cent/kWh. ",
        "c57": "Customers pay {p0} $ for each 1 $ of equity return. The cost of debt does not change this tax amount. ",
        "c58": "Each additional $1 billion of rate base adds {p0} million $ in annual return and tax, before depreciation.",
        "c59": "Average rate by ROE, cent/kWh",
        "c60": "Including income tax",
        "c61": "Without the tax gross-up",
        "c62": "Revenue requirement components, million $",
        "c63": "Who regulates: states regulate distribution and, in vertically integrated states, generation; FERC regulates transmission. ",
        "c64": "The sum is the same; ROE and the test year differ. ROE is contested in an open proceeding.",
        "c65": "Published data: the components can be traced to FERC Form 1. The H-26 template draws transmission O&M from 321.112.b, ",
        "c66": "depreciation from 336.7.b&d and property tax from 263.10.i. ",
        "c67": "PJM publishes each transmission owner's completed formula-rate worksheets.",
        "c68": "Simplifications: preferred stock, construction work in progress (CWIP), and the H-26 p and TEP terms are omitted. ",
        "c69": "Balances are single values rather than the filing's 13-month averages. The rate here averages across all customer classes; class allocation is a separate calculation."
      },
      "tr": {
        "c0": "Kalem",
        "c1": "Getiri",
        "c2": "Amortisman",
        "c3": "Vergi",
        "c4": "Sorun",
        "c5": "milyon $",
        "c6": "Brüt tesis (gross plant)",
        "c7": "Birikmiş amortisman",
        "c8": "Brüt tesisi aşamaz.",
        "c9": "Ertelenmiş vergi. Müşterinin önden ödediği, maliyetsiz bir fon sayılır ve rate base'den düşülür.",
        "c10": "Malzeme ve yedek parça",
        "c11": "Ön ödemeler (prepayments)",
        "c12": "O&M, yakıt hariç",
        "c13": "Sekizde biri işletme sermayesi olarak rate base'e de girer.",
        "c14": "Yakıt",
        "c15": "Amortisman gideri",
        "c16": "Diğer vergiler",
        "c17": "Emlak, bordro ve benzeri, gelir vergisi dışındaki vergiler.",
        "c18": "Gelir kredileri (revenue credits)",
        "c19": "Kira gibi diğer gelirler. Gelir gereksiniminden düşülür.",
        "c20": "Borç payı",
        "c21": "Özkaynak payı kalan kısımdır: 100 eksi borç payı.",
        "c22": "Borç maliyeti",
        "c23": "2021-2025'te izin verilen ortalama ROE CAISO'da %10,2, PJM'de %9,5, NYISO ve ISO-NE'de %9,3 (LBNL, Temmuz 2026, S&P verisi). H-26 şablonunda %10,50.",
        "c24": "Federal gelir vergisi (FIT)",
        "c25": "Eyalet gelir vergisi (SIT)",
        "c26": "Yıllık satış",
        "c27": "{p0} ile {p1} {p2} arasında olmalı",
        "c28": "{p0}: sayı girilmedi. {p1}.",
        "c29": "{p0}: {p1}, girilen {p2}.",
        "c30": "Borç faizi",
        "c31": "Özkaynak getirisi",
        "c32": "Gelir vergisi",
        "c33": "Gelir kredileri",
        "c34": "Birikmiş amortisman brüt tesisi aşamaz.",
        "c35": "Rate base sıfırın altına düştü. Birikmiş amortisman ve ADIT birlikte brüt tesise göre çok yüksek.",
        "c36": "Gelir kredileri tüm giderleri ve getiriyi aşıyor. Gelir gereksinimi sıfırın altına inemez.",
        "c37": "Örnek",
        "c38": "ROE +50 baz puan",
        "c39": "ROE %10,50, H-26 şablonu",
        "c40": "Borç payı %60",
        "c41": "Tesis +1 milyar $",
        "c42": "Gelir gereksinimi",
        "c43": "Örnek: dikey entegre bir şirket. Sayılar temsilîdir, kurallar gerçek.",
        "c44": "Sermaye yapısı ve getiri",
        "c45": "Yıllık giderler",
        "c46": "Vergi ve satış",
        "c47": "Hesap durdu. Aşağıdaki girdileri düzeltince sonuçlar geri gelir.",
        "c48": "milyon \\$",
        "c49": "diğer",
        "c50": "Satış",
        "c51": "Düzeltilecek girdiler",
        "c52": "Gelir gereksinimi, kalem kalem",
        "c53": " Getiri artı gelir vergisinin gereksinimdeki payı: %{p0}.",
        "c54": "Gereksinim {p0} milyon $, ortalama fiyat {p1} cent/kWh, yani {p2} $/MWh.{p3}",
        "c55": "Özkaynak payı sıfır. ROE de gelir vergisi de sonucu etkilemiyor.",
        "c56": "ROE'de 50 baz puan {p0} milyon $ veya {p1} cent/kWh ediyor. ",
        "c57": "Müşteri 1 $ özkaynak getirisi için {p0} $ öder. Borç maliyeti bu vergi kalemini değiştirmez. ",
        "c58": "Rate base'e eklenen her 1 milyar $ ise yılda {p0} milyon $ getiri ve vergi ekler, amortisman hariç.",
        "c59": "ROE'ye göre ortalama fiyat, cent/kWh",
        "c60": "Gelir vergisi dahil",
        "c61": "Vergi eklenmeseydi",
        "c62": "Gelir gereksinimi kalemleri, milyon $",
        "c63": "Kim düzenler: dağıtımı ve dikey entegre eyaletlerde üretimi eyaletler, iletimi FERC düzenler. ",
        "c64": "Toplama aynıdır, ROE ve test yılı değişir. ROE açık davada tartışılır.",
        "c65": "Yayımlanmış veride: kalemler FERC Form 1'e kadar izlenir. H-26 şablonu iletim O&M'ini 321.112.b, ",
        "c66": "amortismanı 336.7.b&d, emlak vergisini 263.10.i satırlarından alır. ",
        "c67": "PJM her iletim sahibinin doldurulmuş formül tarifesi çalışma sayfalarını yayımlar.",
        "c68": "Basitleştirmeler: preferred stock, yapım halindeki tesis (CWIP) ve H-26'daki p ile TEP terimleri yok. ",
        "c69": "Bakiyeler dosyadaki 13 aylık ortalama yerine tek sayı. Burada fiyat tüm sınıfların ortalamasıdır, sınıflara dağıtım ayrı bir hesap."
      }
    },
    // END LANGUAGE COPY
    id: 'gelir-hesabi',
    title: 'Gelir gereksinimi',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num } = api.format;
      const number = (key) => api.number(key, LIMITS[key]);

      api.example(api.t('c43'));
      api.presets(PRESETS);

      api.group(api.t('c44'));
      api.slider('ke', LIMITS.ke);
      api.slider('wd', LIMITS.wd);
      number('kd');

      api.group('Rate base');
      number('gross');
      number('accDep');
      number('adit');
      number('materials');
      number('prepay');

      api.group(api.t('c45'));
      number('om');
      number('fuel');
      number('dep');
      number('otherTax');
      number('credits');

      api.group(api.t('c46'));
      number('fit');
      number('sit');
      number('sales');

      api.text((v, r) => (r.ok ? '' : api.t('c47')));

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
            caption: api.t('c51'),
            columns: [api.t('c4')],
            rows: r.problems.map((problem) => [problem]),
          };
        }
        const cents = (value) => num((value / v.sales) * 100, 3);
        return {
          caption: api.t('c52'),
          columns: [api.t('c0'), MONEY, 'cent/kWh'],
          rows: [
            ...r.items.map((item) => [item.label, num(item.value, 1), cents(item.value)]),
            { total: true, cells: [api.t('c42'), num(r.rr, 1), num(r.price, 3)] },
          ],
        };
      });

      api.text((v, r) => {
        if (!r.ok) return '';
        const share = r.rr > 0 ? api.t('c53', { p0: num(((r.ret + r.tax) / r.rr) * 100, 1) }) : '';
        return api.t('c54', { p0: num(r.rr, 1), p1: num(r.price, 3), p2: num(r.priceMwh, 2), p3: share });
      });

      api.text((v, r) => {
        if (!r.ok) return '';
        if (r.we === 0) return api.t('c55');
        return api.t('c56', { p0: num(r.roe50, 1), p1: num(r.roe50Cent, 3) })
          + api.t('c57', { p0: num(r.grossUp, 2) })
          + api.t('c58', { p0: num(r.preTaxWacc * 1000, 1) });
      });

      api.chart((v, r) => {
        if (!r.ok) return null;
        const points = sweep(v).map((roe) => [roe, calculate({ ...v, ke: roe })]);
        return {
          type: 'line',
          title: api.t('c59'),
          x: { label: 'ROE, %', format: (roe) => num(roe, roe % 1 === 0 ? 0 : 2) },
          y: { format: (value) => `${num(value, 3)} cent/kWh`, tick: (value) => num(value, 2) },
          series: [
            { name: api.t('c60'), points: points.map(([roe, one]) => [roe, one.price]) },
            { name: api.t('c61'), points: points.map(([roe, one]) => [roe, one.price - one.taxCents]) },
          ],
          marker: v.ke,
        };
      });

      api.chart((v, r) => (r.ok
        ? {
          type: 'bar',
          title: api.t('c62'),
          items: r.items,
          format: (value) => num(value, 1),
        }
        : null));

      api.note(api.t('c63')
        + api.t('c64'));

      api.note(api.t('c65')
        + api.t('c66')
        + api.t('c67'));

      api.note(api.t('c68')
        + api.t('c69'));
    },
  });
})();
