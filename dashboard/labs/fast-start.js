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
  // The three agree at one hour. Rounding and the cap are each rule's own.
  const RULES = {
    pjm: { name: 'PJM', hours: ceilToTwelfth, noLoadOverRun: false, cap: Infinity },
    isone: { name: 'ISO-NE', hours: (mrt) => Math.max(mrt, 0.25), noLoadOverRun: false, cap: 2000 },
    spp: { name: 'SPP', hours: ceilToTwelfth, noLoadOverRun: true, cap: Infinity },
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
    id: 'fast-start',
    title: 'Fast-start: fiyat mı uplift mi',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num } = api.format;
      const usd = (value) => num(value, Math.abs(value - Math.round(value)) < 0.005 ? 0 : 2);
      const price = (value) => num(value, 2);
      const field = (key, extra) => ({ ...LIMITS[key], ...extra });

      api.example('Örnek: 220 MW yük, ucuz A ünitesi ve blok yüklenen fast-start F ünitesi. Sayılar temsilîdir.');
      api.presets(PRESETS);

      api.group('Yük');
      api.slider('D', field('D', {
        label: 'Yük',
        step: 1,
        max: (v) => Math.min(LIMITS.D.max, Math.max(1, v.pmaxA + v.ecoMax)),
        help: 'İki ünitenin toplam kapasitesini geçemez.',
      }));

      api.group('A ünitesi, çevrimiçi');
      api.number('cA', field('cA', { step: 1, decimals: 2 }));
      api.number('pmaxA', field('pmaxA', { step: 1 }));

      api.group('F ünitesi, fast-start');
      api.number('cF', field('cF', { step: 1, decimals: 2 }));
      api.number('ecoMin', field('ecoMin', {
        step: 1,
        help: 'Çalışırsa dispatch run\'da bu MW altına inemez.',
      }));
      api.number('ecoMax', field('ecoMax', { step: 1 }));
      api.number('nl', field('nl', { step: 10 }));
      api.slider('su', field('su', { step: 50, max: (v) => Math.max(10000, v.su) }));
      api.number('mrt', field('mrt', {
        step: 0.25,
        decimals: 4,
        help: 'Bütün dolar kalemleri bu süre için hesaplanır. PJM süreyi 5 dakikaya yukarı yuvarlar, SPP bir aralığa yuvarlar (burada 5 dakika), ISO-NE en az 15 dakika alır.',
      }));

      api.group('Bileşik teklif kuralı');
      api.choice('rule', {
        label: 'Kural',
        options: [
          { value: 'pjm', label: 'PJM' },
          { value: 'isone', label: 'ISO-NE, tavan 2.000 $/MWh' },
          { value: 'spp', label: 'SPP' },
        ],
        help: 'Süre 1 saat iken üçü aynı sonucu verir. SPP no-load\'u da süreye böler.',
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
          caption: `Aynı dağıtım, iki fiyatlama. ${num(r.hours, r.hours === 1 ? 0 : 2)} saatlik pencere, $`,
          columns: ['Kalem', 'Dispatch fiyatı', 'Pricing fiyatı'],
          rows: [
            ['Fiyat, $/MWh', price(d.lmp), price(p.lmp)],
            ['Yükün enerji ödemesi', usd(d.loadPays), usd(p.loadPays)],
            ['F make-whole', usd(d.makeWhole), usd(p.makeWhole)],
            ['A kayıp fırsat, LOC', usd(d.loc), usd(p.loc)],
            { total: true, cells: ['Toplam uplift', usd(d.uplift), usd(p.uplift)] },
            ['Enerji ve uplift toplamı', usd(d.total), usd(p.total)],
            ['A kârı', usd(d.aProfit), usd(p.aProfit)],
            ['F kârı', usd(d.fProfit), usd(p.fProfit)],
          ],
        };
      });

      api.text((v, r) => {
        if (!r.committed) {
          return `F bu yükte başlatılmıyor, çünkü A ${num(v.D, 0)} MW yükü daha ucuza karşılıyor. `
            + 'İki run aynı fiyatı verir ve uplift doğmaz.';
        }
        const d = r.atDispatch;
        const p = r.atPricing;
        if (d.lmp === p.lmp) return `Pricing run fiyatı değiştirmiyor, LMP ${price(p.lmp)} $/MWh kalıyor.`;
        const upliftMove = r.upliftChange <= 0
          ? `uplift ${usd(-r.upliftChange)} $ düşüyor`
          : `uplift ${usd(r.upliftChange)} $ artıyor`;
        const gains = [
          [`A'nın kârı`, r.aProfitChange],
          [`F'nin kârı`, r.fProfitChange],
        ].filter(([, change]) => change >= 0.005).map(([name, change]) => `${name} ${usd(change)} $`);
        const split = gains.length
          ? `Enerji ve uplift toplamı ${usd(r.totalChange)} $ artıyor. Artış kâra gidiyor: ${gains.join(', ')}.`
          : 'Enerji ve uplift toplamı değişmiyor, yükün fazladan ödediği para uplift\'teki düşüşe eşit.';
        return `Pricing run LMP'yi ${price(d.lmp)} $/MWh değerinden ${price(p.lmp)} $/MWh değerine taşıyor. `
          + `Dağıtım aynı kalıyor, ${upliftMove}, yükün enerji ödemesi ${usd(r.billChange)} $ artıyor. ${split}`;
      });

      api.text((v, r) => (r.capped
        ? `Bileşik teklif ${price(r.uncapped)} $/MWh çıkıyor, ISO-NE kuralı bunu 2.000 $/MWh ile sınırlıyor. Kalan maliyet make-whole'a kalır.`
        : ''));

      api.text((v) => (v.mrt > 1
        ? 'Minimum çalışma 1 saati geçince uygunluk markete göre değişir: MISO ve NYISO bu üniteyi fast-start saymaz, PJM ancak minimum duruş süresi en çok 1 saatse sayar.'
        : ''));

      api.chart((v) => {
        const points = loadGrid(v);
        const runs = points.map((q) => compute({ ...v, D: q }));
        return {
          type: 'line',
          title: 'Yüke göre LMP, $/MWh',
          x: { label: 'Yük, MW', format: (q) => num(q, 0) },
          y: { format: price },
          series: [
            { name: 'Dispatch fiyatı', points: points.map((q, i) => [q, runs[i].dispatch.lmp]) },
            { name: 'Pricing fiyatı', points: points.map((q, i) => [q, runs[i].pricing.lmp]) },
          ],
          marker: v.D,
        };
      });

      api.chart((v) => {
        const points = loadGrid(v);
        const runs = points.map((q) => compute({ ...v, D: q }));
        return {
          type: 'line',
          title: 'Yüke göre toplam uplift, $',
          x: { label: 'Yük, MW', format: (q) => num(q, 0) },
          y: { format: usd },
          series: [
            { name: 'Dispatch fiyatı', points: points.map((q, i) => [q, runs[i].atDispatch.uplift]) },
            { name: 'Pricing fiyatı', points: points.map((q, i) => [q, runs[i].atPricing.uplift]) },
          ],
          marker: v.D,
        };
      });

      api.note('Model PJM mantığını izler: dispatch run\'da başlatılmayan ünite pricing run\'a da girmez. MISO ve NYISO bazı durumlarda çevrimdışı üniteleri de fiyata katar.');
      api.note('A\'ya ödenen kalem PJM\'de Dispatch Differential LOC adını taşır. Toplam satırı uplift\'in tamamını yüke yazar. Gerçekte PJM bunu real-time yüke ve ihracata yansıtır, dağıtım markete göre değişir.');
      api.note('Kaynak: PJM Manual 11 Rev. 137 §2.1 ve §2.7.1 (yürürlük 2026-07-28), PJM Manual 28 §5.2.9, ISO-NE Market Rule 1 III.2.4 (yürürlük 2026-11-01), SPP Marketplace Protocols §3.1.1.');
    },
  });
})();
