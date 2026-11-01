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
    id: 'ftr-getirisi',
    title: 'FTR getirisi ve ödeme oranı',
    defaults: DEFAULTS,
    presets: PRESETS,
    compute,

    mount(el, api) {
      const { num, money } = api.format;
      const dollars = (value) => `${money(value)} $`;
      const gain = (value) => (value < 0 ? `${money(-value)} $ zarar` : `${money(value)} $ kâr`);
      const bounded = (label) => ({ label, unit: '$', min: -MAX_TARGET, max: MAX_TARGET, step: 100, decimals: 2 });
      const pool = (label) => ({ label, unit: '$', min: 0, max: MAX_TARGET, step: 100, decimals: 2 });

      api.example('Örnek: Aralık 2026, 50 MW on-peak FTR, 352 saat. Fiyatlar temsilîdir. Option fiyatı bu sayfanın varsayımıdır.');
      api.presets(PRESETS);

      api.group('Pozisyon');
      api.number('q', { label: 'Büyüklük', unit: 'MW', min: 0, max: 10000, step: 1 });
      api.number('hours', {
        label: 'Saat sayısı',
        unit: 'saat',
        min: 1,
        max: 8784,
        step: 1,
        help: 'Aralık 2026 on-peak 352 saat. 2026/27 yılı on-peak 4.096 saat.',
      });
      api.number('price', {
        label: 'Obligation müzayede fiyatı',
        unit: '$/MWh',
        min: -5000,
        max: 5000,
        step: 0.01,
        decimals: 2,
        help: 'Negatifse karşı akıştır, bedeli RTO sana öder.',
      });
      api.number('optionPrice', {
        label: 'Option müzayede fiyatı',
        unit: '$/MWh',
        min: 0,
        max: 5000,
        step: 0.01,
        decimals: 2,
        help: 'PJM verisinde aynı yolda obligation fiyatının altına inmiyor.',
      });

      api.group('Gerçekleşen fark, Csink − Csource');
      api.slider('spread', {
        label: 'Pozitif saatlerin ortalama farkı',
        unit: '$/MWh',
        min: 0,
        max: (v) => Math.max(30, v.spread * 2),
        step: 0.05,
        decimals: 2,
      });
      api.number('negHours', {
        label: 'Negatif saat sayısı',
        unit: 'saat',
        min: 0,
        max: 8784,
        step: 1,
        help: 'Option bu saatleri atlar, obligation öder.',
      });
      api.number('negSpread', {
        label: 'Negatif saatlerin ortalama farkı',
        unit: '$/MWh',
        min: -5000,
        max: 0,
        step: 0.01,
        decimals: 2,
      });

      api.group('Ödeme oranı');
      api.choice('rhoMode', {
        label: 'Oran nereden gelsin',
        options: [
          { value: 'manual', label: 'Elle gir' },
          { value: 'funding', label: 'Aşağıdaki fonlama saatinden' },
        ],
      });
      api.slider('rho', {
        label: 'Ödeme oranı ρ',
        unit: '0 ile 1 arası',
        min: 0,
        max: 1,
        step: 0.01,
        decimals: 2,
        help: 'Fonlama saatinden geliyorsa bu değer kullanılmaz.',
      });

      api.group('Fonlama, tek saat');
      api.number('cr', bounded('Day-ahead tıkanıklık geliri'));
      api.number('joa', {
        ...bounded('Day-ahead JOA değeri'),
        help: 'Yalnız day-ahead değeri girer. Real-time değeri balancing congestion tarafına gider.',
      });
      api.number('targetP', bounded('P net hedefi'));
      api.number('targetQ', bounded('Q net hedefi'));
      api.number('targetR', bounded('R net hedefi'));

      api.group('Ay sonu');
      api.number('excess', pool('Diğer saatlerin fazlası'));
      api.number('auctionSurplus', pool('ARR sonrası müzayede fazlası'));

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
        const source = v.rhoMode === 'funding' ? ', fonlama saatinden geldi' : '';
        return `ρ = ${num(r.rho, 4)}${source}. Obligation ${gain(r.obligation.profit)}, option ${gain(r.option.profit)}. `
          + `Tam fonlamada ${gain(r.obligation.profitFull)} ve ${gain(r.option.profitFull)} olurdu.`;
      });

      api.table((v, r) => {
        const { obligation: a, option: b } = r;
        return {
          caption: 'Aynı yol, iki sözleşme',
          columns: ['Kalem', 'Obligation', 'Option'],
          rows: [
            ['Müzayede bedeli, $/MW', num(v.hours * v.price, 2), num(v.hours * v.optionPrice, 2)],
            ['Alım maliyeti qHP, $', money(a.cost), money(b.cost)],
            ['Pozitif saat hedefi, $', money(a.positive), money(b.positive)],
            ['Negatif saat hedefi, $', money(a.negative), money(b.negative)],
            ['Toplam hedef, $', money(a.target), money(b.target)],
            ['ρ sonrası kredi, $', money(a.credit), money(b.credit)],
            ['Eksik ödeme, $', money(a.deficiency), money(b.deficiency)],
            ['Kâr, tam fonlama, $', money(a.profitFull), money(b.profitFull)],
            { total: true, cells: ['Kâr, ρ ile, $', money(a.profit), money(b.profit)] },
          ],
        };
      });

      api.text((v, r) => {
        const parts = [];
        if (r.obligation.breakEven !== null) parts.push(`obligation için ${num(r.obligation.breakEven, 2)}`);
        if (r.option.breakEven !== null) parts.push(`option için ${num(r.option.breakEven, 2)}`);
        if (!parts.length) return 'Başabaş yok: ρ sıfır ya da hiç pozitif saat kalmadı.';
        return `Başabaş için pozitif saatlerin ortalama farkı en az ${parts.join(', ')} $/MWh olmalı.`;
      });

      api.text((v, r) => (r.optionBelowObligation
        ? 'Dikkat: option fiyatı obligation fiyatının altında. PJM 2026/27 yıllık müzayedesinin 5.296 option satırında bu hiç görülmedi.'
        : ''));

      api.chart((v, r) => ({
        type: 'line',
        title: 'Ortalama farka göre kâr, $',
        x: { label: 'Ortalama fark, $/MWh', format: (x) => num(x, 2) },
        y: { format: (value) => money(value) },
        series: [
          { name: 'Obligation', points: r.curve.map(([x, value]) => [x, value]) },
          { name: 'Option', points: r.curve.map(([x, , value]) => [x, value]) },
        ],
        marker: r.meanSpread,
      }));

      api.note('Eğri her saatin farkını aynı miktar kaydırır. Negatif saatte obligation dolar başına tam öder, pozitif saatte yalnız ρ kadar alır. Saatlerin hepsi aynı taraftayken kırılma tam sıfırdadır ve ρ birden küçükken görünür.');

      api.table((v, r) => {
        const row = (name, cells) => [name, ...cells.map((value) => num(value, 2))];
        return {
          caption: 'Fonlama saati ve ay sonu, $',
          columns: ['Sahip', 'Hedef', 'Saatlik kredi', 'Eksik', 'Ay sonu tamamlama', 'Son durum'],
          rows: [
            ...r.funding.holders.map((holder) => row(holder.name, [
              holder.target, holder.credit, holder.deficiency, holder.topUp, holder.final,
            ])),
            {
              total: true,
              cells: row('Toplam', [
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
        if (f.positive === 0) return 'Pozitif hedef yok, oranlanacak bir ödeme de yok.';
        if (f.deficiency === 0) {
          return `Hedefler tam ödendi. Saat ${dollars(f.surplus)} fazla verdi, bu para ay sonu havuzuna gider.`;
        }
        const left = f.unpaid > 0
          ? `${dollars(f.unpaid)} sonraki aşamaya kalır. Yıl sonunda hâlâ ödenmezse FTR sahiplerine uplift olarak yazılır.`
          : `açık kapanır, ${dollars(f.carry)} ileri taşınır.`;
        return `Bu saatte ${dollars(f.deficiency)} eksik kaldı. Ay sonu havuzu ${dollars(f.pool)}, ${left}`;
      });

      api.note('Burada ρ dönem için tek orandır. PJM onu saatlik hesaplar ve sahibin net saatlik hedefine uygular. Fonlama saatindeki P, Q ve R, yukarıdaki pozisyondan ayrı örnek sahiplerdir.');
      api.note('Hesap PJM kuralıdır. NYISO\'da TCC tam ödenir ve açığı iletim sahipleri taşır. ERCOT ödemeyi tıkanıklık bileşeni değil, tüm Settlement Point Price farkı üzerinden yapar. PJM option\'ı yalnız bazı yollarda ve uzun vadeli olmayan müzayedelerde satar, MISO yalnız obligation sunar.');
      api.note('Gerçek ölçek: 2026/27 Annual Auction Round 4, Western Hub → DOM on-peak 63.753,42 $/MW-yıl, yani 4.096 saatte 15,56 $/MWh. PJM ödeme oranı 2024/25 için %98,8, 2025/26 için %100. Aylık ilk oran Mart 2025\'te %73,2\'ye indi.');

      // The runtime leaves the last results up when compute refuses an input. A refused input
      // must not sit beside numbers from the input before it, so they hide with the message.
      const problem = el.querySelector('.lab__problem');
      const outputs = el.querySelector('.lab__outputs');
      if (problem && outputs && typeof MutationObserver === 'function') {
        new MutationObserver(() => {
          outputs.hidden = !problem.hidden;
        }).observe(problem, { attributes: true, attributeFilter: ['hidden'] });
      }
    },
  });
})();
