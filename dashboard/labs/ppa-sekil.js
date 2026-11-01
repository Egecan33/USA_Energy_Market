// One PPA price under three settlement structures.
// Formulas and numbers: research note 14-calc-ftr-virtuals-hedging.md, Calculations 23, 24 and
// 25, and the q5 code output. 18-verification-calc-b.md changes none of them.
// Sign: CFD is positive when the developer pays the buyer.
(function () {
  'use strict';

  const HOURS = [1, 2, 3, 4, 5, 6];
  const T = HOURS.length;

  // $10,000 clears the $9,000 hub spike note 14 quotes from ERCOT in August 2019.
  const PRICE = { min: -1000, max: 10000, unit: '$/MWh' };
  const LIMITS = {
    K: { min: 0, max: 300, unit: '$/MWh', name: 'Sözleşme fiyatı K' },
    factor: { min: 0, max: 150, unit: '%', name: 'Gerçekleşen üretim' },
    floor: { min: -200, max: 300, unit: '$/MWh', name: 'Taban' },
    q: { min: 0, max: 1000, unit: 'MWh' },
  };

  const plain = (value) => String(value).replace('-', '−');

  function check(value, limit, name) {
    if (typeof value !== 'number' || !Number.isFinite(value)) {
      throw new Error(`${name} sayı olmalı.`);
    }
    if (value < limit.min || value > limit.max) {
      throw new Error(`${name} ${plain(limit.min)} ile ${plain(limit.max)} ${limit.unit} arasında olmalı.`);
    }
  }

  const sum = (list, pick) => list.reduce((total, item) => total + pick(item), 0);
  // Null means undefined, so the page can say so instead of showing NaN.
  const ratio = (top, bottom) => (bottom === 0 ? null : top / bottom);
  const rate = (capture, average) => (capture === null || average <= 0 ? null : capture / average);

  function readHours(inputs, factor) {
    return HOURS.map((hour) => {
      const q = inputs[`q${hour}`];
      const hub = inputs[`hub${hour}`];
      const node = inputs[`node${hour}`];
      check(q, LIMITS.q, `Saat ${hour} üretimi`);
      check(hub, PRICE, `Saat ${hour} hub fiyatı`);
      check(node, PRICE, `Saat ${hour} düğüm fiyatı`);
      return { hour, q, hub, node, actual: q * factor, basis: node - hub };
    });
  }

  function compute(inputs) {
    const factorPercent = inputs.factor === undefined ? 100 : inputs.factor;
    const { K } = inputs;
    check(K, LIMITS.K, LIMITS.K.name);
    check(factorPercent, LIMITS.factor, LIMITS.factor.name);

    const floorActive = inputs.floorOn === 'var';
    if (floorActive) check(inputs.floor, LIMITS.floor, LIMITS.floor.name);
    const swapPrice = (hub) => (floorActive ? Math.max(hub, inputs.floor) : hub);

    const hours = readHours(inputs, factorPercent / 100);
    const expectedMwh = sum(hours, (one) => one.q);
    const actualMwh = sum(hours, (one) => one.actual);
    const hatQ = expectedMwh / T;

    // What the developer sells at its node, and what the same MWh would fetch at the hub.
    const nodeRevenue = sum(hours, (one) => one.actual * one.node);
    const hubRevenue = sum(hours, (one) => one.actual * one.hub);
    const swapRevenue = sum(hours, (one) => one.actual * swapPrice(one.hub));
    const swapPriceSum = sum(hours, (one) => swapPrice(one.hub));

    const settle = (cfd) => {
      const developer = nodeRevenue - cfd;
      return { cfd, buyer: cfd, developer, perMwh: ratio(developer, actualMwh) };
    };
    const contractValue = actualMwh * K;
    const nodeSettled = settle(nodeRevenue - contractValue);
    const hubSettled = settle(swapRevenue - contractValue);
    const flat = settle(hatQ * (swapPriceSum - T * K));
    const fixed = settle(sum(hours, (one) => one.q * (swapPrice(one.hub) - K)));

    const profileHub = sum(hours, (one) => one.q * one.hub);
    const profileNode = sum(hours, (one) => one.q * one.node);
    const hubAverage = sum(hours, (one) => one.hub) / T;
    const nodeAverage = sum(hours, (one) => one.node) / T;
    const capture = ratio(profileHub, expectedMwh);
    const nodeCapture = ratio(profileNode, expectedMwh);

    return {
      K,
      factorPercent,
      floorActive,
      hours,
      expectedMwh,
      actualMwh,
      hatQ,
      hubRevenue,
      nodeRevenue,
      swapRevenue,
      swapPriceSum,
      contractValue,
      nodeSettled,
      hubSettled,
      flat,
      fixed,
      profileHub,
      hubAverage,
      nodeAverage,
      capture,
      nodeCapture,
      captureRate: rate(capture, hubAverage),
      shape: capture === null ? null : capture - hubAverage,
      basis: capture === null ? null : nodeCapture - capture,
      basisTotal: nodeRevenue - hubRevenue,
      simpleBasis: nodeAverage - hubAverage,
      basisStep: hubSettled.developer - nodeSettled.developer,
      shapeStep: flat.developer - hubSettled.developer,
      floorBinds: floorActive && hours.some((one) => one.hub < inputs.floor),
      floorHours: floorActive ? hours.filter((one) => one.hub < inputs.floor).length : 0,
      floorCost: swapRevenue - hubRevenue,
    };
  }

  const NOTE_EXAMPLE = {
    K: 28,
    floorOn: 'yok',
    floor: 0,
    factor: 100,
    q1: 20,
    hub1: 32,
    node1: 30,
    q2: 70,
    hub2: 22,
    node2: 14,
    q3: 90,
    hub3: 14,
    node3: -6,
    q4: 70,
    hub4: 20,
    node4: 8,
    q5: 20,
    hub5: 48,
    node5: 44,
    q6: 0,
    hub6: 70,
    node6: 70,
  };

  const PRESETS = [
    { label: 'Güneş günü, not örneği', values: NOTE_EXAMPLE },
    { label: 'Üretim %40 düşük', values: { ...NOTE_EXAMPLE, factor: 60 } },
    { label: 'Hub −10, taban yok', values: { ...NOTE_EXAMPLE, hub3: -10 } },
    { label: 'Hub −10, taban 0', values: { ...NOTE_EXAMPLE, hub3: -10, floorOn: 'var' } },
    {
      label: 'Baz yok, hub = düğüm',
      values: { ...NOTE_EXAMPLE, node1: 32, node2: 22, node3: 14, node4: 20, node5: 48 },
    },
  ];

  function sweep(factor) {
    const points = [];
    for (let percent = 0; percent <= LIMITS.factor.max; percent += 5) points.push(percent);
    points.push(factor);
    return [...new Set(points)].sort((a, b) => a - b);
  }

  KB.registerLab({
    id: 'ppa-sekil',
    title: 'Aynı PPA, üç sonuç',
    defaults: NOTE_EXAMPLE,
    compute,

    mount(el, api) {
      const { num, money } = api.format;
      const perMwh = (value) => (value === null ? 'tanımsız' : num(value, 2));
      const percent = (value) => (value === null ? 'tanımsız' : `%${num(value * 100, 1)}`);
      const move = (value) => `${money(Math.abs(value))} $ ${value < 0 ? 'götürüyor' : 'getiriyor'}`;

      api.example('Örnek: güneş santrali, altı örnek saat, 28 $/MWh sözleşme. Sayılar temsilîdir.');
      api.presets(PRESETS);

      api.group('Sözleşme');
      api.number('K', {
        label: 'Sözleşme fiyatı K',
        unit: LIMITS.K.unit,
        min: LIMITS.K.min,
        max: LIMITS.K.max,
        step: 0.01,
        decimals: 2,
      });
      api.choice('floorOn', {
        label: 'Hub fiyatına floor',
        options: [
          { value: 'yok', label: 'Yok' },
          { value: 'var', label: 'Var' },
        ],
        help: 'Floor yalnızca hub swap\'ına uygulanır: CFD içinde Phub yerine max(Phub, taban) girer.',
      });
      api.number('floor', {
        label: 'Taban',
        unit: LIMITS.floor.unit,
        min: LIMITS.floor.min,
        max: LIMITS.floor.max,
        step: 0.01,
        decimals: 2,
        help: 'Güneşte tipik değer 0. Floor kapalıyken dikkate alınmaz.',
      });

      api.group('Hacim');
      api.slider('factor', {
        label: 'Gerçekleşen üretim',
        unit: LIMITS.factor.unit,
        min: LIMITS.factor.min,
        max: LIMITS.factor.max,
        step: 5,
        help: 'Beklenen üretimin yüzdesi, her saat aynı oranda. Düz blok ve sabit profil beklenen üretime göre kalır.',
      });

      for (const hour of HOURS) {
        api.group(`Saat ${hour}`);
        api.number(`q${hour}`, {
          label: 'Beklenen üretim',
          unit: LIMITS.q.unit,
          min: LIMITS.q.min,
          max: LIMITS.q.max,
          step: 1,
        });
        api.number(`hub${hour}`, {
          label: 'Hub fiyatı',
          unit: PRICE.unit,
          min: PRICE.min,
          max: PRICE.max,
          step: 0.01,
          decimals: 2,
        });
        api.number(`node${hour}`, {
          label: 'Düğüm fiyatı',
          unit: PRICE.unit,
          min: PRICE.min,
          max: PRICE.max,
          step: 0.01,
          decimals: 2,
        });
      }

      api.text((v, r) => {
        if (r.actualMwh === 0) {
          return `Üretim yok, $/MWh sonucu tanımsız. Düz blokta swap yine uzlaşır: geliştiricinin sonucu ${money(r.flat.developer)} $.`;
        }
        return `Aynı ${num(r.K, 2)} $/MWh sözleşme geliştiriciye düğümde ${num(r.nodeSettled.perMwh, 2)}, `
          + `hub'da ${num(r.hubSettled.perMwh, 2)}, düz blokta ${num(r.flat.perMwh, 2)} $/MWh bırakıyor.`;
      });

      api.text((v, r) => `Düğümden hub'a geçiş ${move(r.basisStep)}. `
        + `Hub'dan düz bloğa geçiş ${move(r.shapeStep)}.`);

      api.table((v, r) => ({
        caption: `Aynı gün, üç yapı, ${num(r.actualMwh, 0)} MWh`,
        columns: ['Yapı', 'Düğümde satış, $', 'CFD, $', 'Geliştirici, $', '$/MWh', 'Alıcı, $'],
        rows: [
          ['Düğümde uzlaşan', r.nodeSettled],
          ['Hub\'da, üretime bağlı', r.hubSettled],
          ['Düz blok', r.flat],
        ].map(([name, one]) => [
          name,
          money(r.nodeRevenue),
          money(one.cfd),
          money(one.developer),
          perMwh(one.perMwh),
          money(one.buyer),
        ]),
      }));

      api.formula((v, r, tex) => {
        const signed = (value) => (value < 0 ? `(${tex(value)})` : tex(value));
        const terms = (pick) => r.hours
          .map((one) => String.raw`${tex(one.actual)} \times ${signed(pick(one))}`)
          .join(' + ');
        const swap = r.floorActive ? String.raw`\max(P^{H}, \underline{P})` : 'P^{H}';
        const lines = [];
        if (r.factorPercent !== 100) {
          lines.push(String.raw`q = q^{\text{beklenen}} \times \%${tex(r.factorPercent)}`);
        }
        lines.push(
          String.raw`\sum q\,P^{n} = ${terms((one) => one.node)} = ${tex(r.nodeRevenue)}\ \text{\$}`,
          String.raw`R^{\text{düğüm}} = \sum q \times K = ${tex(r.actualMwh)} \times ${tex(r.K)} = ${tex(r.nodeSettled.developer)}\ \text{\$}`,
          String.raw`\sum q\,${swap} = ${terms((one) => (r.floorActive ? Math.max(one.hub, v.floor) : one.hub))} = ${tex(r.swapRevenue)}\ \text{\$}`,
          String.raw`CFD^{\text{hub}} = \sum q\,(${swap} - K) = ${tex(r.swapRevenue)} - ${tex(r.contractValue)} = ${tex(r.hubSettled.cfd)}\ \text{\$}`,
          String.raw`R^{\text{hub}} = ${tex(r.nodeRevenue)} - ${signed(r.hubSettled.cfd)} = ${tex(r.hubSettled.developer)}\ \text{\$}`,
          String.raw`\hat q = ${tex(r.expectedMwh)} / ${T} = ${tex(r.hatQ)}\ \text{MW}`,
          String.raw`CFD^{\text{blok}} = \hat q \sum (${swap} - K) = ${tex(r.hatQ)} \times (${tex(r.swapPriceSum)} - ${tex(T * r.K)}) = ${tex(r.flat.cfd)}\ \text{\$}`,
          String.raw`R^{\text{blok}} = ${tex(r.nodeRevenue)} - ${signed(r.flat.cfd)} = ${tex(r.flat.developer)}\ \text{\$}`,
        );
        if (r.factorPercent !== 100) {
          lines.push(String.raw`R^{\text{sabit}} = ${tex(r.nodeRevenue)} - ${signed(r.fixed.cfd)} = ${tex(r.fixed.developer)}\ \text{\$}`);
        }
        if (r.capture !== null) {
          lines.push(
            String.raw`\text{Yakalama} = ${tex(r.profileHub)} / ${tex(r.expectedMwh)} = ${tex(r.capture, 2)}\ \text{\$/MWh}`,
            String.raw`\text{Şekil} = ${tex(r.capture, 2)} - ${tex(r.hubAverage, 2)} = ${tex(r.shape, 2)}\ \text{\$/MWh}`,
          );
        }
        if (r.captureRate !== null) {
          lines.push(String.raw`\text{Oran} = ${tex(r.capture, 2)} / ${tex(r.hubAverage, 2)} = \%${tex(r.captureRate * 100, 1)}`);
        }
        return lines;
      });

      api.table((v, r) => ({
        caption: 'Saat saat girdiler',
        columns: ['Saat', 'Üretim, MWh', 'Hub, $/MWh', 'Düğüm, $/MWh', 'Baz, $/MWh'],
        rows: [
          ...r.hours.map((one) => [
            `Saat ${one.hour}`,
            num(one.actual, 1),
            num(one.hub, 2),
            num(one.node, 2),
            num(one.basis, 2),
          ]),
          {
            total: true,
            cells: ['Toplam, fiyatta ortalama', num(r.actualMwh, 1), num(r.hubAverage, 2), num(r.nodeAverage, 2), num(r.simpleBasis, 2)],
          },
        ],
      }));

      api.chart((v, r) => ({
        type: 'line',
        title: 'Saatlik fiyat ve sözleşme, $/MWh',
        x: { label: 'Saat', format: (hour) => num(hour, 0) },
        y: { format: (value) => num(value, 2) },
        series: [
          { name: 'Düğüm', points: r.hours.map((one) => [one.hour, one.node]) },
          { name: 'Hub', points: r.hours.map((one) => [one.hour, one.hub]) },
          { name: 'K, sözleşme', points: r.hours.map((one) => [one.hour, r.K]) },
        ],
      }));

      api.text((v, r) => {
        if (r.basis === null) return '';
        const lead = `Üretim ağırlıklı baz ${num(r.basis, 2)}, basit ortalama baz ${num(r.simpleBasis, 2)} $/MWh.`;
        return r.basis < r.simpleBasis
          ? `${lead} Baz üretimin yoğun olduğu saatlerde açılıyor, bu yüzden düz ortalama riski küçük gösterir.`
          : lead;
      });

      api.chart((v) => {
        const points = sweep(v.factor);
        const at = points.map((factor) => [factor, compute({ ...v, factor })]);
        return {
          type: 'line',
          title: 'Gerçekleşen üretime göre geliştirici sonucu, $',
          x: { label: 'Gerçekleşen üretim, %', format: (factor) => num(factor, 0) },
          y: { format: (value) => money(value) },
          series: [
            { name: 'Düğümde uzlaşan', points: at.map(([x, r]) => [x, r.nodeSettled.developer]) },
            { name: 'Hub\'da, üretime bağlı', points: at.map(([x, r]) => [x, r.hubSettled.developer]) },
            { name: 'Düz blok', points: at.map(([x, r]) => [x, r.flat.developer]) },
          ],
          marker: v.factor,
        };
      });

      api.text((v, r) => (r.factorPercent === 100
        ? ''
        : `Beklenen profilde sabit swap (fixed shape) olsaydı CFD ${money(r.fixed.cfd)} $ kalır, `
          + `geliştirici ${money(r.fixed.developer)} $ alırdı (${perMwh(r.fixed.perMwh)} $/MWh). `
          + 'Bu sonuç fiyatların üretimle birlikte oynamadığını varsayar. '
          + 'Eksik üretim yüksek fiyatla gelirse satıcı üretmediği MWh için swap öder.'));

      api.text((v, r) => {
        if (!r.floorActive) return '';
        if (!r.floorBinds) return 'Taban bu fiyatlarda hiçbir saatte bağlamıyor.';
        return `Taban ${r.floorHours} saatte bağlıyor. Üretime bağlı yapıda geliştiriciye maliyeti ${money(r.floorCost)} $.`;
      });

      api.table((v, r) => ({
        caption: 'Şekil ve baz',
        columns: ['Ölçü', 'Değer'],
        rows: [
          ['Ortalama hub fiyatı (ATC), $/MWh', num(r.hubAverage, 2)],
          ['Yakalama fiyatı, $/MWh', perMwh(r.capture)],
          ['Yakalama oranı', percent(r.captureRate)],
          ['Şekil, $/MWh', perMwh(r.shape)],
          ['Baz, üretim ağırlıklı, $/MWh', perMwh(r.basis)],
        ],
      }));

      api.table(() => ({
        caption: 'Riski kim taşıyor',
        columns: ['Yapı', 'Baz', 'Şekil', 'Hacim'],
        rows: [
          ['Düğümde uzlaşan', 'Alıcı', 'Alıcı', 'Alıcı'],
          ['Hub\'da, üretime bağlı', 'Geliştirici', 'Alıcı', 'Alıcı'],
          ['Düz blok', 'Geliştirici', 'Geliştirici', 'Geliştirici'],
        ],
      }));

      api.note('CFD pozitifse geliştirici alıcıya öder. Alıcı sütunu CFD\'dir; REC değeri ve alıcının kendi perakende faturası buna dahil değil.');
      api.note('Düz blok ve sabit profil burada altı saate kısaltıldı. Gerçek VPPA aylık uzlaşır. Hiçbir ISO VPPA tanımlamaz, yapılar hukuk bürosu ve uygulamacı kaynaklarından alındı.');
    },
  });
})();
