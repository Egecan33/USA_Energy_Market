// PJM Performance Assessment Interval charge and Bonus Performance Credit.
// Formulas and numbers: data/research_notes, 13-calc-capacity-adequacy.md, Calculation 5.1.
// Corrections: 18-verification-calc-b.md, C6 (bonus capped by the schedule) and the open row
// on which Net CONE sets the rate.
(function () {
  'use strict';

  // N: settlement intervals in an hour. The limit is 1.5 × BRA price, Att. DD §10A(f-1).
  const INTERVALS_PER_HOUR = 12;
  const LIMIT_MULTIPLE = 1.5;
  const MAX_INTERVALS = 105120;
  // Non-Curtailment Charge for DR and PRD outside PAIs, Att. DD §10B, from 2028/29.
  const NON_CURTAILMENT_SHARE = 0.5;

  const DEFAULTS = {
    netCone: 257.297,
    days: 365,
    genStor: 118500,
    netImports: 3000,
    drBonus: 500,
    sumUcap: 137000,
    ucap: 500,
    actual: 120,
    scheduled: 700,
    rcp: 325,
    intervals: 288,
    totalBonus: 2000,
    pool: 240000000,
  };

  const LIMITS = {
    netCone: { label: 'Net CONE', unit: '$/MW-gün', min: 0, max: 2000 },
    days: { label: 'Teslim yılı gün sayısı', unit: 'gün', min: 365, max: 366, whole: true },
    genStor: { label: 'Üretim ve depolama', unit: 'MW', min: 0, max: 300000 },
    netImports: { label: 'Net ithalat', unit: 'MW', min: -50000, max: 50000 },
    drBonus: { label: 'DR ve PRD bonusu', unit: 'MW', min: 0, max: 50000 },
    sumUcap: { label: 'Toplam UCAP', unit: 'MW', min: 1, max: 300000 },
    ucap: { label: 'Ünite UCAP', unit: 'MW', min: 0, max: 30000 },
    actual: { label: 'Gerçekleşen üretim', unit: 'MW', min: 0, max: 60000 },
    scheduled: { label: 'PJM çizelgesi', unit: 'MW', min: 0, max: 60000 },
    rcp: { label: 'RCP', unit: '$/MW-gün', min: 0, max: 2000 },
    intervals: { label: 'Aralık sayısı', unit: 'aralık', min: 0, max: MAX_INTERVALS, whole: true },
    totalBonus: { label: 'Sistemin toplam bonusu', unit: 'MW', min: 0, max: 100000 },
    pool: { label: 'Olayın ceza havuzu', unit: '$', min: 0, max: 10000000000 },
  };

  const plain = (value) => new Intl.NumberFormat('tr-TR', { maximumFractionDigits: 2 }).format(value);

  function check(v) {
    for (const [key, limit] of Object.entries(LIMITS)) {
      const value = v[key];
      if (!Number.isFinite(value) || value < limit.min || value > limit.max) {
        throw new Error(`${limit.label} ${plain(limit.min)} ile ${plain(limit.max)} ${limit.unit} arasında olmalı.`);
      }
      if (limit.whole && !Number.isInteger(value)) {
        throw new Error(`${limit.label} tam sayı olmalı.`);
      }
    }
  }

  function compute(inputs) {
    const v = { ...DEFAULTS, ...inputs };
    check(v);

    const rate = (v.netCone * v.days) / 30;
    const perInterval = rate / INTERVALS_PER_HOUR;

    const supply = v.genStor + Math.max(v.netImports, 0) + v.drBonus;
    const rawBr = supply / v.sumUcap;
    const br = Math.min(rawBr, 1);
    const expected = v.ucap * br;
    const short = Math.max(expected - v.actual, 0);

    const oneInterval = short * perInterval;
    const uncapped = oneInterval * v.intervals;
    const limit = LIMIT_MULTIPLE * v.rcp * v.ucap * v.days;
    const charge = Math.min(uncapped, limit);
    const revenue = v.rcp * v.ucap * v.days;
    const hours = v.intervals / INTERVALS_PER_HOUR;

    // C6: output above the schedule earns no credit.
    const bonusMw = Math.max(Math.min(v.actual, v.scheduled) - expected, 0);
    const bonusBase = Math.max(v.totalBonus, bonusMw);
    const bonusShare = bonusBase > 0 ? bonusMw / bonusBase : 0;
    const credit = v.intervals > 0 ? bonusShare * v.pool : 0;

    const fullOutagePerInterval = expected * perInterval;

    return {
      rate, perInterval, supply, rawBr, br, brCapped: rawBr > 1, expected, short, hours,
      oneInterval, uncapped, limit, charge, revenue,
      nonCurtailment: NON_CURTAILMENT_SHARE * perInterval,
      limitBinding: uncapped > limit,
      revenueShare: revenue > 0 ? charge / revenue : 0,
      bonusMw, bonusShare, credit,
      eventNet: credit - charge,
      yearNet: revenue - charge + credit,
      intervalsToLimit: oneInterval > 0 ? limit / oneInterval : null,
      intervalsToRevenue: oneInterval > 0 ? revenue / oneInterval : null,
      fullOutageIntervals: fullOutagePerInterval > 0 ? limit / fullOutagePerInterval : null,
    };
  }

  const scenario = (changes) => ({ ...DEFAULTS, ...changes });
  const expectedAtDefaults = compute(DEFAULTS).expected;

  // The Net CONE preset values are read back from the rates in the verification note.
  const netConeFor = (rate) => (rate * 30) / DEFAULTS.days;

  const PRESETS = [
    { label: 'Not örneği: 24 saat', values: scenario({}) },
    { label: 'Tam kesinti', values: scenario({ actual: 0 }) },
    { label: 'Yıllık sınır bağlıyor', values: scenario({ actual: 0, intervals: 1000 }) },
    { label: 'BR tavanda', values: scenario({ genStor: 140000 }) },
    { label: 'Fazla performans', values: scenario({ actual: expectedAtDefaults + 150 }) },
    {
      label: 'Fazla performans, çizelge sınırı',
      values: scenario({ actual: expectedAtDefaults + 150, scheduled: expectedAtDefaults + 50 }),
    },
    { label: 'Tarife okuması: ComEd', values: scenario({ netCone: netConeFor(5544.74) }) },
    { label: 'Tarife okuması: DOM', values: scenario({ netCone: netConeFor(1644.34) }) },
  ];

  const unique = (points) => [...new Set(points)].sort((a, b) => a - b);

  function sweep(top, steps, extra) {
    const points = [...extra];
    for (let i = 0; i <= steps; i += 1) points.push((top * i) / steps);
    return unique(points.filter(Number.isFinite)).filter((value) => value >= 0 && value <= top);
  }

  KB.registerLab({
    id: 'pai-ceza',
    title: 'PAI cezası',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num, money } = api.format;
      const bounds = (key) => ({ label: LIMITS[key].label, unit: LIMITS[key].unit, min: LIMITS[key].min, max: LIMITS[key].max });
      const million = (value) => `${num(value / 1e6, 2)} milyon $`;
      const hoursText = (hours) => num(hours, Number.isInteger(hours) ? 0 : 1);
      const percent = (share) => `%${num(share * 100, share > 0 && share < 0.1 ? 1 : 0)}`;

      api.example('Örnek: 500 MW UCAP ünite, 24 saatlik kıtlıkta 120 MW veriyor. Oran 2028/29 için gerçek, olay temsilîdir.');
      api.presets(PRESETS);

      api.group('Oran');
      api.number('netCone', {
        ...bounds('netCone'),
        step: 0.001,
        decimals: 3,
        help: 'ICAP cinsinden. 257,297 RTO değeri, 2028/29. Tarife LDA, Manual 18 RTO diyor.',
      });
      api.number('days', { ...bounds('days'), step: 1, help: '2028/29 için 365. 29 Şubat içeren yıl 366.' });

      api.group('Sistem, Balancing Ratio');
      api.slider('genStor', {
        ...bounds('genStor'),
        min: 0,
        max: (v) => Math.max(Math.round(v.sumUcap * 1.2), v.genStor),
        step: 500,
        help: 'Aralıktaki üretim ve depolama.',
      });
      api.number('netImports', {
        ...bounds('netImports'),
        step: 100,
        help: 'İhracat eksi yazılır, formülde sıfır sayılır.',
      });
      api.number('drBonus', { ...bounds('drBonus'), step: 100 });
      api.number('sumUcap', {
        ...bounds('sumUcap'),
        step: 500,
        help: 'Üretim ve depolamanın taahhüt ettiği UCAP toplamı.',
      });

      api.group('Ünite');
      api.number('ucap', { ...bounds('ucap'), step: 10, help: 'Yılın en yüksek taahhüdü. Üst sınır büyük bir portföyü de kapsar.' });
      api.slider('actual', {
        ...bounds('actual'),
        min: 0,
        max: (v) => Math.max(Math.round(v.ucap * 1.6), Math.ceil(v.actual), 100),
        step: 1,
        decimals: 2,
        help: 'Sayaç üretimi artı gerçek zamanlı rezerv ve regülasyon ataması.',
      });
      api.number('rcp', {
        ...bounds('rcp'),
        step: 0.01,
        decimals: 2,
        help: 'BRA fiyatı, UCAP cinsinden. 2028/29: 325, tavanda.',
      });

      api.group('Olay');
      api.slider('intervals', {
        ...bounds('intervals'),
        min: 0,
        max: (v) => Math.max(1200, v.intervals),
        step: 1,
        help: 'Beş dakikalık aralık. 12 aralık bir saat. Yılda başka olay olmadığı varsayılır.',
      });

      api.group('Bonus Performance Credit');
      api.number('scheduled', {
        ...bounds('scheduled'),
        step: 1,
        decimals: 2,
        help: 'Çizelge üstü üretim bonus sayılmaz. Self-schedule ünitede sınır LMP Desired MW.',
      });
      api.number('totalBonus', { ...bounds('totalBonus'), step: 100 });
      api.number('pool', {
        ...bounds('pool'),
        step: 1000000,
        help: 'Temsilî ve olayın tamamı için. Aralık sayısıyla kendiliğinden değişmez, ünitenin üretimi değişince sistem toplamı sabit tutulur.',
      });

      api.formula((v, r, tex) => {
        const lines = [
          String.raw`\text{Oran} = \frac{\text{Net CONE} \times D}{30} = \frac{${tex(v.netCone, 3)} \times ${tex(v.days)}}{30} = ${tex(r.rate, 4)}\ \text{\$/MWh}`,
          String.raw`\text{Aralık oranı} = \frac{${tex(r.rate, 4)}}{12} = ${tex(r.perInterval, 4)}\ \text{\$/MW-aralık}`,
          String.raw`BR = \min\left(\frac{${tex(v.genStor)} + \max(${tex(v.netImports)}, 0) + ${tex(v.drBonus)}}{${tex(v.sumUcap)}}, 1\right) = ${tex(r.br, 6)}`,
          String.raw`\text{Expected} = ${tex(v.ucap)} \times ${tex(r.br, 6)} = ${tex(r.expected, 4)}\ \text{MW}`,
          String.raw`\text{Açık} = \max(${tex(r.expected, 4)} - ${tex(v.actual, 2)}, 0) = ${tex(r.short, 4)}\ \text{MW}`,
          String.raw`\text{Bir aralık} = ${tex(r.short, 4)} \times ${tex(r.perInterval, 4)} = ${tex(r.oneInterval, 2)}\ \text{\$}`,
          String.raw`\text{Ceza} = \min(${tex(r.oneInterval, 2)} \times ${tex(v.intervals)},\ 1{,}5 \times ${tex(v.rcp, 2)} \times ${tex(v.ucap)} \times ${tex(v.days)})`,
          String.raw`= \min(${tex(r.uncapped, 0)},\ ${tex(r.limit, 0)}) = ${tex(r.charge, 0)}\ \text{\$}`,
        ];
        if (r.credit > 0) {
          lines.push(
            String.raw`\text{Bonus} = \max(\min(${tex(v.actual, 2)}, ${tex(v.scheduled, 2)}) - ${tex(r.expected, 4)}, 0) = ${tex(r.bonusMw, 2)}\ \text{MW}`,
            String.raw`\text{Kredi} = \frac{${tex(r.bonusMw, 2)}}{${tex(Math.max(v.totalBonus, r.bonusMw), 2)}} \times ${tex(v.pool, 0)} = ${tex(r.credit, 0)}\ \text{\$}`,
          );
        }
        return lines;
      });

      api.text((v, r) => {
        if (v.intervals === 0) return 'Aralık sayısı sıfır: PAI yok, ceza ve kredi doğmaz.';
        if (r.bonusMw > 0) {
          return `Ünite Expected seviyesini ${num(r.bonusMw, 2)} MW geçiyor. Ceza yok, `
            + `${million(r.credit)} Bonus Performance Credit alıyor. Bu para açık kalan ünitelerden geliyor, yük ödemiyor.`;
        }
        if (r.short === 0) return 'Ünite Expected seviyesinde. Ceza da kredi de yok.';
        const share = r.revenue > 0
          ? ` (yıllık kapasite gelirine göre ${percent(r.revenueShare)})`
          : '';
        return `Bir aralık ${money(r.oneInterval)} $ tutuyor. ${num(v.intervals, 0)} aralıkta, yani ${hoursText(r.hours)} saatte ceza ${million(r.charge)}${share}.`;
      });

      api.text((v, r) => {
        if (r.limitBinding) {
          return `Yıllık sınır bağladı: sınırsız hesap ${million(r.uncapped)}, ödenen ${million(r.charge)}. Ceza yıllık gelirin 1,5 katında durur.`;
        }
        if (r.intervalsToRevenue === null || r.revenue <= 0) return '';
        return `Bu açıkla bir yılın geliri ${num(r.intervalsToRevenue, 0)} aralıkta, yani ${num(r.intervalsToRevenue / 12, 0)} saatte biter. `
          + `Yıllık sınır ${num(r.intervalsToLimit, 0)} aralıkta gelir.`;
      });

      api.text((v, r) => {
        if (r.brCapped) return `Pay paydadan büyük, BR ham değeri ${num(r.rawBr, 4)}. Tarife BR'yi 1'de keser, kimse UCAP'inden fazlasıyla sorumlu olmaz.`;
        if (v.netImports < 0) return 'Net ihracat var. Formül onu sıfır sayar, jeneratörler komşuya da hizmet etmiş gibi tutulur.';
        return '';
      });

      api.table((v, r) => ({
        caption: 'Hesabın kalemleri',
        columns: ['Kalem', 'Değer', 'Birim'],
        rows: [
          ['Non-Performance Charge oranı', num(r.rate, 2), '$/MWh'],
          ['Aralık oranı', num(r.perInterval, 2), '$/MW-aralık'],
          ['Balancing Ratio', num(r.br, 4), ''],
          ['Expected Performance', num(r.expected, 2), 'MW'],
          ['Açık', num(r.short, 2), 'MW'],
          ['Bir aralık', money(r.oneInterval), '$'],
          ['Tam kesintide sınıra varış', r.fullOutageIntervals === null ? 'yok' : num(Math.ceil(r.fullOutageIntervals), 0), 'aralık'],
          ['DR Non-Curtailment oranı', num(r.nonCurtailment, 2), '$/MW-aralık'],
          ['Sınırsız toplam', money(r.uncapped), '$'],
          ['Yıllık üst sınır', money(r.limit), '$'],
          ['Yıllık kapasite geliri', money(r.revenue), '$'],
          ['Ceza', money(r.charge), '$'],
          ['Bonus Performance Credit', money(r.credit), '$'],
          ['Olay sonucu, kredi eksi ceza', money(r.eventNet), '$'],
          { total: true, cells: ['Gelir, ceza ve kredi sonrası', money(r.yearNet), '$'] },
        ],
      }));

      api.chart((v, r) => {
        const top = Math.max(Math.round(v.ucap * 1.6), v.actual, 100);
        // The line bends at Expected, at the schedule, where the limit lets go and where the
        // unit alone fills the system's bonus MW.
        const limitEdge = r.expected - r.limit / (r.perInterval * v.intervals);
        const extra = [v.actual, r.expected, v.scheduled, r.expected + v.totalBonus, limitEdge];
        const points = sweep(top, 48, extra);
        const at = (q) => compute({ ...v, actual: q });
        return {
          type: 'line',
          title: 'Gerçekleşen üretime göre olayın sonucu, $',
          x: { label: 'Gerçekleşen üretim, MW', format: (q) => num(q, 0) },
          y: { format: (value) => money(value) },
          series: [{ name: 'Kredi eksi ceza', points: points.map((q) => [q, at(q).eventNet]) }],
          marker: v.actual,
        };
      });

      api.chart((v, r) => {
        if (r.short === 0) return null;
        const top = Math.min(Math.max(1200, Math.ceil(v.intervals * 1.25)), MAX_INTERVALS);
        const kinks = [v.intervals];
        if (r.intervalsToLimit !== null) kinks.push(r.intervalsToLimit);
        const points = sweep(top, 48, kinks);
        const owed = (n) => Math.min(r.oneInterval * n, r.limit);
        return {
          type: 'line',
          title: 'Olay uzadıkça ceza, $',
          x: { label: 'Aralık sayısı', format: (n) => num(n, 0) },
          y: { format: (value) => money(value) },
          series: [
            { name: 'Ceza, sınırlı', points: points.map((n) => [n, owed(n)]) },
            { name: 'Yıllık kapasite geliri', points: points.map((n) => [n, r.revenue]) },
            { name: 'Yıllık üst sınır', points: points.map((n) => [n, r.limit]) },
          ],
          marker: v.intervals,
        };
      });

      api.note('Açık nokta: tarife §10A(e) LDA Net CONE, Manual 18 §8.4A RTO Net CONE diyor. Tarife bağlayıcı, manuel daha yeni. Hesap RTO ile yapıldı ve soru açık. ComEd ve DOM düğmeleri iki okumanın farkını gösterir.');
      api.note('Bu hesap açığı tek ve sabit alır. Gerçekte her aralık ayrı hesaplanır, aralıklar arası mahsup yoktur. BR, Emergency Action alanı için hesaplanır. Onaylı planlı veya bakım kesintisi ve PJM\'in çizelgelemediği ünite muaftır, kendi parametre sınırı ya da maliyet üstü teklifi yüzünden çizelgelenmediyse değil. DR için Expected, taahhüt edilen MW\'tır.');
      api.note('Enerji tarafı dışarıda: ünite ayrıca RT LMP üzerinden uzlaşır, kıtlıkta bu fiyat da yüksektir. Ceza ve kredi tedarikçiler arası transferdir, yüke maliyeti yoktur.');
      api.note('Gerçek olay: Winter Storm Elliott, 23 ve 24 Aralık 2022. 277 aralık, aralık başına 250,69 $, yaklaşık 750 kaynak, toplam 1,80 milyar $, o yılın RPM kredilerinin %45\'i. O dönemde sınır 1,5 × Net CONE idi, bugün 1,5 × BRA fiyatı.');
    },
  });
})();
