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
    { label: 'Karşılaştırma: ComEd LDA', values: scenario({ netCone: netConeFor(5544.74) }) },
    { label: 'Karşılaştırma: DOM LDA', values: scenario({ netCone: netConeFor(1644.34) }) },
  ];

  const unique = (points) => [...new Set(points)].sort((a, b) => a - b);

  function sweep(top, steps, extra) {
    const points = [...extra];
    for (let i = 0; i <= steps; i += 1) points.push((top * i) / steps);
    return unique(points.filter(Number.isFinite)).filter((value) => value >= 0 && value <= top);
  }

  KB.registerLab({
    errorNumberLocale: 'tr',
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Item",
        "c1": "Ratio",
        "c2": "Credit",
        "c3": "Penalty",
        "c5": "Unit",
        "c6": "Event",
        "c7": "$/MW-day",
        "c8": "Days in the delivery year",
        "c9": "days",
        "c10": "Generation and storage",
        "c11": "Net imports",
        "c12": "DR and PRD bonus",
        "c13": "Total UCAP",
        "c14": "Unit UCAP",
        "c15": "Actual output",
        "c16": "PJM schedule",
        "c17": "Number of intervals",
        "c18": "intervals",
        "c19": "Systemwide bonus",
        "c20": "Event penalty pool",
        "c21": "{p0} must be between {p1} and {p2} {p3}.",
        "c22": "{p0} must be an integer.",
        "c23": "Research-note example: 24 hours",
        "c24": "Full outage",
        "c25": "Annual limit binds",
        "c26": "BR at its cap",
        "c27": "Overperformance",
        "c28": "Overperformance, schedule limit",
        "c29": "Comparison: ComEd LDA",
        "c30": "Comparison: DOM LDA",
        "c31": "PAI penalty",
        "c32": "{p0} million $",
        "c33": "{p0}%",
        "c34": "Example: a 500 MW UCAP unit delivers 120 MW during 24 hours of scarcity. The 2028/29 rate is real; the event is illustrative.",
        "c35": "On an ICAP basis. The 2028/29 RTO value is 257.297. The rate has used the RTO value since 2026/27.",
        "c36": "365 for 2028/29; 366 for a year containing February 29.",
        "c37": "System, Balancing Ratio",
        "c38": "Generation and storage in the interval.",
        "c39": "Exports are entered as negative and treated as zero in the formula.",
        "c40": "Total UCAP committed by generation and storage.",
        "c41": "Unit",
        "c42": "Highest commitment of the year. The limit also applies to a large portfolio.",
        "c43": "Metered output plus real-time reserve and regulation assignments.",
        "c44": "BRA price, on a UCAP basis. For 2028/29: 325, at the cap.",
        "c45": "Five-minute intervals; 12 per hour. Assumes no other events during the year.",
        "c46": "Output above the schedule earns no bonus. For a self-scheduled unit, LMP Desired MW is the limit.",
        "c47": "Illustrative totals for the full event. They do not scale automatically with interval count; the system total is held fixed when unit output changes.",
        "c48": "Interval rate",
        "c49": "$/MW-interval",
        "c50": "Shortfall",
        "c51": "One interval",
        "c52": "Zero intervals: no PAI, penalty or credit.",
        "c53": "The unit exceeds Expected Performance by {p0} MW. There is no penalty; ",
        "c54": "it receives {p0} in Bonus Performance Credit, funded by underperforming units rather than load.",
        "c55": "The unit is exactly at Expected Performance. No penalty or credit.",
        "c56": " ({p0} of annual capacity revenue)",
        "c57": "One interval costs {p0} $. Across {p1} intervals, or {p2} hours, the penalty is {p3}{p4}.",
        "c58": "The annual limit binds: the uncapped calculation is {p0}; the payment is {p1}. The penalty stops at 1.5 times annual revenue.",
        "c59": "At this shortfall, one year's revenue is exhausted in {p0} intervals, or {p1} hours. ",
        "c60": "The annual limit is reached after {p0} intervals.",
        "c61": "The numerator exceeds the denominator, giving an uncapped BR of {p0}. The tariff caps BR at 1, so no unit is liable for more than its UCAP.",
        "c62": "The system has net exports. The formula treats them as zero, crediting generators for service to neighboring systems too.",
        "c63": "Calculation breakdown",
        "c64": "Value",
        "c65": "Non-Performance Charge rate",
        "c66": "$/MW-interval",
        "c67": "Intervals to the cap at zero output",
        "c68": "DR Non-Curtailment rate",
        "c69": "Uncapped total",
        "c70": "Annual limit",
        "c71": "Annual capacity revenue",
        "c72": "Event result, credit minus penalty",
        "c73": "Revenue after penalties and credits",
        "c74": "Event result by actual output, $",
        "c75": "Actual output, MW",
        "c76": "Credit minus penalty",
        "c77": "Penalty as the event lengthens, $",
        "c78": "Capped penalty",
        "c79": "The rate uses RTO Net CONE from 2026/27. FERC accepted this on February 14, 2025 (190 FERC ¶ 61,088, ER25-682), and Manual 18 §8.4A applies it. The posted tariff page for §10A(e), read on December 28, 2026, still carries the old LDA wording. The ComEd and DOM presets are for comparison only: they show what the rate would be with an LDA value.",
        "c80": "This calculation holds the shortfall constant. Actual charges are calculated separately for every interval, without netting across intervals. BR is calculated for the Emergency Action area. Approved planned or maintenance outages and units not scheduled by PJM are exempt, unless their own parameter restrictions or above-cost offers prevented scheduling. DR Expected Performance is its committed MW.",
        "c81": "Energy settlement is excluded: the unit also settles at RT LMP, which is high during scarcity. Penalties and credits transfer money between suppliers without a cost to load.",
        "c82": "Actual event: Winter Storm Elliott, December 23–24, 2022. There were 277 intervals. The rate was set by LDA that year, 215.22 to 258.34 $ per MW-interval, with an RTO value of 250.69. About 750 resources were charged $1.80 billion in total, equal to 45% of that year's RPM credits (PJM report, July 17, 2023). The limit then was 1.5 × Net CONE; today it is 1.5 × BRA price."
      },
      "tr": {
        "c0": "Kalem",
        "c1": "Oran",
        "c2": "Kredi",
        "c3": "Ceza",
        "c5": "Birim",
        "c6": "Olay",
        "c7": "$/MW-gün",
        "c8": "Teslim yılı gün sayısı",
        "c9": "gün",
        "c10": "Üretim ve depolama",
        "c11": "Net ithalat",
        "c12": "DR ve PRD bonusu",
        "c13": "Toplam UCAP",
        "c14": "Ünite UCAP",
        "c15": "Gerçekleşen üretim",
        "c16": "PJM çizelgesi",
        "c17": "Aralık sayısı",
        "c18": "aralık",
        "c19": "Sistemin toplam bonusu",
        "c20": "Olayın ceza havuzu",
        "c21": "{p0} {p1} ile {p2} {p3} arasında olmalı.",
        "c22": "{p0} tam sayı olmalı.",
        "c23": "Not örneği: 24 saat",
        "c24": "Tam kesinti",
        "c25": "Yıllık sınır bağlıyor",
        "c26": "BR tavanda",
        "c27": "Fazla performans",
        "c28": "Fazla performans, çizelge sınırı",
        "c29": "Karşılaştırma: ComEd LDA",
        "c30": "Karşılaştırma: DOM LDA",
        "c31": "PAI cezası",
        "c32": "{p0} milyon $",
        "c33": "%{p0}",
        "c34": "Örnek: 500 MW UCAP ünite, 24 saatlik kıtlıkta 120 MW veriyor. Oran 2028/29 için gerçek, olay temsilîdir.",
        "c35": "ICAP cinsinden. 2028/29 RTO değeri 257,297. Oran 2026/27'den beri RTO değerini kullanır.",
        "c36": "2028/29 için 365. 29 Şubat içeren yıl 366.",
        "c37": "Sistem, Balancing Ratio",
        "c38": "Aralıktaki üretim ve depolama.",
        "c39": "İhracat eksi yazılır, formülde sıfır sayılır.",
        "c40": "Üretim ve depolamanın taahhüt ettiği UCAP toplamı.",
        "c41": "Ünite",
        "c42": "Yılın en yüksek taahhüdü. Üst sınır büyük bir portföyü de kapsar.",
        "c43": "Sayaç üretimi artı gerçek zamanlı rezerv ve regülasyon ataması.",
        "c44": "BRA fiyatı, UCAP cinsinden. 2028/29: 325, tavanda.",
        "c45": "Beş dakikalık aralık. 12 aralık bir saat. Yılda başka olay olmadığı varsayılır.",
        "c46": "Çizelge üstü üretim bonus sayılmaz. Self-schedule ünitede sınır LMP Desired MW.",
        "c47": "Temsilî ve olayın tamamı için. Aralık sayısıyla kendiliğinden değişmez, ünitenin üretimi değişince sistem toplamı sabit tutulur.",
        "c48": "Aralık oranı",
        "c49": "\\$/MW-aralık",
        "c50": "Açık",
        "c51": "Bir aralık",
        "c52": "Aralık sayısı sıfır: PAI yok, ceza ve kredi doğmaz.",
        "c53": "Ünite Expected seviyesini {p0} MW geçiyor. Ceza yok, ",
        "c54": "{p0} Bonus Performance Credit alıyor. Bu para açık kalan ünitelerden geliyor, yük ödemiyor.",
        "c55": "Ünite Expected seviyesinde. Ceza da kredi de yok.",
        "c56": " (yıllık kapasite gelirine göre {p0})",
        "c57": "Bir aralık {p0} $ tutuyor. {p1} aralıkta, yani {p2} saatte ceza {p3}{p4}.",
        "c58": "Yıllık sınır bağladı: sınırsız hesap {p0}, ödenen {p1}. Ceza yıllık gelirin 1,5 katında durur.",
        "c59": "Bu açıkla bir yılın geliri {p0} aralıkta, yani {p1} saatte biter. ",
        "c60": "Yıllık sınır {p0} aralıkta gelir.",
        "c61": "Pay paydadan büyük, BR ham değeri {p0}. Tarife BR'yi 1'de keser, kimse UCAP'inden fazlasıyla sorumlu olmaz.",
        "c62": "Net ihracat var. Formül onu sıfır sayar, jeneratörler komşuya da hizmet etmiş gibi tutulur.",
        "c63": "Hesabın kalemleri",
        "c64": "Değer",
        "c65": "Non-Performance Charge oranı",
        "c66": "$/MW-aralık",
        "c67": "Tam kesintide sınıra varış",
        "c68": "DR Non-Curtailment oranı",
        "c69": "Sınırsız toplam",
        "c70": "Yıllık üst sınır",
        "c71": "Yıllık kapasite geliri",
        "c72": "Olay sonucu, kredi eksi ceza",
        "c73": "Gelir, ceza ve kredi sonrası",
        "c74": "Gerçekleşen üretime göre olayın sonucu, $",
        "c75": "Gerçekleşen üretim, MW",
        "c76": "Kredi eksi ceza",
        "c77": "Olay uzadıkça ceza, $",
        "c78": "Ceza, sınırlı",
        "c79": "Oran 2026/27'den itibaren RTO Net CONE ile hesaplanır. FERC bunu 14 Şubat 2025'te kabul etti (190 FERC ¶ 61,088, ER25-682), Manual 18 §8.4A de uygular. Yayımlanan §10A(e) tarife sayfası 28 Aralık 2026'da okunduğunda hâlâ eski LDA ifadesini taşıyordu. ComEd ve DOM düğmeleri yalnız karşılaştırma içindir: oranın LDA değeriyle kaç olacağını gösterir.",
        "c80": "Bu hesap açığı tek ve sabit alır. Gerçekte her aralık ayrı hesaplanır, aralıklar arası mahsup yoktur. BR, Emergency Action alanı için hesaplanır. Onaylı planlı veya bakım kesintisi ve PJM'in çizelgelemediği ünite muaftır, kendi parametre sınırı ya da maliyet üstü teklifi yüzünden çizelgelenmediyse değil. DR için Expected, taahhüt edilen MW'tır.",
        "c81": "Enerji tarafı dışarıda: ünite ayrıca RT LMP üzerinden uzlaşır, kıtlıkta bu fiyat da yüksektir. Ceza ve kredi tedarikçiler arası transferdir, yüke maliyeti yoktur.",
        "c82": "Gerçek olay: Winter Storm Elliott, 23 ve 24 Aralık 2022. 277 aralık. Oran o yıl LDA'ya göre belirleniyordu, MW-aralık başına 215,22 ile 258,34 $ arasındaydı, RTO değeri 250,69'du. Yaklaşık 750 kaynağa toplam 1,80 milyar $ ceza yazıldı, o yılın RPM kredilerinin %45'i (PJM raporu, 17 Temmuz 2023). O dönemde sınır 1,5 × Net CONE idi, bugün 1,5 × BRA fiyatı."
      }
    },
    // END LANGUAGE COPY
    id: 'pai-ceza',
    title: 'PAI cezası',
    defaults: DEFAULTS,
    compute,

    mount(el, api) {
      const { num, money } = api.format;
      const bounds = (key) => ({ label: LIMITS[key].label, unit: LIMITS[key].unit, min: LIMITS[key].min, max: LIMITS[key].max });
      const million = (value) => api.t('c32', { p0: num(value / 1e6, 2) });
      const hoursText = (hours) => num(hours, Number.isInteger(hours) ? 0 : 1);
      const percent = (share) => api.t('c33', { p0: num(share * 100, share > 0 && share < 0.1 ? 1 : 0) });

      api.example(api.t('c34'));
      api.presets(PRESETS);

      api.group(api.t('c1'));
      api.number('netCone', {
        ...bounds('netCone'),
        step: 0.001,
        decimals: 3,
        help: api.t('c35'),
      });
      api.number('days', { ...bounds('days'), step: 1, help: api.t('c36') });

      api.group(api.t('c37'));
      api.slider('genStor', {
        ...bounds('genStor'),
        min: 0,
        max: (v) => Math.max(Math.round(v.sumUcap * 1.2), v.genStor),
        step: 500,
        help: api.t('c38'),
      });
      api.number('netImports', {
        ...bounds('netImports'),
        step: 100,
        help: api.t('c39'),
      });
      api.number('drBonus', { ...bounds('drBonus'), step: 100 });
      api.number('sumUcap', {
        ...bounds('sumUcap'),
        step: 500,
        help: api.t('c40'),
      });

      api.group(api.t('c41'));
      api.number('ucap', { ...bounds('ucap'), step: 10, help: api.t('c42') });
      api.slider('actual', {
        ...bounds('actual'),
        min: 0,
        max: (v) => Math.max(Math.round(v.ucap * 1.6), Math.ceil(v.actual), 100),
        step: 1,
        decimals: 2,
        help: api.t('c43'),
      });
      api.number('rcp', {
        ...bounds('rcp'),
        step: 0.01,
        decimals: 2,
        help: api.t('c44'),
      });

      api.group(api.t('c6'));
      api.slider('intervals', {
        ...bounds('intervals'),
        min: 0,
        max: (v) => Math.max(1200, v.intervals),
        step: 1,
        help: api.t('c45'),
      });

      api.group('Bonus Performance Credit');
      api.number('scheduled', {
        ...bounds('scheduled'),
        step: 1,
        decimals: 2,
        help: api.t('c46'),
      });
      api.number('totalBonus', { ...bounds('totalBonus'), step: 100 });
      api.number('pool', {
        ...bounds('pool'),
        step: 1000000,
        help: api.t('c47'),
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
        if (v.intervals === 0) return api.t('c52');
        if (r.bonusMw > 0) {
          return api.t('c53', { p0: num(r.bonusMw, 2) })
            + api.t('c54', { p0: million(r.credit) });
        }
        if (r.short === 0) return api.t('c55');
        const share = r.revenue > 0
          ? api.t('c56', { p0: percent(r.revenueShare) })
          : '';
        return api.t('c57', { p0: money(r.oneInterval), p1: num(v.intervals, 0), p2: hoursText(r.hours), p3: million(r.charge), p4: share });
      });

      api.text((v, r) => {
        if (r.limitBinding) {
          return api.t('c58', { p0: million(r.uncapped), p1: million(r.charge) });
        }
        if (r.intervalsToRevenue === null || r.revenue <= 0) return '';
        return api.t('c59', { p0: num(r.intervalsToRevenue, 0), p1: num(r.intervalsToRevenue / 12, 0) })
          + api.t('c60', { p0: num(r.intervalsToLimit, 0) });
      });

      api.text((v, r) => {
        if (r.brCapped) return api.t('c61', { p0: num(r.rawBr, 4) });
        if (v.netImports < 0) return api.t('c62');
        return '';
      });

      api.table((v, r) => ({
        caption: api.t('c63'),
        columns: [api.t('c0'), api.t('c64'), api.t('c5')],
        rows: [
          [api.t('c65'), num(r.rate, 2), '$/MWh'],
          [api.t('c48'), num(r.perInterval, 2), api.t('c66')],
          ['Balancing Ratio', num(r.br, 4), ''],
          ['Expected Performance', num(r.expected, 2), 'MW'],
          [api.t('c50'), num(r.short, 2), 'MW'],
          [api.t('c51'), money(r.oneInterval), '$'],
          [api.t('c67'), r.fullOutageIntervals === null ? 'yok' : num(Math.ceil(r.fullOutageIntervals), 0), api.t('c18')],
          [api.t('c68'), num(r.nonCurtailment, 2), api.t('c66')],
          [api.t('c69'), money(r.uncapped), '$'],
          [api.t('c70'), money(r.limit), '$'],
          [api.t('c71'), money(r.revenue), '$'],
          [api.t('c3'), money(r.charge), '$'],
          ['Bonus Performance Credit', money(r.credit), '$'],
          [api.t('c72'), money(r.eventNet), '$'],
          { total: true, cells: [api.t('c73'), money(r.yearNet), '$'] },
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
          title: api.t('c74'),
          x: { label: api.t('c75'), format: (q) => num(q, 0) },
          y: { format: (value) => money(value) },
          series: [{ name: api.t('c76'), points: points.map((q) => [q, at(q).eventNet]) }],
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
          title: api.t('c77'),
          x: { label: api.t('c17'), format: (n) => num(n, 0) },
          y: { format: (value) => money(value) },
          series: [
            { name: api.t('c78'), points: points.map((n) => [n, owed(n)]) },
            { name: api.t('c71'), points: points.map((n) => [n, r.revenue]) },
            { name: api.t('c70'), points: points.map((n) => [n, r.limit]) },
          ],
          marker: v.intervals,
        };
      });

      api.note(api.t('c79'));
      api.note(api.t('c80'));
      api.note(api.t('c81'));
      api.note(api.t('c82'));
    },
  });
})();
