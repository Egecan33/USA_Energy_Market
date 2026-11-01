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
    // BEGIN LANGUAGE COPY
    // Presentation catalogue; compute inputs and results keep their original values.
    strings: {
      "en": {
        "c0": "Hour",
        "c1": "Volume",
        "c2": "Ratio",
        "c3": "Basis",
        "c4": "On",
        "c5": "Off",
        "c6": "expected",
        "c7": "Floor",
        "c8": "Capture",
        "c9": "Contract price K",
        "c10": "Actual generation",
        "c11": "{p0} must be a number.",
        "c12": "{p0} must be between {p1} and {p2} {p3}.",
        "c13": "Hour {p0} generation",
        "c14": "Hour {p0} hub price",
        "c15": "Hour {p0} node price",
        "c16": "Solar day, research-note example",
        "c17": "Generation 40% lower",
        "c18": "Hub −10, no floor",
        "c19": "Hub −10, zero floor",
        "c20": "No basis, hub = node",
        "c21": "One PPA, three outcomes",
        "c22": "undefined",
        "c23": "{p0}%",
        "c24": "costs",
        "c25": "Example: a solar plant, six sample hours and a 28 $/MWh contract. The numbers are illustrative.",
        "c26": "Contract",
        "c27": "Floor on hub price",
        "c28": "The floor applies only to the hub swap: the CFD uses max(Phub, floor) instead of Phub.",
        "c29": "A typical solar floor is zero. Ignored when the floor is off.",
        "c30": "Percentage of expected output, applied equally to every hour. The flat block and fixed profile remain based on expected generation.",
        "c31": "Hour {p0}",
        "c32": "Expected generation",
        "c33": "Hub price",
        "c34": "Node price",
        "c35": "No generation: $/MWh is undefined. The flat-block swap still settles, leaving the developer with {p0} $.",
        "c36": "The same {p0} $/MWh contract leaves the developer {p1} at the node, ",
        "c37": "{p0} at the hub and {p1} $/MWh with a flat block.",
        "c38": "Moving from node to hub {p0}. ",
        "c39": "Moving from hub to a flat block {p0}.",
        "c40": "Same day, three structures, {p0} MWh",
        "c41": "Structure",
        "c42": "Node sales, $",
        "c43": "Developer, $",
        "c44": "Buyer, $",
        "c45": "Node-settled",
        "c46": "Hub-settled, as generated",
        "c47": "Flat block",
        "c48": "node",
        "c49": "Shape",
        "c50": "Hourly inputs",
        "c51": "Generation, MWh",
        "c52": "Node, $/MWh",
        "c53": "Basis, $/MWh",
        "c54": "Total; average for prices",
        "c55": "Hourly prices and contract, $/MWh",
        "c56": "Node",
        "c57": "K, contract",
        "c58": "Generation-weighted basis is {p0}; the simple average is {p1} $/MWh.",
        "c59": "{p0} Basis widens in the hours with the most output, so a simple average understates the risk.",
        "c60": "Developer result by actual generation, $",
        "c61": "Actual generation, %",
        "c62": "With a swap fixed to the expected generation profile, the CFD would remain {p0} $, ",
        "c63": "leaving the developer {p0} $ ({p1} $/MWh). ",
        "c64": "This assumes prices do not move with generation. ",
        "c65": "If underproduction coincides with high prices, the seller pays the swap on MWh it did not generate.",
        "c66": "The floor does not bind in any hour at these prices.",
        "c67": "The floor binds in {p0} hours. It costs the developer {p1} $ under the as-generated structure.",
        "c68": "Shape and basis",
        "c69": "Metric",
        "c70": "Value",
        "c71": "Average hub price (ATC), $/MWh",
        "c72": "Capture price, $/MWh",
        "c73": "Capture rate",
        "c74": "Shape, $/MWh",
        "c75": "Generation-weighted basis, $/MWh",
        "c76": "Who bears the risk?",
        "c77": "Buyer",
        "c78": "Developer",
        "c79": "A positive CFD means the developer pays the buyer. The buyer column is the CFD; it excludes REC value and the buyer's retail bill.",
        "c80": "The flat block and fixed profile are shortened to six hours here. An actual VPPA settles monthly. ISOs do not define VPPAs; these structures come from legal and practitioner sources.",
        "c81": "adds"
      },
      "tr": {
        "c0": "Saat",
        "c1": "Hacim",
        "c2": "Oran",
        "c3": "Baz",
        "c4": "Var",
        "c5": "Yok",
        "c6": "beklenen",
        "c7": "Taban",
        "c8": "Yakalama",
        "c9": "Sözleşme fiyatı K",
        "c10": "Gerçekleşen üretim",
        "c11": "{p0} sayı olmalı.",
        "c12": "{p0} {p1} ile {p2} {p3} arasında olmalı.",
        "c13": "Saat {p0} üretimi",
        "c14": "Saat {p0} hub fiyatı",
        "c15": "Saat {p0} düğüm fiyatı",
        "c16": "Güneş günü, not örneği",
        "c17": "Üretim %40 düşük",
        "c18": "Hub −10, taban yok",
        "c19": "Hub −10, taban 0",
        "c20": "Baz yok, hub = düğüm",
        "c21": "Aynı PPA, üç sonuç",
        "c22": "tanımsız",
        "c23": "%{p0}",
        "c24": "götürüyor",
        "c25": "Örnek: güneş santrali, altı örnek saat, 28 $/MWh sözleşme. Sayılar temsilîdir.",
        "c26": "Sözleşme",
        "c27": "Hub fiyatına floor",
        "c28": "Floor yalnızca hub swap'ına uygulanır: CFD içinde Phub yerine max(Phub, taban) girer.",
        "c29": "Güneşte tipik değer 0. Floor kapalıyken dikkate alınmaz.",
        "c30": "Beklenen üretimin yüzdesi, her saat aynı oranda. Düz blok ve sabit profil beklenen üretime göre kalır.",
        "c31": "Saat {p0}",
        "c32": "Beklenen üretim",
        "c33": "Hub fiyatı",
        "c34": "Düğüm fiyatı",
        "c35": "Üretim yok, $/MWh sonucu tanımsız. Düz blokta swap yine uzlaşır: geliştiricinin sonucu {p0} $.",
        "c36": "Aynı {p0} $/MWh sözleşme geliştiriciye düğümde {p1}, ",
        "c37": "hub'da {p0}, düz blokta {p1} $/MWh bırakıyor.",
        "c38": "Düğümden hub'a geçiş {p0}. ",
        "c39": "Hub'dan düz bloğa geçiş {p0}.",
        "c40": "Aynı gün, üç yapı, {p0} MWh",
        "c41": "Yapı",
        "c42": "Düğümde satış, $",
        "c43": "Geliştirici, $",
        "c44": "Alıcı, $",
        "c45": "Düğümde uzlaşan",
        "c46": "Hub'da, üretime bağlı",
        "c47": "Düz blok",
        "c48": "düğüm",
        "c49": "Şekil",
        "c50": "Saat saat girdiler",
        "c51": "Üretim, MWh",
        "c52": "Düğüm, $/MWh",
        "c53": "Baz, $/MWh",
        "c54": "Toplam, fiyatta ortalama",
        "c55": "Saatlik fiyat ve sözleşme, $/MWh",
        "c56": "Düğüm",
        "c57": "K, sözleşme",
        "c58": "Üretim ağırlıklı baz {p0}, basit ortalama baz {p1} $/MWh.",
        "c59": "{p0} Baz üretimin yoğun olduğu saatlerde açılıyor, bu yüzden düz ortalama riski küçük gösterir.",
        "c60": "Gerçekleşen üretime göre geliştirici sonucu, $",
        "c61": "Gerçekleşen üretim, %",
        "c62": "Beklenen profilde sabit swap (fixed shape) olsaydı CFD {p0} $ kalır, ",
        "c63": "geliştirici {p0} $ alırdı ({p1} $/MWh). ",
        "c64": "Bu sonuç fiyatların üretimle birlikte oynamadığını varsayar. ",
        "c65": "Eksik üretim yüksek fiyatla gelirse satıcı üretmediği MWh için swap öder.",
        "c66": "Taban bu fiyatlarda hiçbir saatte bağlamıyor.",
        "c67": "Taban {p0} saatte bağlıyor. Üretime bağlı yapıda geliştiriciye maliyeti {p1} $.",
        "c68": "Şekil ve baz",
        "c69": "Ölçü",
        "c70": "Değer",
        "c71": "Ortalama hub fiyatı (ATC), $/MWh",
        "c72": "Yakalama fiyatı, $/MWh",
        "c73": "Yakalama oranı",
        "c74": "Şekil, $/MWh",
        "c75": "Baz, üretim ağırlıklı, $/MWh",
        "c76": "Riski kim taşıyor",
        "c77": "Alıcı",
        "c78": "Geliştirici",
        "c79": "CFD pozitifse geliştirici alıcıya öder. Alıcı sütunu CFD'dir; REC değeri ve alıcının kendi perakende faturası buna dahil değil.",
        "c80": "Düz blok ve sabit profil burada altı saate kısaltıldı. Gerçek VPPA aylık uzlaşır. Hiçbir ISO VPPA tanımlamaz, yapılar hukuk bürosu ve uygulamacı kaynaklarından alındı.",
        "c81": "getiriyor"
      }
    },
    // END LANGUAGE COPY
    id: 'ppa-sekil',
    title: 'Aynı PPA, üç sonuç',
    defaults: NOTE_EXAMPLE,
    compute,

    mount(el, api) {
      const { num, money } = api.format;
      const perMwh = (value) => (value === null ? api.t('c22') : num(value, 2));
      const percent = (value) => (value === null ? api.t('c22') : api.t('c23', { p0: num(value * 100, 1) }));
      const move = (value) => `${money(Math.abs(value))} $ ${value < 0 ? api.t('c24') : api.t('c81')}`;

      api.example(api.t('c25'));
      api.presets(PRESETS);

      api.group(api.t('c26'));
      api.number('K', {
        label: api.t('c9'),
        unit: LIMITS.K.unit,
        min: LIMITS.K.min,
        max: LIMITS.K.max,
        step: 0.01,
        decimals: 2,
      });
      api.choice('floorOn', {
        label: api.t('c27'),
        options: [
          { value: 'yok', label: api.t('c5') },
          { value: 'var', label: api.t('c4') },
        ],
        help: api.t('c28'),
      });
      api.number('floor', {
        label: api.t('c7'),
        unit: LIMITS.floor.unit,
        min: LIMITS.floor.min,
        max: LIMITS.floor.max,
        step: 0.01,
        decimals: 2,
        help: api.t('c29'),
      });

      api.group(api.t('c1'));
      api.slider('factor', {
        label: api.t('c10'),
        unit: LIMITS.factor.unit,
        min: LIMITS.factor.min,
        max: LIMITS.factor.max,
        step: 5,
        help: api.t('c30'),
      });

      for (const hour of HOURS) {
        api.group(api.t('c31', { p0: hour }));
        api.number(`q${hour}`, {
          label: api.t('c32'),
          unit: LIMITS.q.unit,
          min: LIMITS.q.min,
          max: LIMITS.q.max,
          step: 1,
        });
        api.number(`hub${hour}`, {
          label: api.t('c33'),
          unit: PRICE.unit,
          min: PRICE.min,
          max: PRICE.max,
          step: 0.01,
          decimals: 2,
        });
        api.number(`node${hour}`, {
          label: api.t('c34'),
          unit: PRICE.unit,
          min: PRICE.min,
          max: PRICE.max,
          step: 0.01,
          decimals: 2,
        });
      }

      api.text((v, r) => {
        if (r.actualMwh === 0) {
          return api.t('c35', { p0: money(r.flat.developer) });
        }
        return api.t('c36', { p0: num(r.K, 2), p1: num(r.nodeSettled.perMwh, 2) })
          + api.t('c37', { p0: num(r.hubSettled.perMwh, 2), p1: num(r.flat.perMwh, 2) });
      });

      api.text((v, r) => api.t('c38', { p0: move(r.basisStep) })
        + api.t('c39', { p0: move(r.shapeStep) }));

      api.table((v, r) => ({
        caption: api.t('c40', { p0: num(r.actualMwh, 0) }),
        columns: [api.t('c41'), api.t('c42'), 'CFD, $', api.t('c43'), '$/MWh', api.t('c44')],
        rows: [
          [api.t('c45'), r.nodeSettled],
          [api.t('c46'), r.hubSettled],
          [api.t('c47'), r.flat],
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
        caption: api.t('c50'),
        columns: [api.t('c0'), api.t('c51'), 'Hub, $/MWh', api.t('c52'), api.t('c53')],
        rows: [
          ...r.hours.map((one) => [
            api.t('c31', { p0: one.hour }),
            num(one.actual, 1),
            num(one.hub, 2),
            num(one.node, 2),
            num(one.basis, 2),
          ]),
          {
            total: true,
            cells: [api.t('c54'), num(r.actualMwh, 1), num(r.hubAverage, 2), num(r.nodeAverage, 2), num(r.simpleBasis, 2)],
          },
        ],
      }));

      api.chart((v, r) => ({
        type: 'line',
        title: api.t('c55'),
        x: { label: api.t('c0'), format: (hour) => num(hour, 0) },
        y: { format: (value) => num(value, 2) },
        series: [
          { name: api.t('c56'), points: r.hours.map((one) => [one.hour, one.node]) },
          { name: 'Hub', points: r.hours.map((one) => [one.hour, one.hub]) },
          { name: api.t('c57'), points: r.hours.map((one) => [one.hour, r.K]) },
        ],
      }));

      api.text((v, r) => {
        if (r.basis === null) return '';
        const lead = api.t('c58', { p0: num(r.basis, 2), p1: num(r.simpleBasis, 2) });
        return r.basis < r.simpleBasis
          ? api.t('c59', { p0: lead })
          : lead;
      });

      api.chart((v) => {
        const points = sweep(v.factor);
        const at = points.map((factor) => [factor, compute({ ...v, factor })]);
        return {
          type: 'line',
          title: api.t('c60'),
          x: { label: api.t('c61'), format: (factor) => num(factor, 0) },
          y: { format: (value) => money(value) },
          series: [
            { name: api.t('c45'), points: at.map(([x, r]) => [x, r.nodeSettled.developer]) },
            { name: api.t('c46'), points: at.map(([x, r]) => [x, r.hubSettled.developer]) },
            { name: api.t('c47'), points: at.map(([x, r]) => [x, r.flat.developer]) },
          ],
          marker: v.factor,
        };
      });

      api.text((v, r) => (r.factorPercent === 100
        ? ''
        : api.t('c62', { p0: money(r.fixed.cfd) })
          + api.t('c63', { p0: money(r.fixed.developer), p1: perMwh(r.fixed.perMwh) })
          + api.t('c64')
          + api.t('c65')));

      api.text((v, r) => {
        if (!r.floorActive) return '';
        if (!r.floorBinds) return api.t('c66');
        return api.t('c67', { p0: r.floorHours, p1: money(r.floorCost) });
      });

      api.table((v, r) => ({
        caption: api.t('c68'),
        columns: [api.t('c69'), api.t('c70')],
        rows: [
          [api.t('c71'), num(r.hubAverage, 2)],
          [api.t('c72'), perMwh(r.capture)],
          [api.t('c73'), percent(r.captureRate)],
          [api.t('c74'), perMwh(r.shape)],
          [api.t('c75'), perMwh(r.basis)],
        ],
      }));

      api.table(() => ({
        caption: api.t('c76'),
        columns: [api.t('c41'), api.t('c3'), api.t('c49'), api.t('c1')],
        rows: [
          [api.t('c45'), api.t('c77'), api.t('c77'), api.t('c77')],
          [api.t('c46'), api.t('c78'), api.t('c77'), api.t('c77')],
          [api.t('c47'), api.t('c78'), api.t('c78'), api.t('c78')],
        ],
      }));

      api.note(api.t('c79'));
      api.note(api.t('c80'));
    },
  });
})();
