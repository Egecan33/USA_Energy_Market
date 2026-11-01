// 4CP, 12CP and 1CP bills for one customer, and what a summer curtailment is worth under each.
// Formulas and numbers: research note 15-calc-utility-retail-policy.md, Calculation 6.
// Corrections: research note 18-verification-calc-b.md, C5 (12CP has its own rate, because the
// same cost sits over a smaller divisor) and C7 (1CP is the load at the system peak, not the
// highest number in the customer's series).
// Rate: AEP Texas Rider TCRF, transmission service, effective 2026-09-29.
(function () {
  'use strict';

  const MONTHS = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'];
  const MONTH_COUNT = 12;
  // June to September, counted from January as zero.
  const SUMMER = [5, 6, 7, 8];
  const KW_PER_MW = 1000;

  const LIMITS = {
    load: { min: 0, max: 2000 },
    rate: { min: 0, max: 50 },
    system: { min: 1000, max: 200000 },
    contract: { min: 0, max: 5000 },
  };

  function within(value, limit, message) {
    if (typeof value !== 'number' || !Number.isFinite(value) || value < limit.min || value > limit.max) {
      throw new Error(message);
    }
  }

  function validate(inputs) {
    for (let i = 0; i < MONTH_COUNT; i += 1) {
      within(inputs[`m${i}`], LIMITS.load, `${MONTHS[i]} yükü 0 ile 2.000 MW arasında olmalı.`);
    }
    within(inputs.curtailTo, LIMITS.load, 'Kesinti seviyesi 0 ile 2.000 MW arasında olmalı.');
    within(inputs.rate, LIMITS.rate, 'Tarife 0 ile 50 $/kW-ay arasında olmalı.');
    within(inputs.sys1, LIMITS.system, 'Sistem 1CP 1.000 ile 200.000 MW arasında olmalı.');
    within(inputs.sys4, LIMITS.system, 'Sistem 4CP 1.000 ile 200.000 MW arasında olmalı.');
    within(inputs.sys12, LIMITS.system, 'Sistem 12CP 1.000 ile 200.000 MW arasında olmalı.');
    if (inputs.sys1 < inputs.sys4 || inputs.sys1 < inputs.sys12) {
      throw new Error('Sistem 1CP yılın en yükseğidir, sistem 4CP ve 12CP ortalamalarının altında kalamaz.');
    }
    const peak = Number(inputs.peakMonth);
    if (!Number.isInteger(peak) || peak < 0 || peak >= MONTH_COUNT) {
      throw new Error('Sistem zirvesi ayı on iki aydan biri olmalı.');
    }
    for (const month of SUMMER) {
      if (inputs[`hit${month}`] !== 'yes' && inputs[`hit${month}`] !== 'no') {
        throw new Error(`${MONTHS[month]} kesinti seçimi evet ya da hayır olmalı.`);
      }
    }
    if (inputs.largeLoad !== 'on' && inputs.largeLoad !== 'off') {
      throw new Error('Yeni büyük yük seçimi açık ya da kapalı olmalı.');
    }
    if (inputs.largeLoad === 'on') {
      within(inputs.contractMw, LIMITS.contract, 'Sözleşme zirvesi 0 ile 5.000 MW arasında olmalı.');
      within(inputs.ncpMw, LIMITS.contract, 'NCP 0 ile 5.000 MW arasında olmalı.');
    }
  }

  const sum = (list) => list.reduce((total, value) => total + value, 0);

  function bill(mw, rate) {
    const kw = mw * KW_PER_MW;
    const monthly = kw * rate;
    return { mw, kw, monthly, annual: monthly * 12 };
  }

  // One determinant, before and after the cut.
  function pair(normalMw, curtailedMw, rate) {
    const normal = bill(normalMw, rate);
    const curtailed = bill(curtailedMw, rate);
    return { normal, curtailed, saving: normal.annual - curtailed.annual };
  }

  function compute(inputs) {
    validate(inputs);
    const { rate, curtailTo, sys1, sys4, sys12 } = inputs;

    const normal = [];
    for (let i = 0; i < MONTH_COUNT; i += 1) normal.push(inputs[`m${i}`]);
    const hitMonths = SUMMER.filter((month) => inputs[`hit${month}`] === 'yes');
    // A cut level above the load leaves the load alone: nobody raises load to reach it.
    const curtailed = normal.map((mw, i) => (hitMonths.includes(i) ? Math.min(mw, curtailTo) : mw));

    const peak = Number(inputs.peakMonth);
    const fourOf = (list) => sum(SUMMER.map((month) => list[month])) / SUMMER.length;
    const twelveOf = (list) => sum(list) / MONTH_COUNT;
    const cp = {
      one: { normal: normal[peak], curtailed: curtailed[peak] },
      four: { normal: fourOf(normal), curtailed: fourOf(curtailed) },
      twelve: { normal: twelveOf(normal), curtailed: twelveOf(curtailed) },
    };

    // The cost does not move, so each determinant's rate is the cost over its own divisor.
    const rates = {
      four: rate,
      twelve: (rate * sys4) / sys12,
      one: (rate * sys4) / sys1,
    };

    const bills = {
      one: pair(cp.one.normal, cp.one.curtailed, rates.one),
      four: pair(cp.four.normal, cp.four.curtailed, rates.four),
      twelve: pair(cp.twelve.normal, cp.twelve.curtailed, rates.twelve),
    };

    let floor = null;
    if (inputs.largeLoad === 'on') {
      const least = Math.max(inputs.contractMw, inputs.ncpMw);
      const normalMw = Math.max(least, cp.twelve.normal);
      const curtailedMw = Math.max(least, cp.twelve.curtailed);
      floor = { normalMw, curtailedMw, ...pair(normalMw, curtailedMw, rates.twelve) };
    }

    const fourBill = bills.four.curtailed.annual;

    return {
      normal,
      curtailed,
      hits: hitMonths.length,
      cutBites: curtailed.some((mw, i) => mw < normal[i]),
      cp,
      rates,
      bills,
      floor,
      sameRateTwelve: bill(cp.twelve.curtailed, rate).annual,
      rise: fourBill > 0 ? bills.twelve.curtailed.annual / fourBill : null,
      // What one MW is worth in one counted interval, per year of bills.
      perInterval: {
        one: rates.one * 12 * KW_PER_MW,
        four: (rates.four * 12 * KW_PER_MW) / SUMMER.length,
        twelve: (rates.twelve * 12 * KW_PER_MW) / MONTH_COUNT,
      },
      seriesMax: Math.max(...curtailed),
      ncpLow: inputs.largeLoad === 'on' && inputs.ncpMw < Math.max(...normal),
    };
  }

  // Cut levels for the chart: an even grid, every kink, and the level in use.
  function sweep(values) {
    const loads = [];
    for (let i = 0; i < MONTH_COUNT; i += 1) loads.push(values[`m${i}`]);
    const top = Math.max(...loads, values.curtailTo) || 1;
    const steps = 48;
    const points = [];
    for (let i = 0; i <= steps; i += 1) points.push((top * i) / steps);
    points.push(values.curtailTo, ...SUMMER.map((month) => loads[month]));
    return [...new Set(points)].sort((a, b) => a - b);
  }

  const SERIES = [70, 68, 66, 72, 80, 92, 95, 96, 90, 78, 70, 72];
  const FACILITY = [45, 45, 45, 45, 45, 45, 46, 45, 44, 45, 45, 45];

  // A preset fills every input, so the page can tell which one is showing.
  function scenario(loads, overrides) {
    const months = Object.fromEntries(loads.map((mw, i) => [`m${i}`, mw]));
    return {
      ...months,
      curtailTo: 10,
      hit5: 'yes',
      hit6: 'yes',
      hit7: 'yes',
      hit8: 'yes',
      rate: 5.956038,
      sys1: 80000,
      sys4: 75000,
      sys12: 62000,
      peakMonth: '7',
      largeLoad: 'off',
      contractMw: 100,
      ncpMw: 96,
      ...overrides,
    };
  }

  const DEFAULTS = scenario(SERIES);

  const PRESETS = [
    { label: 'Haziran-eylül 10 MW', values: DEFAULTS },
    { label: 'Kesinti yok', values: scenario(SERIES, { hit5: 'no', hit6: 'no', hit7: 'no', hit8: 'no' }) },
    { label: 'Ağustos aralığı kaçtı', values: scenario(SERIES, { hit7: 'no' }) },
    { label: 'Sistem zirvesi mayısta', values: scenario(SERIES, { peakMonth: '4' }) },
    { label: 'Yeni büyük yük', values: scenario(SERIES, { largeLoad: 'on' }) },
    { label: '45 MW tesis, 5 MW', values: scenario(FACILITY, { curtailTo: 5 }) },
  ];

  KB.registerLab({
    id: 'zirve-yuku',
    title: '4CP, 12CP ve zirve kesintisi',
    defaults: DEFAULTS,
    presets: PRESETS,
    compute,
    sweep,

    mount(el, api) {
      const { num, money } = api.format;
      const dollars = (value) => `$${money(value)}`;
      const yesNo = [{ value: 'yes', label: 'Evet, kesti' }, { value: 'no', label: 'Hayır, kaçtı' }];

      api.example('Örnek: tarife gerçek (AEP Texas, 2026-09-29). Yükler ve sistem değerleri örnek için seçildi.');
      api.presets(PRESETS);

      api.group('Kesinti kararı');
      api.slider('curtailTo', {
        label: 'Kesinti seviyesi',
        unit: 'MW',
        min: 0,
        max: (v) => Math.max(100, ...sweep(v)),
        step: 1,
        help: 'Kesilen aralıkta müşteri bu seviyeye iner. Yük zaten altındaysa değişmez.',
      });
      for (const month of SUMMER) {
        api.choice(`hit${month}`, { label: `${MONTHS[month]} zirvesi`, options: yesNo });
      }

      api.group('Müşterinin yükü');
      for (let i = 0; i < MONTH_COUNT; i += 1) {
        api.number(`m${i}`, {
          label: MONTHS[i],
          unit: 'MW',
          min: LIMITS.load.min,
          max: LIMITS.load.max,
          step: 1,
          help: i === 0 ? 'Her ay, sistemin o ayki zirve aralığındaki yük.' : undefined,
        });
      }

      api.group('Tarife ve sistem');
      api.number('rate', {
        label: '4CP tarifesi',
        unit: '$/kW-ay',
        min: LIMITS.rate.min,
        max: LIMITS.rate.max,
        step: 0.000001,
        decimals: 6,
        help: 'AEP Texas iletim hizmeti, Rider TCRF, 2026-09-29. 10 kW üstü secondary 6,232736.',
      });
      api.number('sys4', {
        label: 'Sistem 4CP',
        unit: 'MW',
        min: LIMITS.system.min,
        max: LIMITS.system.max,
        step: 100,
        help: 'Varsayım. Tarifenin bugünkü bölenidir.',
      });
      api.number('sys12', {
        label: 'Sistem 12CP',
        unit: 'MW',
        min: LIMITS.system.min,
        max: LIMITS.system.max,
        step: 100,
        help: 'Varsayım. 4CP ile eşitlersen tarife değişmez.',
      });
      api.number('sys1', {
        label: 'Sistem 1CP',
        unit: 'MW',
        min: LIMITS.system.min,
        max: LIMITS.system.max,
        step: 100,
        help: 'Varsayım. Yılın tek zirvesi, 4CP ve 12CP ortalamalarının altında kalamaz.',
      });
      api.choice('peakMonth', {
        label: 'Sistem zirvesi ayı',
        options: MONTHS.map((name, i) => ({ value: String(i), label: name })),
        help: '1CP bu aydaki yüktür, serinin en yükseği değil.',
      });

      api.group('Yeni büyük yük (öneri)');
      api.choice('largeLoad', {
        label: 'Asgari belirleyici',
        options: [{ value: 'off', label: 'Uygulama' }, { value: 'on', label: 'Uygula' }],
        help: 'Önerilen 25.193(d): sözleşme, NCP ve 12CP içinden en büyüğü.',
      });
      api.number('contractMw', {
        label: 'Sözleşme zirvesi',
        unit: 'MW',
        min: LIMITS.contract.min,
        max: LIMITS.contract.max,
        step: 1,
      });
      api.number('ncpMw', {
        label: 'Son bir yılın NCP değeri',
        unit: 'MW',
        min: LIMITS.contract.min,
        max: LIMITS.contract.max,
        step: 1,
        help: 'Non-coincident peak: müşterinin kendi en yüksek yükü.',
      });

      api.formula((v, r, tex) => {
        const list = (values) => values.map((value) => tex(value)).join(' + ');
        const line = (name, rate, part) => String.raw`C^{${name}} = ${tex(part.kw, 2)} \times ${tex(rate, 6)} \times 12 = ${tex(part.annual, 0)}\ \text{\$}`;
        const lines = [
          String.raw`4CP = \frac{1}{4}\sum_{m=6}^{9} D_m = \frac{${list(SUMMER.map((month) => r.curtailed[month]))}}{4} = ${tex(r.cp.four.curtailed, 2)}\ \text{MW}`,
          String.raw`12CP = \frac{1}{12}\sum_{m=1}^{12} D_m = \frac{${tex(r.cp.twelve.curtailed * MONTH_COUNT, 2)}}{12} = ${tex(r.cp.twelve.curtailed, 2)}\ \text{MW}`,
          String.raw`1CP = D_{zirve} = ${tex(r.cp.one.curtailed, 2)}\ \text{MW}`,
          String.raw`r^{12CP} = r^{4CP}\,\frac{4CP_{sis}}{12CP_{sis}} = ${tex(v.rate, 6)} \times \frac{${tex(v.sys4)}}{${tex(v.sys12)}} = ${tex(r.rates.twelve, 6)}\ \text{\$/kW-ay}`,
          String.raw`r^{1CP} = r^{4CP}\,\frac{4CP_{sis}}{1CP_{sis}} = ${tex(v.rate, 6)} \times \frac{${tex(v.sys4)}}{${tex(v.sys1)}} = ${tex(r.rates.one, 6)}\ \text{\$/kW-ay}`,
          line('4CP', r.rates.four, r.bills.four.curtailed),
          line('12CP', r.rates.twelve, r.bills.twelve.curtailed),
          line('1CP', r.rates.one, r.bills.one.curtailed),
          String.raw`T^{4CP} = (${tex(r.bills.four.normal.kw, 2)} - ${tex(r.bills.four.curtailed.kw, 2)}) \times ${tex(v.rate, 6)} \times 12 = ${tex(r.bills.four.saving, 0)}\ \text{\$}`,
        ];
        if (r.floor) {
          lines.push(
            String.raw`BD_{min} = \max(${tex(v.contractMw)},\ ${tex(v.ncpMw)},\ ${tex(r.cp.twelve.curtailed, 2)}) = ${tex(r.floor.curtailedMw, 2)}\ \text{MW}`,
            line('BD', r.rates.twelve, r.floor.curtailed),
          );
        }
        return lines;
      });

      api.table((v, r) => {
        const row = (name, rate, normalMw, curtailedMw, part) => [
          name, num(normalMw, 2), num(curtailedMw, 2), num(rate, 3),
          money(part.normal.annual), money(part.curtailed.annual), money(part.saving),
        ];
        const rows = [
          row('1CP, PJM biçimi', r.rates.one, r.cp.one.normal, r.cp.one.curtailed, r.bills.one),
          row('4CP, ERCOT bugün', r.rates.four, r.cp.four.normal, r.cp.four.curtailed, r.bills.four),
          row('12CP, ERCOT önerisi', r.rates.twelve, r.cp.twelve.normal, r.cp.twelve.curtailed, r.bills.twelve),
        ];
        if (r.floor) rows.push(row('12CP, asgari belirleyiciyle', r.rates.twelve, r.floor.normalMw, r.floor.curtailedMw, r.floor));
        return {
          caption: 'Üç belirleyici, kesintiden önce ve sonra',
          columns: ['Belirleyici', 'Normal, MW', 'Kesintili, MW', '$/kW-ay', 'Normal, $/yıl', 'Kesintili, $/yıl', 'Tasarruf, $/yıl'],
          rows,
        };
      });

      api.text((v, r) => {
        if (r.hits === 0) return 'Hiçbir zirvede kesinti yok, üç fatura da normal halinde.';
        if (!r.cutBites) return 'Kesinti seviyesi seçilen aylardaki yükün üstünde. Yük değişmiyor, tasarruf yok.';
        if (v.rate === 0) return 'Tarife sıfır, yük düşse de üç fatura sıfır kalıyor.';
        return `Kesinti 4CP faturasını yılda ${dollars(r.bills.four.saving)} düşürüyor, 12CP faturasını ${dollars(r.bills.twelve.saving)}. `
          + `Sayılan bir aralıkta 1 MW, 4CP'de ${dollars(r.perInterval.four)}, 12CP'de ${dollars(r.perInterval.twelve)} eder.`;
      });

      api.text((v, r) => {
        if (r.rise === null || r.hits === 0 || v.sys4 === v.sys12) return '';
        return `Kesintili müşterinin faturası 12CP'ye geçince ${num(r.rise, 2)} katına çıkıyor. `
          + `4CP tarifesiyle çarpsaydın ${dollars(r.sameRateTwelve)} bulurdun. Bu, bölenin küçüldüğünü atlar `
          + `ve ${dollars(Math.abs(r.bills.twelve.curtailed.annual - r.sameRateTwelve))} yanılır.`;
      });

      api.text((v, r) => (r.cp.one.curtailed < r.seriesMax
        ? `Kesintiden sonra serinin en yükseği ${num(r.seriesMax, 2)} MW, ama 1CP ${num(r.cp.one.curtailed, 2)} MW. `
          + `1CP, sistem zirvesi ${MONTHS[Number(v.peakMonth)].toLowerCase()} ayında kaldıkça o ayın yüküdür.`
        : ''));

      api.text((v, r) => (r.floor && r.floor.saving === 0 && r.hits > 0
        ? `Asgari belirleyici ${num(r.floor.curtailedMw, 2)} MW'ta bağlıyor, kesinti bu faturayı hiç düşürmüyor.`
        : ''));

      api.text((v, r) => (r.ncpLow
        ? 'Dikkat: NCP müşterinin kendi en yüksek yüküdür, aylık yüklerin en yükseğinden düşük olamaz.'
        : ''));

      api.chart((v) => {
        const levels = sweep(v);
        const at = levels.map((level) => [level, compute({ ...v, curtailTo: level })]);
        const twelve = (r) => (r.floor ? r.floor.curtailed.annual : r.bills.twelve.curtailed.annual);
        return {
          type: 'line',
          title: 'Kesinti seviyesine göre yıllık bedel, $',
          x: { label: 'Kesinti seviyesi, MW', format: (level) => num(level, 0) },
          y: { format: dollars },
          series: [
            { name: '4CP, ERCOT bugün', points: at.map(([level, r]) => [level, r.bills.four.curtailed.annual]) },
            { name: v.largeLoad === 'on' ? '12CP, asgari belirleyiciyle' : '12CP, ERCOT önerisi', points: at.map(([level, r]) => [level, twelve(r)]) },
            { name: '1CP, PJM biçimi', points: at.map(([level, r]) => [level, r.bills.one.curtailed.annual]) },
          ],
          marker: v.curtailTo,
        };
      });

      api.note('Eğri ne kadar dikse kesinti o kadar değerli. 4CP dört aralıkta iner, 12CP aynı dört aralığı on ikiye böler.');
      api.note('12CP öneridir: Project 58000, Texas Register 2026-07-24. Kabulü 2026-11-01 itibarıyla doğrulanamadı.');
      api.note('Bu yılın zirveleri gelecek yılın sabit bedelini belirler. 4CP aralığı 15 dakika, önerilen 12CP aralığı 30 dakikadır, burada ikisi için tek yük kullanılır. 16 TAC 25.192(d), wholesale storage load payını 4CP dışında tutar. 1CP satırı PJM yöntemini aynı maliyetle gösterir, PJM tarifesi değildir.');
    },
  });
})();
