// Fast-start pricing: one dispatch, two prices, and who ends up paying for the start.
// Formulas and numbers, in the research notes folder:
//   10-calc-clearing-lmp.md, Calculation 10 (example E07).
//   11-calc-settlement-uplift.md, Calculation 4.2.
//   17-verification-calc-a.md, G8: the composite offer is not one formula.
(function () {
  'use strict';

  const LIMITS = {
    D: { label: 'Yük', unit: 'MW', min: 0, max: 5000 },
    cA: { label: 'A teklifi', unit: '$/MWh', min: 0, max: 2000 },
    pmaxA: { label: 'A kapasitesi', unit: 'MW', min: 0, max: 5000 },
    cF: { label: 'F teklifi', unit: '$/MWh', min: 0, max: 2000 },
    ecoMin: { label: 'F EcoMin', unit: 'MW', min: 0, max: 5000 },
    ecoMax: { label: 'F EcoMax', unit: 'MW', min: 1, max: 5000 },
    nl: { label: 'No-load maliyeti', unit: '$/h', min: 0, max: 100000 },
    su: { label: 'Start-up maliyeti', unit: '$', min: 0, max: 1000000 },
    mrt: { label: 'Minimum çalışma süresi', unit: 'saat', min: 0.05, max: 8 },
  };

  const ceilToTwelfth = (hours) => Math.ceil(hours * 12 - 1e-9) / 12;

  // G8: PJM and ISO-NE spread no-load over EcoMax, SPP over EcoMax × run time.
  // The three agree at one hour. Rounding is each rule's own.
  // All three stop the adjusted offer at $2,000/MWh: PJM Operating Agreement Schedule 1 §2.4(e),
  // ISO-NE Market Rule 1 III.2.4, SPP Protocols 121 §3.1.1 with §8.2.2.3(12). The lab takes the
  // costs behind an offer above $1,000/MWh as verified.
  const RULES = {
    pjm: { name: 'PJM', hours: ceilToTwelfth, noLoadOverRun: false, cap: 2000 },
    isone: { name: 'ISO-NE', hours: (mrt) => Math.max(mrt, 0.25), noLoadOverRun: false, cap: 2000 },
    spp: { name: 'SPP', hours: ceilToTwelfth, noLoadOverRun: true, cap: 2000 },
  };

  function check(inputs) {
    for (const [key, limit] of Object.entries(LIMITS)) {
      const value = inputs[key];
      if (!Number.isFinite(value) || value < limit.min || value > limit.max) {
        throw new Error(`${limit.label} ${limit.min} ile ${limit.max} ${limit.unit} arasında olmalı.`);
      }
    }
    if (inputs.ecoMin > inputs.ecoMax) {
      throw new Error('F EcoMin, F EcoMax değerini geçemez.');
    }
    if (inputs.D > inputs.pmaxA + inputs.ecoMax) {
      throw new Error(`Yük, iki ünitenin toplam kapasitesi olan ${inputs.pmaxA + inputs.ecoMax} MW değerini geçemez.`);
    }
    if (inputs.D > inputs.pmaxA && inputs.D < inputs.ecoMin) {
      throw new Error('Bu yük için A yetmiyor, F ise EcoMin altına inemiyor. Karşılanabilir bir dağıtım yok.');
    }
  }

  // The commitment problem of note 10: F starts only when it must, or when that is cheaper.
  function dispatchRun(i, committed) {
    if (!committed) return { pA: i.D, pF: 0, lmp: i.cA, marginal: 'A' };
    if (i.cA <= i.cF) {
      const pF = Math.max(i.ecoMin, i.D - i.pmaxA);
      const atEcoMin = pF === i.ecoMin && i.pmaxA > 0;
      return { pA: i.D - pF, pF, lmp: atEcoMin ? i.cA : i.cF, marginal: atEcoMin ? 'A' : 'F' };
    }
    const pF = Math.min(i.ecoMax, i.D);
    const pA = i.D - pF;
    return { pA, pF, lmp: pA > 0 ? i.cA : i.cF, marginal: pA > 0 ? 'A' : 'F' };
  }

  // EcoMin is relaxed to zero and F offers the composite. These MW set the price only.
  function pricingRun(i, committed, composite) {
    if (!committed) return { pA: i.D, pF: 0, lmp: i.cA, marginal: 'A' };
    if (composite > i.cA) {
      const pA = Math.min(i.D, i.pmaxA);
      const pF = i.D - pA;
      return { pA, pF, lmp: pF > 0 ? composite : i.cA, marginal: pF > 0 ? 'F' : 'A' };
    }
    const pF = Math.min(i.D, i.ecoMax);
    const pA = i.D - pF;
    return { pA, pF, lmp: pA > 0 ? i.cA : composite, marginal: pA > 0 ? 'A' : 'F' };
  }

  // Every dollar line covers the window of `hours`, always at the dispatched MW.
  function settle(i, dispatch, fCost, hours, lmp) {
    const loadPays = i.D * lmp * hours;
    const fRevenue = dispatch.pF * lmp * hours;
    const makeWhole = Math.max(fCost - fRevenue, 0);
    const aWants = lmp > i.cA ? i.pmaxA : 0;
    const loc = Math.max((aWants - dispatch.pA) * (lmp - i.cA), 0) * hours;
    const uplift = makeWhole + loc;
    return {
      lmp,
      loadPays,
      fRevenue,
      makeWhole,
      aWants,
      loc,
      uplift,
      total: loadPays + uplift,
      aProfit: dispatch.pA * (lmp - i.cA) * hours + loc,
      fProfit: fRevenue - fCost + makeWhole,
    };
  }

  function compute(inputs) {
    check(inputs);
    const ruleId = inputs.rule === undefined ? 'pjm' : inputs.rule;
    const rule = RULES[ruleId];
    if (!rule) throw new Error('Bilinmeyen kural seçildi.');

    const hours = rule.hours(inputs.mrt);
    const startupAdder = inputs.su / (inputs.ecoMax * hours);
    const noLoadAdder = inputs.nl / (inputs.ecoMax * (rule.noLoadOverRun ? hours : 1));
    const uncapped = inputs.cF + startupAdder + noLoadAdder;
    const composite = Math.min(uncapped, rule.cap);

    const canStayOff = inputs.D <= inputs.pmaxA;
    const canRun = inputs.D >= inputs.ecoMin;
    const on = dispatchRun(inputs, canRun);
    const runCost = inputs.su + inputs.nl * hours + (inputs.cA * on.pA + inputs.cF * on.pF) * hours;
    const committed = canRun && (!canStayOff || runCost < inputs.cA * inputs.D * hours);

    const dispatch = dispatchRun(inputs, committed);
    const pricing = pricingRun(inputs, committed, composite);
    const fCost = committed
      ? inputs.su + inputs.nl * hours + inputs.cF * dispatch.pF * hours
      : 0;
    const atDispatch = settle(inputs, dispatch, fCost, hours, dispatch.lmp);
    const atPricing = settle(inputs, dispatch, fCost, hours, pricing.lmp);
    const productionCost = fCost + inputs.cA * dispatch.pA * hours;

    return {
      rule: ruleId,
      ruleName: rule.name,
      noLoadOverRun: rule.noLoadOverRun,
      hours,
      startupAdder,
      noLoadAdder,
      uncapped,
      composite,
      capped: uncapped > rule.cap,
      committed,
      dispatch,
      pricing,
      fCost,
      productionCost,
      atDispatch,
      atPricing,
      upliftChange: atPricing.uplift - atDispatch.uplift,
      billChange: atPricing.loadPays - atDispatch.loadPays,
      totalChange: atPricing.total - atDispatch.total,
      aProfitChange: atPricing.aProfit - atDispatch.aProfit,
      fProfitChange: atPricing.fProfit - atDispatch.fProfit,
    };
  }

  const DEFAULTS = {
    D: 220,
    cA: 30,
    pmaxA: 200,
    cF: 50,
    ecoMin: 50,
    ecoMax: 100,
    nl: 500,
    su: 1000,
    mrt: 1,
    rule: 'pjm',
  };

  const PRESETS = [
    { label: 'Örnek, 220 MW', values: DEFAULTS },
    { label: 'İki ünite tam yükte', values: { ...DEFAULTS, D: 300 } },
    { label: 'F gerekmiyor', values: { ...DEFAULTS, D: 190 } },
    { label: 'ISO-NE, 15 dakika', values: { ...DEFAULTS, mrt: 0.25, rule: 'isone' } },
    { label: 'SPP, yarım saat', values: { ...DEFAULTS, mrt: 0.5, rule: 'spp' } },
    { label: 'ISO-NE tavanı', values: { ...DEFAULTS, su: 250000, rule: 'isone' } },
  ];

  const feasible = (v, q) => q <= LIMITS.D.max
    && q <= v.pmaxA + v.ecoMax
    && (q <= v.pmaxA || q >= v.ecoMin);

  // A fine grid plus both sides of each jump, so a step stays a step on the chart.
  function loadGrid(v) {
    const top = v.pmaxA + v.ecoMax;
    const gap = top / 4000;
    const steps = 60;
    const points = [v.D];
    for (let i = 0; i <= steps; i += 1) points.push((top * i) / steps);
    for (const edge of [v.pmaxA, v.pmaxA + v.ecoMin]) points.push(edge, edge + gap);
    return [...new Set(points)]
      .filter((q) => q >= 0 && feasible(v, q))
      .sort((a, b) => a - b);
  }

  KB.registerLab({
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Load",
        "c1": "hours",
        "c2": "Item",
        "c3": "Rule",
        "c4": "A offer",
        "c5": "A capacity",
        "c6": "F offer",
        "c7": "No-load cost",
        "c8": "Start-up cost",
        "c9": "Minimum run time",
        "c10": "{p0} must be between {p1} and {p2} {p3}.",
        "c11": "F EcoMin cannot exceed F EcoMax.",
        "c12": "Load cannot exceed the two units' combined capacity of {p0} MW.",
        "c13": "A cannot serve this load alone, and F cannot run below EcoMin. No feasible dispatch exists.",
        "c14": "Unknown rule selected.",
        "c15": "Example, 220 MW",
        "c16": "Both units at full output",
        "c17": "F is not needed",
        "c18": "ISO-NE, 15 minutes",
        "c19": "SPP, half an hour",
        "c20": "ISO-NE price cap",
        "c21": "Fast-start: price or uplift?",
        "c22": "Example: 220 MW of load, a low-cost unit A and a block-loaded fast-start unit F. The figures are illustrative.",
        "c23": "Cannot exceed the two units' combined capacity.",
        "c24": "Unit A, online",
        "c25": "Unit F, fast-start",
        "c26": "When running, it cannot fall below this output in the dispatch run.",
        "c27": "All dollar amounts cover this period. PJM rounds the run time up to five minutes; SPP rounds it to one interval (five minutes here); ISO-NE uses at least 15 minutes.",
        "c28": "Composite offer rule",
        "c29": "ISO-NE",
        "c30": "All three rules agree for a one-hour run time. SPP also divides no-load cost by the run time. Each rule caps the composite at $2,000/MWh; costs above $1,000/MWh are taken as verified.",
        "c31": "Make-whole, dispatch price",
        "c32": "Make-whole, pricing price",
        "c33": "Load payment",
        "c34": "Same dispatch, two pricing methods. {p0}-hour window, $",
        "c35": "Dispatch price",
        "c36": "Pricing price",
        "c37": "Price, $/MWh",
        "c38": "Load energy payment",
        "c39": "A lost opportunity cost, LOC",
        "c40": "Total uplift",
        "c41": "Energy plus uplift",
        "c42": "A profit",
        "c43": "F profit",
        "c44": "F does not start at this load because A serves {p0} MW at lower cost. ",
        "c45": "Both runs yield the same price and no uplift.",
        "c46": "The pricing run leaves LMP unchanged at {p0} $/MWh.",
        "c47": "uplift falls by {p0} $",
        "c48": "uplift rises by {p0} $",
        "c49": "A profit",
        "c50": "F profit",
        "c51": "Energy plus uplift rises by {p0} $. The increase becomes profit: {p1}.",
        "c52": "Energy plus uplift is unchanged: the additional load payment equals the reduction in uplift.",
        "c53": "The pricing run moves LMP from {p0} $/MWh to {p1} $/MWh. ",
        "c54": "Dispatch is unchanged, {p0}, and the load energy payment rises by {p1} $. {p2}",
        "c55": "The composite offer is {p0} $/MWh, capped at $2,000/MWh under the {p1} rule. The remaining cost is covered by make-whole payments.",
        "c56": "Eligibility changes across markets when minimum run time exceeds one hour: MISO and NYISO exclude this unit from fast-start pricing; PJM includes it only if its minimum down time is at most one hour.",
        "c57": "LMP by load, $/MWh",
        "c58": "Load, MW",
        "c59": "Total uplift by load, $",
        "c60": "The model follows PJM logic: a unit that does not start in the dispatch run also stays out of the pricing run. MISO and NYISO sometimes include offline units in price formation.",
        "c61": "PJM calls the payment to A Dispatch Differential LOC. The total row assigns all uplift to load. PJM actually allocates it to real-time load and exports; allocation differs by market.",
        "c62": "Sources: PJM Manual 11 Rev. 138 §§2.1, 2.7.1 and 2.7.5 (effective 2026-12-01), PJM Operating Agreement Schedule 1 §2.4(e), PJM Manual 28 §5.2.9, ISO-NE Market Rule 1 III.2.4 (effective 2026-11-01), SPP Marketplace Protocols 121 §§3.1.1 and 8.2.2.3(12).",
        "c63": "c^{comp}"
      },
      "tr": {
        "c0": "Yük",
        "c1": "saat",
        "c2": "Kalem",
        "c3": "Kural",
        "c4": "A teklifi",
        "c5": "A kapasitesi",
        "c6": "F teklifi",
        "c7": "No-load maliyeti",
        "c8": "Start-up maliyeti",
        "c9": "Minimum çalışma süresi",
        "c10": "{p0} {p1} ile {p2} {p3} arasında olmalı.",
        "c11": "F EcoMin, F EcoMax değerini geçemez.",
        "c12": "Yük, iki ünitenin toplam kapasitesi olan {p0} MW değerini geçemez.",
        "c13": "Bu yük için A yetmiyor, F ise EcoMin altına inemiyor. Karşılanabilir bir dağıtım yok.",
        "c14": "Bilinmeyen kural seçildi.",
        "c15": "Örnek, 220 MW",
        "c16": "İki ünite tam yükte",
        "c17": "F gerekmiyor",
        "c18": "ISO-NE, 15 dakika",
        "c19": "SPP, yarım saat",
        "c20": "ISO-NE tavanı",
        "c21": "Fast-start: fiyat mı uplift mi",
        "c22": "Örnek: 220 MW yük, ucuz A ünitesi ve blok yüklenen fast-start F ünitesi. Sayılar temsilîdir.",
        "c23": "İki ünitenin toplam kapasitesini geçemez.",
        "c24": "A ünitesi, çevrimiçi",
        "c25": "F ünitesi, fast-start",
        "c26": "Çalışırsa dispatch run'da bu MW altına inemez.",
        "c27": "Bütün dolar kalemleri bu süre için hesaplanır. PJM süreyi 5 dakikaya yukarı yuvarlar, SPP bir aralığa yuvarlar (burada 5 dakika), ISO-NE en az 15 dakika alır.",
        "c28": "Bileşik teklif kuralı",
        "c29": "ISO-NE",
        "c30": "Süre 1 saat iken üçü aynı sonucu verir. SPP no-load'u da süreye böler. Üç kural da bileşik teklifi 2.000 $/MWh ile sınırlar; 1.000 $/MWh üstü maliyet doğrulanmış sayılır.",
        "c31": "Make-whole, dispatch fiyatı",
        "c32": "Make-whole, pricing fiyatı",
        "c33": "Yük öder",
        "c34": "Aynı dağıtım, iki fiyatlama. {p0} saatlik pencere, $",
        "c35": "Dispatch fiyatı",
        "c36": "Pricing fiyatı",
        "c37": "Fiyat, $/MWh",
        "c38": "Yükün enerji ödemesi",
        "c39": "A kayıp fırsat, LOC",
        "c40": "Toplam uplift",
        "c41": "Enerji ve uplift toplamı",
        "c42": "A kârı",
        "c43": "F kârı",
        "c44": "F bu yükte başlatılmıyor, çünkü A {p0} MW yükü daha ucuza karşılıyor. ",
        "c45": "İki run aynı fiyatı verir ve uplift doğmaz.",
        "c46": "Pricing run fiyatı değiştirmiyor, LMP {p0} $/MWh kalıyor.",
        "c47": "uplift {p0} $ düşüyor",
        "c48": "uplift {p0} $ artıyor",
        "c49": "A'nın kârı",
        "c50": "F'nin kârı",
        "c51": "Enerji ve uplift toplamı {p0} $ artıyor. Artış kâra gidiyor: {p1}.",
        "c52": "Enerji ve uplift toplamı değişmiyor, yükün fazladan ödediği para uplift'teki düşüşe eşit.",
        "c53": "Pricing run LMP'yi {p0} $/MWh değerinden {p1} $/MWh değerine taşıyor. ",
        "c54": "Dağıtım aynı kalıyor, {p0}, yükün enerji ödemesi {p1} $ artıyor. {p2}",
        "c55": "Bileşik teklif {p0} $/MWh çıkıyor, {p1} kuralı bunu 2.000 $/MWh ile sınırlıyor. Kalan maliyet make-whole'a kalır.",
        "c56": "Minimum çalışma 1 saati geçince uygunluk markete göre değişir: MISO ve NYISO bu üniteyi fast-start saymaz, PJM ancak minimum duruş süresi en çok 1 saatse sayar.",
        "c57": "Yüke göre LMP, $/MWh",
        "c58": "Yük, MW",
        "c59": "Yüke göre toplam uplift, $",
        "c60": "Model PJM mantığını izler: dispatch run'da başlatılmayan ünite pricing run'a da girmez. MISO ve NYISO bazı durumlarda çevrimdışı üniteleri de fiyata katar.",
        "c61": "A'ya ödenen kalem PJM'de Dispatch Differential LOC adını taşır. Toplam satırı uplift'in tamamını yüke yazar. Gerçekte PJM bunu real-time yüke ve ihracata yansıtır, dağıtım markete göre değişir.",
        "c62": "Kaynak: PJM Manual 11 Rev. 138 §2.1, §2.7.1 ve §2.7.5 (yürürlük 2026-12-01), PJM Operating Agreement Schedule 1 §2.4(e), PJM Manual 28 §5.2.9, ISO-NE Market Rule 1 III.2.4 (yürürlük 2026-11-01), SPP Marketplace Protocols 121 §3.1.1 ve §8.2.2.3(12).",
        "c63": "c^{komp}"
      }
    },
    // END LANGUAGE COPY
    id: 'fast-start',
    title: 'Fast-start: fiyat mı uplift mi',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num } = api.format;
      const usd = (value) => num(value, Math.abs(value - Math.round(value)) < 0.005 ? 0 : 2);
      const price = (value) => num(value, 2);
      const field = (key, extra) => ({ ...LIMITS[key], ...extra });

      api.example(api.t('c22'));
      api.presets(PRESETS);

      api.group(api.t('c0'));
      api.slider('D', field('D', {
        label: api.t('c0'),
        step: 1,
        max: (v) => Math.min(LIMITS.D.max, Math.max(1, v.pmaxA + v.ecoMax)),
        help: api.t('c23'),
      }));

      api.group(api.t('c24'));
      api.number('cA', field('cA', { step: 1, decimals: 2 }));
      api.number('pmaxA', field('pmaxA', { step: 1 }));

      api.group(api.t('c25'));
      api.number('cF', field('cF', { step: 1, decimals: 2 }));
      api.number('ecoMin', field('ecoMin', {
        step: 1,
        help: api.t('c26'),
      }));
      api.number('ecoMax', field('ecoMax', { step: 1 }));
      api.number('nl', field('nl', { step: 10 }));
      api.slider('su', field('su', { step: 50, max: (v) => Math.max(10000, v.su) }));
      api.number('mrt', field('mrt', {
        step: 0.25,
        decimals: 4,
        help: api.t('c27'),
      }));

      api.group(api.t('c28'));
      api.choice('rule', {
        label: api.t('c3'),
        options: [
          { value: 'pjm', label: 'PJM' },
          { value: 'isone', label: api.t('c29') },
          { value: 'spp', label: 'SPP' },
        ],
        help: api.t('c30'),
      });

      api.formula((v, r, tex) => {
        const d = r.dispatch;
        const p = r.pricing;
        const run = tex(r.hours, Number.isInteger(r.hours * 100) ? undefined : 4);
        const noLoadBottom = r.noLoadOverRun ? `${tex(v.ecoMax)} \\times ${run}` : tex(v.ecoMax);
        const sum = String.raw`${tex(v.cF)} + \frac{${tex(v.su)}}{${tex(v.ecoMax)} \times ${run}} + \frac{${tex(v.nl)}}{${noLoadBottom}}`;
        const lines = [
          r.capped
            ? String.raw`c^{komp} = \min\Bigl(${sum},\ 2000\Bigr) = ${tex(r.composite)}\ \text{\$/MWh}`
            : String.raw`c^{komp} = ${sum} = ${tex(r.composite)}\ \text{\$/MWh}`,
          String.raw`\text{Dispatch: } p_A = ${tex(d.pA)},\ p_F = ${tex(d.pF)},\ \text{LMP} = c_${d.marginal} = ${tex(d.lmp)}`,
          String.raw`\text{Pricing: } p_A = ${tex(p.pA)},\ p_F = ${tex(p.pF)},\ \text{LMP} = ${tex(p.lmp)}`,
        ];
        if (r.committed) {
          lines.push(
            String.raw`C_F = SU + NL\,T + c_F\,p_F\,T = ${tex(v.su)} + ${tex(v.nl)} \times ${run} + ${tex(v.cF)} \times ${tex(d.pF)} \times ${run} = ${tex(r.fCost)}\ \text{\$}`,
            String.raw`\text{Make-whole, dispatch fiyatı} = \max(${tex(r.fCost)} - ${tex(d.pF)} \times ${tex(d.lmp)} \times ${run},\ 0) = ${tex(r.atDispatch.makeWhole)}\ \text{\$}`,
            String.raw`\text{Make-whole, pricing fiyatı} = \max(${tex(r.fCost)} - ${tex(d.pF)} \times ${tex(p.lmp)} \times ${run},\ 0) = ${tex(r.atPricing.makeWhole)}\ \text{\$}`,
            String.raw`\text{LOC} = (${tex(r.atPricing.aWants)} - ${tex(d.pA)}) \times (${tex(p.lmp)} - ${tex(v.cA)}) \times ${run} = ${tex(r.atPricing.loc)}\ \text{\$}`,
            String.raw`\text{Uplift} = ${tex(r.atPricing.makeWhole)} + ${tex(r.atPricing.loc)} = ${tex(r.atPricing.uplift)}\ \text{\$}`,
          );
        }
        lines.push(String.raw`\text{Yük öder} = D\,\text{LMP}\,T = ${tex(v.D)} \times ${tex(p.lmp)} \times ${run} = ${tex(r.atPricing.loadPays)}\ \text{\$}`);
        return lines;
      });

      api.table((v, r) => {
        const d = r.atDispatch;
        const p = r.atPricing;
        return {
          caption: api.t('c34', { p0: num(r.hours, r.hours === 1 ? 0 : 2) }),
          columns: [api.t('c2'), api.t('c35'), api.t('c36')],
          rows: [
            [api.t('c37'), price(d.lmp), price(p.lmp)],
            [api.t('c38'), usd(d.loadPays), usd(p.loadPays)],
            ['F make-whole', usd(d.makeWhole), usd(p.makeWhole)],
            [api.t('c39'), usd(d.loc), usd(p.loc)],
            { total: true, cells: [api.t('c40'), usd(d.uplift), usd(p.uplift)] },
            [api.t('c41'), usd(d.total), usd(p.total)],
            [api.t('c42'), usd(d.aProfit), usd(p.aProfit)],
            [api.t('c43'), usd(d.fProfit), usd(p.fProfit)],
          ],
        };
      });

      api.text((v, r) => {
        if (!r.committed) {
          return api.t('c44', { p0: num(v.D, 0) })
            + api.t('c45');
        }
        const d = r.atDispatch;
        const p = r.atPricing;
        if (d.lmp === p.lmp) return api.t('c46', { p0: price(p.lmp) });
        const upliftMove = r.upliftChange <= 0
          ? api.t('c47', { p0: usd(-r.upliftChange) })
          : api.t('c48', { p0: usd(r.upliftChange) });
        const gains = [
          [api.t('c49', {  }), r.aProfitChange],
          [api.t('c50', {  }), r.fProfitChange],
        ].filter(([, change]) => change >= 0.005).map(([name, change]) => `${name} ${usd(change)} $`);
        const split = gains.length
          ? api.t('c51', { p0: usd(r.totalChange), p1: gains.join(', ') })
          : api.t('c52');
        return api.t('c53', { p0: price(d.lmp), p1: price(p.lmp) })
          + api.t('c54', { p0: upliftMove, p1: usd(r.billChange), p2: split });
      });

      api.text((v, r) => (r.capped
        ? api.t('c55', { p0: price(r.uncapped), p1: r.ruleName })
        : ''));

      api.text((v) => (v.mrt > 1
        ? api.t('c56')
        : ''));

      api.chart((v) => {
        const points = loadGrid(v);
        const runs = points.map((q) => compute({ ...v, D: q }));
        return {
          type: 'line',
          title: api.t('c57'),
          x: { label: api.t('c58'), format: (q) => num(q, 0) },
          y: { format: price },
          series: [
            { name: api.t('c35'), points: points.map((q, i) => [q, runs[i].dispatch.lmp]) },
            { name: api.t('c36'), points: points.map((q, i) => [q, runs[i].pricing.lmp]) },
          ],
          marker: v.D,
        };
      });

      api.chart((v) => {
        const points = loadGrid(v);
        const runs = points.map((q) => compute({ ...v, D: q }));
        return {
          type: 'line',
          title: api.t('c59'),
          x: { label: api.t('c58'), format: (q) => num(q, 0) },
          y: { format: usd },
          series: [
            { name: api.t('c35'), points: points.map((q, i) => [q, runs[i].atDispatch.uplift]) },
            { name: api.t('c36'), points: points.map((q, i) => [q, runs[i].atPricing.uplift]) },
          ],
          marker: v.D,
        };
      });

      api.note(api.t('c60'));
      api.note(api.t('c61'));
      api.note(api.t('c62'));
    },
  });
})();
