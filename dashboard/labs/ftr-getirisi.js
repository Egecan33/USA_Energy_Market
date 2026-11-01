// FTR payoff, obligation against option, and the PJM payout ratio.
// Formulas and numbers: research note 14-calc-ftr-virtuals-hedging.md, Calculations 2 and 8.
// Correction applied: 18-verification-calc-b.md C15d, only the day-ahead JOA value enters A.
//
// An option takes max(spread, 0) hour by hour, so one mean spread cannot price it: the mean
// nets away exactly the hours the option skips. The inputs therefore split the term into hours
// with a positive spread and hours with a negative one. With no negative hours the result is
// the note's single-mean example.
(function () {
  'use strict';

  const MAX_TARGET = 1e9;

  // [key, label, unit, min, max]
  const RULES = [
    ['q', 'Pozisyon büyüklüğü', 'MW', 0, 10000],
    ['price', 'Obligation fiyatı', '$/MWh', -5000, 5000],
    ['optionPrice', 'Option fiyatı', '$/MWh', 0, 5000],
    ['spread', 'Pozitif saatlerin ortalama farkı', '$/MWh', 0, 5000],
    ['negSpread', 'Negatif saatlerin ortalama farkı', '$/MWh', -5000, 0],
    ['rho', 'Ödeme oranı', '', 0, 1],
    ['cr', 'Day-ahead tıkanıklık geliri', '$', -MAX_TARGET, MAX_TARGET],
    ['joa', 'Day-ahead JOA değeri', '$', -MAX_TARGET, MAX_TARGET],
    ['targetP', 'P hedefi', '$', -MAX_TARGET, MAX_TARGET],
    ['targetQ', 'Q hedefi', '$', -MAX_TARGET, MAX_TARGET],
    ['targetR', 'R hedefi', '$', -MAX_TARGET, MAX_TARGET],
    ['excess', 'Diğer saatlerin fazlası', '$', 0, MAX_TARGET],
    ['auctionSurplus', 'ARR sonrası müzayede fazlası', '$', 0, MAX_TARGET],
  ];

  const shown = (value) => String(value).replace('.', ',');

  function inRange(value, [, label, unit, min, max]) {
    if (!Number.isFinite(value)) throw new Error(`${label} bir sayı olmalı.`);
    if (value < min || value > max) {
      const suffix = unit ? ` ${unit}` : '';
      throw new Error(`${label} ${shown(min)} ile ${shown(max)}${suffix} arasında olmalı. Girilen: ${shown(value)}.`);
    }
  }

  function wholeHours(value, label, min, max) {
    if (!Number.isFinite(value)) throw new Error(`${label} bir sayı olmalı.`);
    if (!Number.isInteger(value)) throw new Error(`${label} tam sayı olmalı. Girilen: ${shown(value)}.`);
    if (value < min || value > max) {
      throw new Error(`${label} ${min} ile ${max} saat arasında olmalı. Girilen: ${value}.`);
    }
  }

  function validate(v) {
    RULES.forEach((rule) => inRange(v[rule[0]], rule));
    wholeHours(v.hours, 'Saat sayısı', 1, 8784);
    wholeHours(v.negHours, 'Negatif saat sayısı', 0, v.hours);
    if (v.rhoMode !== 'manual' && v.rhoMode !== 'funding') {
      throw new Error('Ödeme oranı kaynağı elle veya fonlama hesabı olmalı.');
    }
  }

  // Negative targets are paid in full, so rho reaches the positive part only.
  function leg(positive, negative, cost, rho) {
    const target = positive + negative;
    const credit = rho * positive + negative;
    return {
      positive,
      negative,
      target,
      credit,
      cost,
      deficiency: target - credit,
      profitFull: target - cost,
      profit: credit - cost,
    };
  }

  // shift moves every hour's spread by the same amount. The chart sweeps it.
  function position(v, rho, shift) {
    const groups = [[v.hours - v.negHours, v.spread + shift], [v.negHours, v.negSpread + shift]];
    const above = groups.reduce((sum, [hours, spread]) => sum + hours * Math.max(spread, 0), 0);
    const below = groups.reduce((sum, [hours, spread]) => sum + hours * Math.min(spread, 0), 0);
    const positive = v.q * above;
    const negative = v.q * below + 0;
    return {
      obligation: leg(positive, negative, v.q * v.hours * v.price, rho),
      option: leg(positive, 0, v.q * v.hours * v.optionPrice, rho),
    };
  }

  // Mean spread the positive hours must reach, holding the negative hours where they are.
  function breakEven(v, rho, price, payingHours) {
    const hoursUp = v.hours - v.negHours;
    if (rho === 0 || hoursUp === 0) return null;
    const needed = (v.hours * price - payingHours) / (rho * hoursUp);
    return Math.max(needed, 0);
  }

  function funding(v) {
    const targets = [['P', v.targetP], ['Q', v.targetQ], ['R', v.targetR]];
    const positive = targets.reduce((sum, [, value]) => sum + Math.max(value, 0), 0);
    const negative = targets.reduce((sum, [, value]) => sum + Math.min(value, 0), 0);
    const available = v.cr + v.joa - negative;
    const rho = positive > 0 ? Math.min(1, Math.max(available, 0) / positive) : 1;

    const hourly = targets.map(([name, target]) => {
      const credit = target > 0 ? rho * target : target;
      return { name, target, credit, deficiency: target - credit };
    });
    const deficiency = hourly.reduce((sum, holder) => sum + holder.deficiency, 0);

    const pool = v.excess + v.auctionSurplus;
    const paid = Math.min(pool, deficiency);
    const holders = hourly.map((holder) => {
      const topUp = deficiency > 0 ? (paid * holder.deficiency) / deficiency : 0;
      return { ...holder, topUp, final: holder.credit + topUp };
    });

    return {
      available,
      positive,
      negative,
      rho,
      holders,
      deficiency,
      surplus: Math.max(available - positive, 0),
      pool,
      paid,
      unpaid: deficiency - paid,
      carry: pool - paid,
    };
  }

  // [mean spread, obligation profit, option profit], with every kink as an exact point.
  function curve(v, meanSpread, rho) {
    const span = Math.max(10, 2 * Math.abs(meanSpread), 2 * Math.abs(v.price), 2 * Math.abs(v.optionPrice));
    const steps = 48;
    const xs = [meanSpread, 0, meanSpread - v.spread, meanSpread - v.negSpread];
    for (let i = 0; i <= steps; i += 1) xs.push(-span + (2 * span * i) / steps);
    return [...new Set(xs)]
      .filter((x) => Math.abs(x) <= span)
      .sort((a, b) => a - b)
      .map((x) => {
        const at = position(v, rho, x - meanSpread);
        return [x, at.obligation.profit, at.option.profit];
      });
  }

  function compute(v) {
    validate(v);
    const fund = funding(v);
    const rho = v.rhoMode === 'funding' ? fund.rho : v.rho;
    const hoursUp = v.hours - v.negHours;
    const meanSpread = (hoursUp * v.spread + v.negHours * v.negSpread) / v.hours;
    const { obligation, option } = position(v, rho, 0);
    return {
      rho,
      hoursUp,
      meanSpread,
      obligation: { ...obligation, breakEven: breakEven(v, rho, v.price, v.negHours * v.negSpread) },
      option: { ...option, breakEven: breakEven(v, rho, v.optionPrice, 0) },
      optionBelowObligation: v.optionPrice < v.price,
      funding: fund,
      curve: curve(v, meanSpread, rho),
    };
  }

  // Size and hours sit here too, so the first preset really restores the example.
  const NOTE_POSITION = {
    q: 50,
    hours: 352,
    price: 4.2,
    optionPrice: 4.9,
    spread: 6.35,
    negHours: 0,
    negSpread: -2.4,
    rho: 0.95,
    rhoMode: 'manual',
  };

  const PRESETS = [
    { label: 'Temel örnek', values: NOTE_POSITION },
    { label: 'Aynı ortalama, 72 saat negatif', values: { ...NOTE_POSITION, spread: 8.6, negHours: 72 } },
    {
      label: 'Tıkanıklık ters döndü',
      values: { ...NOTE_POSITION, spread: 0.8, negHours: 200, negSpread: -3, rho: 1 },
    },
    {
      label: 'Karşı akış, fiyat negatif',
      values: { ...NOTE_POSITION, price: -4.2, spread: 0, negHours: 352, negSpread: -3 },
    },
    { label: 'Oran fonlamadan gelsin', values: { ...NOTE_POSITION, rhoMode: 'funding' } },
  ];

  const DEFAULTS = {
    ...NOTE_POSITION,
    cr: 24000,
    joa: 0,
    targetP: 24000,
    targetQ: 10000,
    targetR: -4000,
    excess: 3500,
    auctionSurplus: 1000,
  };

  KB.registerLab({
    errorNumberLocale: 'tr',
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "hours",
        "c1": "Item",
        "c2": "Total",
        "c3": "Position",
        "c4": "Holder",
        "c5": "Target",
        "c6": "Shortfall",
        "c7": "pool",
        "c8": "Position size",
        "c9": "Obligation price",
        "c10": "Option price",
        "c11": "Average spread in positive hours",
        "c12": "Average spread in negative hours",
        "c13": "Payout ratio",
        "c14": "Day-ahead congestion revenue",
        "c15": "Day-ahead JOA value",
        "c16": "P target",
        "c17": "Q target",
        "c18": "R target",
        "c19": "Surplus from other hours",
        "c20": "Auction surplus after ARR allocation",
        "c21": "{p0} must be a number.",
        "c22": "{p0} must be between {p1} and {p2}{p3}. Entered: {p4}.",
        "c23": "{p0} must be an integer. Entered: {p1}.",
        "c24": "{p0} must be between {p1} and {p2} hours. Entered: {p3}.",
        "c25": "Number of hours",
        "c26": "Number of negative hours",
        "c27": "The payout ratio must come from manual input or the funding calculation.",
        "c28": "Base example",
        "c29": "Same average, 72 negative hours",
        "c30": "Congestion reverses",
        "c31": "Counterflow, negative price",
        "c32": "Use the funding ratio",
        "c33": "FTR returns and payout ratio",
        "c34": "{p0} $ loss",
        "c35": "{p0} $ profit",
        "c36": "Example: December 2026, 50 MW on-peak FTR, 352 hours. Prices are illustrative. The option price is an assumption for this page.",
        "c37": "Size",
        "c38": "December 2026 has 352 on-peak hours. The 2026/27 year has 4,096 on-peak hours.",
        "c39": "Obligation auction price",
        "c40": "A negative price means counterflow: the RTO pays you to hold it.",
        "c41": "Option auction price",
        "c42": "In the PJM data it never falls below the obligation price for the same path.",
        "c43": "Realized spread, Csink − Csource",
        "c44": "The option skips these hours; the obligation pays.",
        "c45": "Ratio source",
        "c46": "Enter manually",
        "c47": "From the funding hour below",
        "c48": "Payout ratio ρ",
        "c49": "Between 0 and 1",
        "c50": "Ignored when the ratio comes from the funding hour.",
        "c51": "Funding, one hour",
        "c52": "Only the day-ahead value enters here. The real-time value goes to balancing congestion.",
        "c53": "P net target",
        "c54": "Q net target",
        "c55": "R net target",
        "c56": "Month end",
        "c57": "Unpaid",
        "c58": ", from the funding hour",
        "c59": "With full funding, the results would be {p0} and {p1}.",
        "c60": "Same path, two contracts",
        "c61": "Auction charge, $/MW",
        "c62": "Purchase cost qHP, $",
        "c63": "Positive-hour target, $",
        "c64": "Negative-hour target, $",
        "c65": "Total target, $",
        "c66": "Credit after ρ, $",
        "c67": "Payment shortfall, $",
        "c68": "Profit, full funding, $",
        "c69": "Profit, with ρ, $",
        "c70": "{p0} for the obligation",
        "c71": "{p0} for the option",
        "c72": "No break-even: ρ is zero or no positive hours remain.",
        "c73": "To break even, the average positive-hour spread must be at least {p0} $/MWh.",
        "c74": "Caution: the option price is below the obligation price. This did not occur in any of the 5,296 option rows in PJM's 2026/27 annual auction.",
        "c75": "Profit by average spread, $",
        "c76": "Average spread, $/MWh",
        "c77": "The curve shifts every hourly spread by the same amount. In negative hours the obligation pays in full; in positive hours it receives only the fraction ρ. When all hours have the same sign, the kink is exactly at zero and appears when ρ is below one.",
        "c78": "Funding hour and month end, $",
        "c79": "Hourly credit",
        "c80": "Month-end top-up",
        "c81": "Final amount",
        "c82": "No positive targets; there is no payment to prorate.",
        "c83": "Targets were paid in full. The hour produced a {p0} surplus for the month-end pool.",
        "c84": "{p0} remains for the next stage. Any amount still unpaid at year end is charged as uplift to FTR holders.",
        "c85": "the shortfall closes and {p0} carries forward.",
        "c86": "This hour has a {p0} shortfall. The month-end pool is {p1}; {p2}",
        "c87": "Here ρ is one ratio for the entire period. PJM calculates it hourly and applies it to each holder's net hourly target. P, Q and R in the funding hour are separate example holders, independent of the position above.",
        "c88": "This calculation uses PJM rules. NYISO TCCs are paid in full, with transmission owners covering the shortfall. ERCOT pays the full Settlement Point Price spread rather than just its congestion component. PJM sells options only on certain paths and outside long-term auctions; MISO offers obligations only.",
        "c89": "Real-world scale: 2026/27 Annual Auction Round 4, Western Hub → DOM on-peak: 63,753.42 $/MW-year, or 15.56 $/MWh across 4,096 hours. PJM's payout ratio was 98.8% for 2024/25 and 100% for 2025/26. The initial monthly ratio fell to 73.2% in March 2025."
      },
      "tr": {
        "c0": "saat",
        "c1": "Kalem",
        "c2": "Toplam",
        "c3": "Pozisyon",
        "c4": "Sahip",
        "c5": "Hedef",
        "c6": "Eksik",
        "c7": "havuz",
        "c8": "Pozisyon büyüklüğü",
        "c9": "Obligation fiyatı",
        "c10": "Option fiyatı",
        "c11": "Pozitif saatlerin ortalama farkı",
        "c12": "Negatif saatlerin ortalama farkı",
        "c13": "Ödeme oranı",
        "c14": "Day-ahead tıkanıklık geliri",
        "c15": "Day-ahead JOA değeri",
        "c16": "P hedefi",
        "c17": "Q hedefi",
        "c18": "R hedefi",
        "c19": "Diğer saatlerin fazlası",
        "c20": "ARR sonrası müzayede fazlası",
        "c21": "{p0} bir sayı olmalı.",
        "c22": "{p0} {p1} ile {p2}{p3} arasında olmalı. Girilen: {p4}.",
        "c23": "{p0} tam sayı olmalı. Girilen: {p1}.",
        "c24": "{p0} {p1} ile {p2} saat arasında olmalı. Girilen: {p3}.",
        "c25": "Saat sayısı",
        "c26": "Negatif saat sayısı",
        "c27": "Ödeme oranı kaynağı elle veya fonlama hesabı olmalı.",
        "c28": "Temel örnek",
        "c29": "Aynı ortalama, 72 saat negatif",
        "c30": "Tıkanıklık ters döndü",
        "c31": "Karşı akış, fiyat negatif",
        "c32": "Oran fonlamadan gelsin",
        "c33": "FTR getirisi ve ödeme oranı",
        "c34": "{p0} $ zarar",
        "c35": "{p0} $ kâr",
        "c36": "Örnek: Aralık 2026, 50 MW on-peak FTR, 352 saat. Fiyatlar temsilîdir. Option fiyatı bu sayfanın varsayımıdır.",
        "c37": "Büyüklük",
        "c38": "Aralık 2026 on-peak 352 saat. 2026/27 yılı on-peak 4.096 saat.",
        "c39": "Obligation müzayede fiyatı",
        "c40": "Negatifse karşı akıştır, bedeli RTO sana öder.",
        "c41": "Option müzayede fiyatı",
        "c42": "PJM verisinde aynı yolda obligation fiyatının altına inmiyor.",
        "c43": "Gerçekleşen fark, Csink − Csource",
        "c44": "Option bu saatleri atlar, obligation öder.",
        "c45": "Oran nereden gelsin",
        "c46": "Elle gir",
        "c47": "Aşağıdaki fonlama saatinden",
        "c48": "Ödeme oranı ρ",
        "c49": "0 ile 1 arası",
        "c50": "Fonlama saatinden geliyorsa bu değer kullanılmaz.",
        "c51": "Fonlama, tek saat",
        "c52": "Yalnız day-ahead değeri girer. Real-time değeri balancing congestion tarafına gider.",
        "c53": "P net hedefi",
        "c54": "Q net hedefi",
        "c55": "R net hedefi",
        "c56": "Ay sonu",
        "c57": "Ödenmeyen",
        "c58": ", fonlama saatinden geldi",
        "c59": "Tam fonlamada {p0} ve {p1} olurdu.",
        "c60": "Aynı yol, iki sözleşme",
        "c61": "Müzayede bedeli, $/MW",
        "c62": "Alım maliyeti qHP, $",
        "c63": "Pozitif saat hedefi, $",
        "c64": "Negatif saat hedefi, $",
        "c65": "Toplam hedef, $",
        "c66": "ρ sonrası kredi, $",
        "c67": "Eksik ödeme, $",
        "c68": "Kâr, tam fonlama, $",
        "c69": "Kâr, ρ ile, $",
        "c70": "obligation için {p0}",
        "c71": "option için {p0}",
        "c72": "Başabaş yok: ρ sıfır ya da hiç pozitif saat kalmadı.",
        "c73": "Başabaş için pozitif saatlerin ortalama farkı en az {p0} $/MWh olmalı.",
        "c74": "Dikkat: option fiyatı obligation fiyatının altında. PJM 2026/27 yıllık müzayedesinin 5.296 option satırında bu hiç görülmedi.",
        "c75": "Ortalama farka göre kâr, $",
        "c76": "Ortalama fark, $/MWh",
        "c77": "Eğri her saatin farkını aynı miktar kaydırır. Negatif saatte obligation dolar başına tam öder, pozitif saatte yalnız ρ kadar alır. Saatlerin hepsi aynı taraftayken kırılma tam sıfırdadır ve ρ birden küçükken görünür.",
        "c78": "Fonlama saati ve ay sonu, $",
        "c79": "Saatlik kredi",
        "c80": "Ay sonu tamamlama",
        "c81": "Son durum",
        "c82": "Pozitif hedef yok, oranlanacak bir ödeme de yok.",
        "c83": "Hedefler tam ödendi. Saat {p0} fazla verdi, bu para ay sonu havuzuna gider.",
        "c84": "{p0} sonraki aşamaya kalır. Yıl sonunda hâlâ ödenmezse FTR sahiplerine uplift olarak yazılır.",
        "c85": "açık kapanır, {p0} ileri taşınır.",
        "c86": "Bu saatte {p0} eksik kaldı. Ay sonu havuzu {p1}, {p2}",
        "c87": "Burada ρ dönem için tek orandır. PJM onu saatlik hesaplar ve sahibin net saatlik hedefine uygular. Fonlama saatindeki P, Q ve R, yukarıdaki pozisyondan ayrı örnek sahiplerdir.",
        "c88": "Hesap PJM kuralıdır. NYISO'da TCC tam ödenir ve açığı iletim sahipleri taşır. ERCOT ödemeyi tıkanıklık bileşeni değil, tüm Settlement Point Price farkı üzerinden yapar. PJM option'ı yalnız bazı yollarda ve uzun vadeli olmayan müzayedelerde satar, MISO yalnız obligation sunar.",
        "c89": "Gerçek ölçek: 2026/27 Annual Auction Round 4, Western Hub → DOM on-peak 63.753,42 $/MW-yıl, yani 4.096 saatte 15,56 $/MWh. PJM ödeme oranı 2024/25 için %98,8, 2025/26 için %100. Aylık ilk oran Mart 2025'te %73,2'ye indi."
      }
    },
    // END LANGUAGE COPY
    id: 'ftr-getirisi',
    title: 'FTR getirisi ve ödeme oranı',
    defaults: DEFAULTS,
    presets: PRESETS,
    compute,

    mount(el, api) {
      const { num, money } = api.format;
      const dollars = (value) => `${money(value)} $`;
      const gain = (value) => (value < 0 ? api.t('c34', { p0: money(-value) }) : api.t('c35', { p0: money(value) }));
      const bounded = (label) => ({ label, unit: '$', min: -MAX_TARGET, max: MAX_TARGET, step: 100, decimals: 2 });
      const pool = (label) => ({ label, unit: '$', min: 0, max: MAX_TARGET, step: 100, decimals: 2 });

      api.example(api.t('c36'));
      api.presets(PRESETS);

      api.group(api.t('c3'));
      api.number('q', { label: api.t('c37'), unit: 'MW', min: 0, max: 10000, step: 1 });
      api.number('hours', {
        label: api.t('c25'),
        unit: api.t('c0'),
        min: 1,
        max: 8784,
        step: 1,
        help: api.t('c38'),
      });
      api.number('price', {
        label: api.t('c39'),
        unit: '$/MWh',
        min: -5000,
        max: 5000,
        step: 0.01,
        decimals: 2,
        help: api.t('c40'),
      });
      api.number('optionPrice', {
        label: api.t('c41'),
        unit: '$/MWh',
        min: 0,
        max: 5000,
        step: 0.01,
        decimals: 2,
        help: api.t('c42'),
      });

      api.group(api.t('c43'));
      api.slider('spread', {
        label: api.t('c11'),
        unit: '$/MWh',
        min: 0,
        max: (v) => Math.max(30, v.spread * 2),
        step: 0.05,
        decimals: 2,
      });
      api.number('negHours', {
        label: api.t('c26'),
        unit: api.t('c0'),
        min: 0,
        max: 8784,
        step: 1,
        help: api.t('c44'),
      });
      api.number('negSpread', {
        label: api.t('c12'),
        unit: '$/MWh',
        min: -5000,
        max: 0,
        step: 0.01,
        decimals: 2,
      });

      api.group(api.t('c13'));
      api.choice('rhoMode', {
        label: api.t('c45'),
        options: [
          { value: 'manual', label: api.t('c46') },
          { value: 'funding', label: api.t('c47') },
        ],
      });
      api.slider('rho', {
        label: api.t('c48'),
        unit: api.t('c49'),
        min: 0,
        max: 1,
        step: 0.01,
        decimals: 2,
        help: api.t('c50'),
      });

      api.group(api.t('c51'));
      api.number('cr', bounded(api.t('c14')));
      api.number('joa', {
        ...bounded(api.t('c15')),
        help: api.t('c52'),
      });
      api.number('targetP', bounded(api.t('c53')));
      api.number('targetQ', bounded(api.t('c54')));
      api.number('targetR', bounded(api.t('c55')));

      api.group(api.t('c56'));
      api.number('excess', pool(api.t('c19')));
      api.number('auctionSurplus', pool(api.t('c20')));

      // Inputs print with every digit they carry, so a line can be multiplied out by hand.
      const places = (value) => {
        for (let digits = 0; digits < 4; digits += 1) {
          if (Number(value.toFixed(digits)) === value) return digits;
        }
        return 4;
      };

      api.formula((v, r, tex) => {
        const size = (value) => tex(value, places(value));
        const price = (value) => tex(value, Math.max(2, places(value)));
        const f = r.funding;
        return [
          String.raw`TA^{obl} = q\,(H_{+}\bar S_{+} + H_{-}\bar S_{-})`,
          String.raw`= ${size(v.q)} \times (${size(r.hoursUp)} \times ${price(v.spread)} + ${size(v.negHours)} \times (${price(v.negSpread)})) = ${tex(r.obligation.target, 2)}\ \text{\$}`,
          String.raw`TA^{opt} = q\,H_{+}\bar S_{+}`,
          String.raw`= ${size(v.q)} \times ${size(r.hoursUp)} \times ${price(v.spread)} = ${tex(r.option.target, 2)}\ \text{\$}`,
          String.raw`\Pi^{obl} = \rho\,TA^{+} + TA^{-} - qHP`,
          String.raw`= ${tex(r.rho, 4)} \times ${tex(r.obligation.positive, 2)} + (${tex(r.obligation.negative, 2)})`,
          String.raw`- ${size(v.q)} \times ${size(v.hours)} \times (${price(v.price)}) = ${tex(r.obligation.profit, 2)}\ \text{\$}`,
          String.raw`\Pi^{opt} = \rho\,TA^{+} - qHP`,
          String.raw`= ${tex(r.rho, 4)} \times ${tex(r.option.positive, 2)} - ${size(v.q)} \times ${size(v.hours)} \times ${price(v.optionPrice)} = ${tex(r.option.profit, 2)}\ \text{\$}`,
          String.raw`A = CR + JOA - \sum_{TA<0} TA`,
          String.raw`= ${tex(v.cr, 2)} + (${tex(v.joa, 2)}) - (${tex(f.negative, 2)}) = ${tex(f.available, 2)}\ \text{\$}`,
          String.raw`\rho = \min\!\left(1,\ \frac{\max(A,0)}{\sum_{TA>0} TA}\right)`,
          String.raw`= \min\!\left(1,\ \frac{${tex(Math.max(f.available, 0), 2)}}{${tex(f.positive, 2)}}\right) = ${tex(f.rho, 4)}`,
          String.raw`\text{Ödenmeyen} = D - \min(\text{havuz},\,D)`,
          String.raw`= ${tex(f.deficiency, 2)} - \min(${tex(f.pool, 2)},\ ${tex(f.deficiency, 2)}) = ${tex(f.unpaid, 2)}\ \text{\$}`,
        ];
      });

      api.text((v, r) => {
        const source = v.rhoMode === 'funding' ? api.t('c58') : '';
        return `ρ = ${num(r.rho, 4)}${source}. Obligation ${gain(r.obligation.profit)}, option ${gain(r.option.profit)}. `
          + api.t('c59', { p0: gain(r.obligation.profitFull), p1: gain(r.option.profitFull) });
      });

      api.table((v, r) => {
        const { obligation: a, option: b } = r;
        return {
          caption: api.t('c60'),
          columns: [api.t('c1'), 'Obligation', 'Option'],
          rows: [
            [api.t('c61'), num(v.hours * v.price, 2), num(v.hours * v.optionPrice, 2)],
            [api.t('c62'), money(a.cost), money(b.cost)],
            [api.t('c63'), money(a.positive), money(b.positive)],
            [api.t('c64'), money(a.negative), money(b.negative)],
            [api.t('c65'), money(a.target), money(b.target)],
            [api.t('c66'), money(a.credit), money(b.credit)],
            [api.t('c67'), money(a.deficiency), money(b.deficiency)],
            [api.t('c68'), money(a.profitFull), money(b.profitFull)],
            { total: true, cells: [api.t('c69'), money(a.profit), money(b.profit)] },
          ],
        };
      });

      api.text((v, r) => {
        const parts = [];
        if (r.obligation.breakEven !== null) parts.push(api.t('c70', { p0: num(r.obligation.breakEven, 2) }));
        if (r.option.breakEven !== null) parts.push(api.t('c71', { p0: num(r.option.breakEven, 2) }));
        if (!parts.length) return api.t('c72');
        return api.t('c73', { p0: parts.join(', ') });
      });

      api.text((v, r) => (r.optionBelowObligation
        ? api.t('c74')
        : ''));

      api.chart((v, r) => ({
        type: 'line',
        title: api.t('c75'),
        x: { label: api.t('c76'), format: (x) => num(x, 2) },
        y: { format: (value) => money(value) },
        series: [
          { name: 'Obligation', points: r.curve.map(([x, value]) => [x, value]) },
          { name: 'Option', points: r.curve.map(([x, , value]) => [x, value]) },
        ],
        marker: r.meanSpread,
      }));

      api.note(api.t('c77'));

      api.table((v, r) => {
        const row = (name, cells) => [name, ...cells.map((value) => num(value, 2))];
        return {
          caption: api.t('c78'),
          columns: [api.t('c4'), api.t('c5'), api.t('c79'), api.t('c6'), api.t('c80'), api.t('c81')],
          rows: [
            ...r.funding.holders.map((holder) => row(holder.name, [
              holder.target, holder.credit, holder.deficiency, holder.topUp, holder.final,
            ])),
            {
              total: true,
              cells: row(api.t('c2'), [
                r.funding.holders.reduce((sum, holder) => sum + holder.target, 0),
                r.funding.holders.reduce((sum, holder) => sum + holder.credit, 0),
                r.funding.deficiency,
                r.funding.paid,
                r.funding.holders.reduce((sum, holder) => sum + holder.final, 0),
              ]),
            },
          ],
        };
      });

      api.text((v, r) => {
        const f = r.funding;
        if (f.positive === 0) return api.t('c82');
        if (f.deficiency === 0) {
          return api.t('c83', { p0: dollars(f.surplus) });
        }
        const left = f.unpaid > 0
          ? api.t('c84', { p0: dollars(f.unpaid) })
          : api.t('c85', { p0: dollars(f.carry) });
        return api.t('c86', { p0: dollars(f.deficiency), p1: dollars(f.pool), p2: left });
      });

      api.note(api.t('c87'));
      api.note(api.t('c88'));
      api.note(api.t('c89'));

      // The runtime leaves the last results up when compute refuses an input. A refused input
      // must not sit beside numbers from the input before it, so they hide with the message.
      const problem = el.querySelector('.lab__problem');
      const outputs = el.querySelector('.lab__outputs');
      if (problem && outputs && typeof MutationObserver === 'function') {
        const observer = new MutationObserver(() => {
          outputs.hidden = !problem.hidden;
        });
        observer.observe(problem, { attributes: true, attributeFilter: ['hidden'] });
        api.onCleanup(() => observer.disconnect());
      }
    },
  });
})();
