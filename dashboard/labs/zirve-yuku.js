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
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Billing demand",
        "c1": "Apply",
        "c2": "Do not apply",
        "c3": "January",
        "c4": "March",
        "c5": "April",
        "c6": "June",
        "c7": "July",
        "c8": "October",
        "c9": "February",
        "c10": "May",
        "c11": "August",
        "c12": "September",
        "c13": "November",
        "c14": "December",
        "c15": "{p0} load must be between 0 and 2,000 MW.",
        "c16": "The curtailment level must be between 0 and 2,000 MW.",
        "c17": "The tariff must be between 0 and 50 $/kW-month.",
        "c18": "System 1CP must be between 1,000 and 200,000 MW.",
        "c19": "System 4CP must be between 1,000 and 200,000 MW.",
        "c20": "System 12CP must be between 1,000 and 200,000 MW.",
        "c21": "System 1CP is the annual maximum and cannot be below the system 4CP or 12CP averages.",
        "c22": "The system peak month must be one of the twelve months.",
        "c23": "The {p0} curtailment choice must be yes or no.",
        "c24": "The new large-load option must be on or off.",
        "c25": "The contract peak must be between 0 and 5,000 MW.",
        "c26": "NCP must be between 0 and 5,000 MW.",
        "c27": "June–September at 10 MW",
        "c28": "No curtailment",
        "c29": "Missed the August interval",
        "c30": "System peak in May",
        "c31": "New large load",
        "c32": "45 MW facility, 5 MW",
        "c33": "4CP, 12CP and peak curtailment",
        "c34": "Yes, curtailed",
        "c35": "No, missed it",
        "c36": "Example: the tariff is real (AEP Texas, 2026-09-29). Loads and system values are illustrative.",
        "c37": "Curtailment decision",
        "c38": "Curtailment level",
        "c39": "The customer falls to this level in curtailed intervals. Loads already below it do not change.",
        "c40": "{p0} peak",
        "c41": "Customer load",
        "c42": "Load during each month's system-peak interval.",
        "c43": "Tariff and system",
        "c44": "4CP tariff",
        "c45": "$/kW-month",
        "c46": "AEP Texas transmission service, Rider TCRF, 2026-09-29. Secondary service above 10 kW: 6.232736.",
        "c47": "System 4CP",
        "c48": "Assumed value; the divisor in the current tariff.",
        "c49": "System 12CP",
        "c50": "Assumed value. Setting it equal to 4CP leaves the tariff unchanged.",
        "c51": "System 1CP",
        "c52": "Assumed value. The annual maximum cannot be below the 4CP or 12CP averages.",
        "c53": "System peak month",
        "c54": "1CP is load in this month, not the maximum of the customer's series.",
        "c55": "New large load (as proposed)",
        "c56": "Minimum billing demand",
        "c57": "Proposed 25.193(d): the greatest of contract demand, NCP and 12CP. T&D World reports that the final rule counts 85% of contract demand; enter that share under Contract peak to see it.",
        "c58": "Contract peak",
        "c59": "NCP over the past year",
        "c60": "Non-coincident peak: the customer's own maximum load.",
        "c61": "$/kW-month",
        "c62": "1CP, PJM style",
        "c63": "4CP, current ERCOT",
        "c64": "12CP, ERCOT as proposed",
        "c65": "12CP with minimum billing demand",
        "c66": "Three billing demands, before and after curtailment",
        "c68": "Curtailed, MW",
        "c69": "Normal, $/year",
        "c70": "Curtailed, $/year",
        "c71": "Savings, $/year",
        "c72": "No peak is curtailed; all three bills stay at their normal levels.",
        "c73": "The curtailment level exceeds load in the selected months. Load is unchanged, so there are no savings.",
        "c74": "The tariff is zero; all three bills remain zero even when load falls.",
        "c75": "Curtailment cuts the annual 4CP bill by {p0} and the 12CP bill by {p1}. ",
        "c76": "In one counted interval, 1 MW is worth {p0} under 4CP and {p1} under 12CP.",
        "c77": "Switching to 12CP multiplies the curtailed customer's bill by {p0}. ",
        "c78": "Multiplying by the 4CP tariff would give {p0}. That overlooks the smaller divisor ",
        "c79": "and is wrong by {p0}.",
        "c80": "The customer's post-curtailment maximum is {p0} MW, but 1CP is {p1} MW. ",
        "c81": "While the system peak remains in {p0}, 1CP is load in that month.",
        "c82": "Minimum billing demand binds at {p0} MW; curtailment does not reduce this bill.",
        "c83": "Caution: NCP is the customer's own maximum demand and cannot be below the largest monthly load.",
        "c84": "Annual charge by curtailment level, $",
        "c85": "Curtailment level, MW",
        "c86": "A steeper curve means curtailment is more valuable. 4CP falls across four intervals; 12CP spreads those same four intervals across twelve.",
        "c87": "T&D World reports that the PUCT adopted 12CP (Project 58000) on 2026-12-17. No official text was found on ercot.com on 2026-12-28, and the PUCT order was not read. The formulas here follow the proposal, §25.192(b)(2)-(4). The tariff in force on 2026-12-28 still bills on 4CP.",
        "c88": "This year's peaks determine next year's fixed charge. The 4CP interval is 15 minutes; the 12CP interval is 30 minutes. This model uses one load for both. 16 TAC 25.192(d) excludes wholesale storage load from the 4CP allocation. The 1CP row illustrates PJM's method at the same cost; it is not a PJM tariff.",
        "c89": "January",
        "c90": "February",
        "c91": "March",
        "c92": "April",
        "c93": "May",
        "c94": "June",
        "c95": "July",
        "c96": "August",
        "c97": "September",
        "c98": "October",
        "c99": "November",
        "c100": "December",
        "c101": "D_{peak}",
        "c102": "CP_{sys}"
      },
      "tr": {
        "c0": "Belirleyici",
        "c1": "Uygula",
        "c2": "Uygulama",
        "c3": "Ocak",
        "c4": "Mart",
        "c5": "Nisan",
        "c6": "Haziran",
        "c7": "Temmuz",
        "c8": "Ekim",
        "c9": "Şubat",
        "c10": "Mayıs",
        "c11": "Ağustos",
        "c12": "Eylül",
        "c13": "Kasım",
        "c14": "Aralık",
        "c15": "{p0} yükü 0 ile 2.000 MW arasında olmalı.",
        "c16": "Kesinti seviyesi 0 ile 2.000 MW arasında olmalı.",
        "c17": "Tarife 0 ile 50 $/kW-ay arasında olmalı.",
        "c18": "Sistem 1CP 1.000 ile 200.000 MW arasında olmalı.",
        "c19": "Sistem 4CP 1.000 ile 200.000 MW arasında olmalı.",
        "c20": "Sistem 12CP 1.000 ile 200.000 MW arasında olmalı.",
        "c21": "Sistem 1CP yılın en yükseğidir, sistem 4CP ve 12CP ortalamalarının altında kalamaz.",
        "c22": "Sistem zirvesi ayı on iki aydan biri olmalı.",
        "c23": "{p0} kesinti seçimi evet ya da hayır olmalı.",
        "c24": "Yeni büyük yük seçimi açık ya da kapalı olmalı.",
        "c25": "Sözleşme zirvesi 0 ile 5.000 MW arasında olmalı.",
        "c26": "NCP 0 ile 5.000 MW arasında olmalı.",
        "c27": "Haziran-eylül 10 MW",
        "c28": "Kesinti yok",
        "c29": "Ağustos aralığı kaçtı",
        "c30": "Sistem zirvesi mayısta",
        "c31": "Yeni büyük yük",
        "c32": "45 MW tesis, 5 MW",
        "c33": "4CP, 12CP ve zirve kesintisi",
        "c34": "Evet, kesti",
        "c35": "Hayır, kaçtı",
        "c36": "Örnek: tarife gerçek (AEP Texas, 2026-09-29). Yükler ve sistem değerleri örnek için seçildi.",
        "c37": "Kesinti kararı",
        "c38": "Kesinti seviyesi",
        "c39": "Kesilen aralıkta müşteri bu seviyeye iner. Yük zaten altındaysa değişmez.",
        "c40": "{p0} zirvesi",
        "c41": "Müşterinin yükü",
        "c42": "Her ay, sistemin o ayki zirve aralığındaki yük.",
        "c43": "Tarife ve sistem",
        "c44": "4CP tarifesi",
        "c45": "$/kW-ay",
        "c46": "AEP Texas iletim hizmeti, Rider TCRF, 2026-09-29. 10 kW üstü secondary 6,232736.",
        "c47": "Sistem 4CP",
        "c48": "Varsayım. Tarifenin bugünkü bölenidir.",
        "c49": "Sistem 12CP",
        "c50": "Varsayım. 4CP ile eşitlersen tarife değişmez.",
        "c51": "Sistem 1CP",
        "c52": "Varsayım. Yılın tek zirvesi, 4CP ve 12CP ortalamalarının altında kalamaz.",
        "c53": "Sistem zirvesi ayı",
        "c54": "1CP bu aydaki yüktür, serinin en yükseği değil.",
        "c55": "Yeni büyük yük (öneri metnine göre)",
        "c56": "Asgari belirleyici",
        "c57": "Önerilen 25.193(d): sözleşme, NCP ve 12CP içinden en büyüğü. T&D World nihai kuralın sözleşmenin %85'ini saydığını yazıyor; o durumu görmek için bu payı Sözleşme zirvesi alanına gir.",
        "c58": "Sözleşme zirvesi",
        "c59": "Son bir yılın NCP değeri",
        "c60": "Non-coincident peak: müşterinin kendi en yüksek yükü.",
        "c61": "\\$/kW-ay",
        "c62": "1CP, PJM biçimi",
        "c63": "4CP, ERCOT bugün",
        "c64": "12CP, ERCOT öneri metni",
        "c65": "12CP, asgari belirleyiciyle",
        "c66": "Üç belirleyici, kesintiden önce ve sonra",
        "c68": "Kesintili, MW",
        "c69": "Normal, $/yıl",
        "c70": "Kesintili, $/yıl",
        "c71": "Tasarruf, $/yıl",
        "c72": "Hiçbir zirvede kesinti yok, üç fatura da normal halinde.",
        "c73": "Kesinti seviyesi seçilen aylardaki yükün üstünde. Yük değişmiyor, tasarruf yok.",
        "c74": "Tarife sıfır, yük düşse de üç fatura sıfır kalıyor.",
        "c75": "Kesinti 4CP faturasını yılda {p0} düşürüyor, 12CP faturasını {p1}. ",
        "c76": "Sayılan bir aralıkta 1 MW, 4CP'de {p0}, 12CP'de {p1} eder.",
        "c77": "Kesintili müşterinin faturası 12CP'ye geçince {p0} katına çıkıyor. ",
        "c78": "4CP tarifesiyle çarpsaydın {p0} bulurdun. Bu, bölenin küçüldüğünü atlar ",
        "c79": "ve {p0} yanılır.",
        "c80": "Kesintiden sonra serinin en yükseği {p0} MW, ama 1CP {p1} MW. ",
        "c81": "1CP, sistem zirvesi {p0} ayında kaldıkça o ayın yüküdür.",
        "c82": "Asgari belirleyici {p0} MW'ta bağlıyor, kesinti bu faturayı hiç düşürmüyor.",
        "c83": "Dikkat: NCP müşterinin kendi en yüksek yüküdür, aylık yüklerin en yükseğinden düşük olamaz.",
        "c84": "Kesinti seviyesine göre yıllık bedel, $",
        "c85": "Kesinti seviyesi, MW",
        "c86": "Eğri ne kadar dikse kesinti o kadar değerli. 4CP dört aralıkta iner, 12CP aynı dört aralığı on ikiye böler.",
        "c87": "T&D World, PUCT'un 12CP'yi (Project 58000) 2026-12-17'de kabul ettiğini yazıyor. 2026-12-28'de ercot.com'da resmi bir metin bulunamadı, PUCT emri de okunmadı. Buradaki formüller öneri metnini izler, §25.192(b)(2)-(4). 2026-12-28'de yürürlükteki tarife hâlâ 4CP ile faturalar.",
        "c88": "Bu yılın zirveleri gelecek yılın sabit bedelini belirler. 4CP aralığı 15 dakika, 12CP aralığı 30 dakikadır, burada ikisi için tek yük kullanılır. 16 TAC 25.192(d), wholesale storage load payını 4CP dışında tutar. 1CP satırı PJM yöntemini aynı maliyetle gösterir, PJM tarifesi değildir.",
        "c89": "ocak",
        "c90": "şubat",
        "c91": "mart",
        "c92": "nisan",
        "c93": "mayıs",
        "c94": "haziran",
        "c95": "temmuz",
        "c96": "ağustos",
        "c97": "eylül",
        "c98": "ekim",
        "c99": "kasım",
        "c100": "aralık",
        "c101": "D_{zirve}",
        "c102": "CP_{sis}"
      }
    },
    // END LANGUAGE COPY
    id: 'zirve-yuku',
    title: '4CP, 12CP ve zirve kesintisi',
    defaults: DEFAULTS,
    presets: PRESETS,
    compute,
    sweep,

    mount(el, api) {
      const { num, money } = api.format;
      const dollars = (value) => `$${money(value)}`;
      const yesNo = [{ value: 'yes', label: api.t('c34') }, { value: 'no', label: api.t('c35') }];

      api.example(api.t('c36'));
      api.presets(PRESETS);

      api.group(api.t('c37'));
      api.slider('curtailTo', {
        label: api.t('c38'),
        unit: 'MW',
        min: 0,
        max: (v) => Math.max(100, ...sweep(v)),
        step: 1,
        help: api.t('c39'),
      });
      for (const month of SUMMER) {
        api.choice(`hit${month}`, { label: api.t('c40', { p0: MONTHS[month] }), options: yesNo });
      }

      api.group(api.t('c41'));
      for (let i = 0; i < MONTH_COUNT; i += 1) {
        api.number(`m${i}`, {
          label: MONTHS[i],
          unit: 'MW',
          min: LIMITS.load.min,
          max: LIMITS.load.max,
          step: 1,
          help: i === 0 ? api.t('c42') : undefined,
        });
      }

      api.group(api.t('c43'));
      api.number('rate', {
        label: api.t('c44'),
        unit: api.t('c45'),
        min: LIMITS.rate.min,
        max: LIMITS.rate.max,
        step: 0.000001,
        decimals: 6,
        help: api.t('c46'),
      });
      api.number('sys4', {
        label: api.t('c47'),
        unit: 'MW',
        min: LIMITS.system.min,
        max: LIMITS.system.max,
        step: 100,
        help: api.t('c48'),
      });
      api.number('sys12', {
        label: api.t('c49'),
        unit: 'MW',
        min: LIMITS.system.min,
        max: LIMITS.system.max,
        step: 100,
        help: api.t('c50'),
      });
      api.number('sys1', {
        label: api.t('c51'),
        unit: 'MW',
        min: LIMITS.system.min,
        max: LIMITS.system.max,
        step: 100,
        help: api.t('c52'),
      });
      api.choice('peakMonth', {
        label: api.t('c53'),
        options: MONTHS.map((name, i) => ({ value: String(i), label: name })),
        help: api.t('c54'),
      });

      api.group(api.t('c55'));
      api.choice('largeLoad', {
        label: api.t('c56'),
        options: [{ value: 'off', label: api.t('c2') }, { value: 'on', label: api.t('c1') }],
        help: api.t('c57'),
      });
      api.number('contractMw', {
        label: api.t('c58'),
        unit: 'MW',
        min: LIMITS.contract.min,
        max: LIMITS.contract.max,
        step: 1,
      });
      api.number('ncpMw', {
        label: api.t('c59'),
        unit: 'MW',
        min: LIMITS.contract.min,
        max: LIMITS.contract.max,
        step: 1,
        help: api.t('c60'),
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
          row(api.t('c62'), r.rates.one, r.cp.one.normal, r.cp.one.curtailed, r.bills.one),
          row(api.t('c63'), r.rates.four, r.cp.four.normal, r.cp.four.curtailed, r.bills.four),
          row(api.t('c64'), r.rates.twelve, r.cp.twelve.normal, r.cp.twelve.curtailed, r.bills.twelve),
        ];
        if (r.floor) rows.push(row(api.t('c65'), r.rates.twelve, r.floor.normalMw, r.floor.curtailedMw, r.floor));
        return {
          caption: api.t('c66'),
          columns: [api.t('c0'), 'Normal, MW', api.t('c68'), api.t('c45'), api.t('c69'), api.t('c70'), api.t('c71')],
          rows,
        };
      });

      api.text((v, r) => {
        if (r.hits === 0) return api.t('c72');
        if (!r.cutBites) return api.t('c73');
        if (v.rate === 0) return api.t('c74');
        return api.t('c75', { p0: dollars(r.bills.four.saving), p1: dollars(r.bills.twelve.saving) })
          + api.t('c76', { p0: dollars(r.perInterval.four), p1: dollars(r.perInterval.twelve) });
      });

      api.text((v, r) => {
        if (r.rise === null || r.hits === 0 || v.sys4 === v.sys12) return '';
        return api.t('c77', { p0: num(r.rise, 2) })
          + api.t('c78', { p0: dollars(r.sameRateTwelve) })
          + api.t('c79', { p0: dollars(Math.abs(r.bills.twelve.curtailed.annual - r.sameRateTwelve)) });
      });

      api.text((v, r) => (r.cp.one.curtailed < r.seriesMax
        ? api.t('c80', { p0: num(r.seriesMax, 2), p1: num(r.cp.one.curtailed, 2) })
          + api.t('c81', { p0: MONTHS[Number(v.peakMonth)].toLowerCase() })
        : ''));

      api.text((v, r) => (r.floor && r.floor.saving === 0 && r.hits > 0
        ? api.t('c82', { p0: num(r.floor.curtailedMw, 2) })
        : ''));

      api.text((v, r) => (r.ncpLow
        ? api.t('c83')
        : ''));

      api.chart((v) => {
        const levels = sweep(v);
        const at = levels.map((level) => [level, compute({ ...v, curtailTo: level })]);
        const twelve = (r) => (r.floor ? r.floor.curtailed.annual : r.bills.twelve.curtailed.annual);
        return {
          type: 'line',
          title: api.t('c84'),
          x: { label: api.t('c85'), format: (level) => num(level, 0) },
          y: { format: dollars },
          series: [
            { name: api.t('c63'), points: at.map(([level, r]) => [level, r.bills.four.curtailed.annual]) },
            { name: v.largeLoad === 'on' ? api.t('c65') : api.t('c64'), points: at.map(([level, r]) => [level, twelve(r)]) },
            { name: api.t('c62'), points: at.map(([level, r]) => [level, r.bills.one.curtailed.annual]) },
          ],
          marker: v.curtailTo,
        };
      });

      api.note(api.t('c86'));
      api.note(api.t('c87'));
      api.note(api.t('c88'));
    },
  });
})();
