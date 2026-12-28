import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes folder:
//   10-calc-clearing-lmp.md, Calculation 10 (example E07)
//   11-calc-settlement-uplift.md, Calculation 4.2, hour 3 with unit C as fast-start
//   17-verification-calc-a.md, G8, composite offers by market
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/fast-start.js', import.meta.url), 'utf8');
  let lab = null;
  vm.runInNewContext(source, {
    KB: {
      registerLab(definition) {
        lab = definition;
      },
    },
  });
  return selectLabLanguage(lab, 'tr');
}

function close(actual, expected, tolerance, label) {
  assert.ok(
    Math.abs(actual - expected) <= tolerance,
    `${label || 'value'}: got ${actual}, expected ${expected} within ${tolerance}`,
  );
}

const lab = loadLab();
const E07 = {
  D: 220, cA: 30, pmaxA: 200, cF: 50, ecoMin: 50, ecoMax: 100, nl: 500, su: 1000, mrt: 1, rule: 'pjm',
};

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'fast-start');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('the opening state is example E07', () => {
  assert.deepEqual({ ...lab.defaults }, E07);
});

test('note 10, E07: dispatch run', () => {
  const r = lab.compute(E07);
  assert.equal(r.committed, true);
  assert.equal(r.dispatch.pA, 170);
  assert.equal(r.dispatch.pF, 50);
  assert.equal(r.dispatch.lmp, 30);
  assert.equal(r.fCost + 30 * 170, 9100, 'MILP cost');
  assert.equal(r.productionCost, 9100);
});

test('note 10, E07: pricing run', () => {
  const r = lab.compute(E07);
  assert.equal(r.composite, 65);
  assert.equal(r.pricing.pA, 200);
  assert.equal(r.pricing.pF, 20);
  assert.equal(r.pricing.lmp, 65);
});

test('note 10, E07: settlement at the dispatch price', () => {
  const r = lab.compute(E07).atDispatch;
  assert.equal(r.loadPays, 6600);
  assert.equal(r.makeWhole, 2500);
  assert.equal(r.loc, 0);
  assert.equal(r.uplift, 2500);
});

test('note 10, E07: settlement at the pricing price', () => {
  const r = lab.compute(E07).atPricing;
  assert.equal(r.loadPays, 14300);
  assert.equal(r.makeWhole, 750);
  assert.equal(r.loc, 1050);
  assert.equal(r.uplift, 1800, 'equals the $1,800 duality gap');
});

test('note 10, inferences: uplift down $700, energy bill up $7,700', () => {
  const r = lab.compute(E07);
  assert.equal(r.upliftChange, -700);
  assert.equal(r.billChange, 7700);
  assert.equal(r.totalChange, 7000);
  assert.equal(r.atPricing.aProfit - r.atDispatch.aProfit, 7000, 'A is the beneficiary');
});

test('note 11, 4.2: hour 3, with the 60 MW of A taken out of load', () => {
  // B is the marginal unit here: $35, 0 to 40 MW. C is the fast-start unit.
  const r = lab.compute({
    D: 52, cA: 35, pmaxA: 40, cF: 50, ecoMin: 20, ecoMax: 50, nl: 200, su: 1000, mrt: 1,
  });
  assert.equal(r.dispatch.pA, 32);
  assert.equal(r.dispatch.pF, 20);
  assert.equal(r.dispatch.lmp, 35);
  assert.equal(r.composite, 74);
  assert.equal(r.pricing.pA, 40);
  assert.equal(r.pricing.pF, 12);
  assert.equal(r.pricing.lmp, 74);
  assert.equal(r.atDispatch.makeWhole, 1500);
  assert.equal(r.atPricing.makeWhole, 720);
  assert.equal(r.atPricing.loc, 312);
  assert.equal(r.atPricing.uplift, 1032);
});

test('note 10, E07: ISO-NE 15-minute floor gives $95', () => {
  const r = lab.compute({ ...E07, mrt: 0.25, rule: 'isone' });
  assert.equal(r.composite, 95);
  const floored = lab.compute({ ...E07, mrt: 0.1, rule: 'isone' });
  assert.equal(floored.hours, 0.25);
  assert.equal(floored.composite, 95);
});

test('correction G8: PJM and ISO-NE $40, SPP $45 on the same half-hour unit', () => {
  const unit = {
    D: 10, cA: 5, pmaxA: 5, cF: 15, ecoMin: 5, ecoMax: 10, nl: 50, su: 100, mrt: 0.5,
  };
  close(lab.compute({ ...unit, rule: 'pjm' }).composite, 40, 1e-9, 'PJM');
  close(lab.compute({ ...unit, rule: 'isone' }).composite, 40, 1e-9, 'ISO-NE');
  close(lab.compute({ ...unit, rule: 'spp' }).composite, 45, 1e-9, 'SPP');
});

test('note 10: SPP protocol example, $30 day-ahead and $45 RTBM', () => {
  const unit = {
    D: 10, cA: 5, pmaxA: 5, cF: 15, ecoMin: 5, ecoMax: 10, nl: 50, su: 100, rule: 'spp',
  };
  close(lab.compute({ ...unit, mrt: 1 }).composite, 30, 1e-9, 'DA');
  close(lab.compute({ ...unit, mrt: 0.5 }).composite, 45, 1e-9, 'RTBM');
});

test('all three rules agree at a one-hour run', () => {
  for (const rule of ['pjm', 'isone', 'spp']) {
    assert.equal(lab.compute({ ...E07, rule }).composite, 65, rule);
  }
});

test('PJM rounds the run up to a twelfth of an hour', () => {
  const r = lab.compute({ ...E07, mrt: 0.3 });
  close(r.hours, 4 / 12, 1e-12, 'hours');
  close(r.composite, 50 + 1000 / (100 * (4 / 12)) + 5, 1e-9, 'composite');
  assert.equal(lab.compute({ ...E07, mrt: 0.25 }).hours, 0.25, 'an exact twelfth stays');
});

test('a run that is not one hour keeps every dollar line in the same window', () => {
  // Half an hour: NL 250, energy 50 × 50 × 0.5 = 1,250, start-up 1,000. Composite $75.
  const r = lab.compute({ ...E07, mrt: 0.5 });
  assert.equal(r.composite, 75);
  assert.equal(r.fCost, 2500);
  assert.equal(r.atPricing.loadPays, 220 * 75 * 0.5);
  assert.equal(r.atPricing.makeWhole, 2500 - 50 * 75 * 0.5);
  assert.equal(r.atPricing.loc, 30 * 45 * 0.5);
});

test('the composite is the average cost at EcoMax, whatever the run', () => {
  for (const mrt of [0.5, 1, 2]) {
    const r = lab.compute({ ...E07, D: 300, mrt });
    assert.equal(r.dispatch.pF, 100);
    close(r.atPricing.makeWhole, 0, 1e-9, `make-whole at ${mrt} h`);
    close(r.atPricing.loc, 0, 1e-9, `LOC at ${mrt} h`);
  }
});

test('zero: no start-up and no no-load leaves the composite at the offer', () => {
  const r = lab.compute({ ...E07, su: 0, nl: 0 });
  assert.equal(r.composite, 50);
  assert.equal(r.atDispatch.makeWhole, 1000);
  assert.equal(r.atPricing.lmp, 50);
  assert.equal(r.atPricing.makeWhole, 0);
  assert.equal(r.atPricing.loc, 600);
});

test('zero: no load', () => {
  const r = lab.compute({ ...E07, D: 0 });
  assert.equal(r.committed, false);
  assert.equal(r.atPricing.loadPays, 0);
  assert.equal(r.atPricing.uplift, 0);
});

test('F stays off when A can carry the load, and both runs agree', () => {
  for (const D of [190, 200]) {
    const r = lab.compute({ ...E07, D });
    assert.equal(r.committed, false, `${D} MW`);
    assert.equal(r.dispatch.pA, D);
    assert.equal(r.dispatch.pF, 0);
    assert.equal(r.pricing.lmp, 30);
    assert.equal(r.atDispatch.uplift, 0);
    assert.equal(r.atPricing.uplift, 0);
    assert.equal(r.fCost, 0);
  }
});

test('F starts as soon as A runs out', () => {
  const r = lab.compute({ ...E07, D: 201 });
  assert.equal(r.committed, true);
  assert.equal(r.dispatch.pF, 50);
  assert.equal(r.dispatch.pA, 151);
});

test('binding limit: F leaves EcoMin and becomes marginal past A plus EcoMin', () => {
  const at250 = lab.compute({ ...E07, D: 250 });
  assert.equal(at250.dispatch.pF, 50);
  assert.equal(at250.dispatch.lmp, 30);
  const at251 = lab.compute({ ...E07, D: 251 });
  assert.equal(at251.dispatch.pF, 51);
  assert.equal(at251.dispatch.lmp, 50);
  assert.equal(at251.atDispatch.loc, 0, 'A is at its limit, so it has no lost opportunity');
});

test('binding limit: both units at capacity', () => {
  const r = lab.compute({ ...E07, D: 300 });
  assert.equal(r.dispatch.pA, 200);
  assert.equal(r.dispatch.pF, 100);
  assert.equal(r.atDispatch.makeWhole, 1500);
  assert.equal(r.atPricing.uplift, 0, 'at EcoMax the composite recovers everything');
  assert.equal(r.fCost, 6500);
});

// PJM Operating Agreement Schedule 1 §2.4(e), ISO-NE Market Rule 1 III.2.4, SPP Protocols 121 §3.1.1.
test('cap: every rule stops the adjusted offer at $2,000, and make-whole takes the rest', () => {
  for (const rule of ['pjm', 'isone', 'spp']) {
    const r = lab.compute({ ...E07, su: 250000, rule });
    close(r.uncapped, 2555, 1e-9, `${rule} uncapped`);
    assert.equal(r.composite, 2000, rule);
    assert.equal(r.capped, true, rule);
    assert.equal(r.pricing.lmp, 2000, rule);
    assert.equal(r.atPricing.makeWhole, 250000 + 500 + 2500 - 50 * 2000, rule);
    const exact = lab.compute({ ...E07, cF: 1995, nl: 0, su: 500, rule });
    assert.equal(exact.composite, 2000, rule);
    assert.equal(exact.capped, false, `${rule}: exactly at the cap is not capped`);
  }
});

test('the cap sentence names the rule in use', () => {
  const { outputs } = fakeApi();
  for (const [rule, name] of [['pjm', 'PJM'], ['isone', 'ISO-NE'], ['spp', 'SPP']]) {
    const values = { ...E07, su: 250000, rule };
    const said = outputs.text.map((fn) => fn(values, lab.compute(values))).join(' ');
    assert.ok(said.includes(`${name} kuralı bunu 2.000 $/MWh ile sınırlıyor`), said);
  }
});

test('F cheaper than A: merit order flips in both runs', () => {
  const r = lab.compute({ ...E07, cA: 60, cF: 20, nl: 100, su: 200, D: 220 });
  assert.equal(r.committed, true);
  assert.equal(r.dispatch.pF, 100);
  assert.equal(r.dispatch.pA, 120);
  assert.equal(r.dispatch.lmp, 60);
  assert.equal(r.composite, 23);
  assert.equal(r.pricing.pF, 100);
  assert.equal(r.pricing.lmp, 60);
  assert.equal(r.atPricing.uplift, 0);
});

test('F cheaper than A but not by enough to pay for its start', () => {
  const r = lab.compute({ ...E07, cA: 31, cF: 30, D: 150 });
  assert.equal(r.committed, false);
  assert.equal(r.dispatch.lmp, 31);
});

test('no A unit at all: F serves the load alone', () => {
  const r = lab.compute({ ...E07, pmaxA: 0, D: 50 });
  assert.equal(r.committed, true);
  assert.equal(r.dispatch.pF, 50);
  assert.equal(r.dispatch.lmp, 50);
  assert.equal(r.pricing.lmp, 65);
  assert.equal(r.atPricing.loc, 0);
});

test('money balances: load total equals production cost plus both profits', () => {
  const cases = [
    E07,
    { ...E07, D: 300 },
    { ...E07, D: 190 },
    { ...E07, mrt: 0.5, rule: 'spp' },
    { ...E07, su: 250000, rule: 'isone' },
    { ...E07, su: 250000 },
    { ...E07, su: 250000, mrt: 0.5, rule: 'spp' },
    { ...E07, cA: 60, cF: 20, D: 220 },
  ];
  for (const inputs of cases) {
    const r = lab.compute(inputs);
    for (const side of [r.atDispatch, r.atPricing]) {
      close(side.total, r.productionCost + side.aProfit + side.fProfit, 1e-6, 'balance');
    }
  }
});

test('the extra money splits between the two units, and F can take all of it', () => {
  const e07 = lab.compute(E07);
  assert.equal(e07.aProfitChange, 7000);
  assert.equal(e07.fProfitChange, 0);

  // F alone on the margin: A sits at zero, so the higher price only replaces make-whole.
  const fAlone = lab.compute({ ...E07, cA: 60, cF: 20, nl: 100, su: 200, D: 80 });
  assert.equal(fAlone.dispatch.lmp, 20);
  assert.equal(fAlone.pricing.lmp, 23);
  assert.equal(fAlone.billChange, 240);
  assert.equal(fAlone.upliftChange, -240);
  assert.equal(fAlone.totalChange, 0);
  assert.equal(fAlone.aProfitChange, 0);
  assert.equal(fAlone.fProfitChange, 0);

  const cases = [E07, { ...E07, D: 290 }, { ...E07, cA: 60, cF: 20, D: 220 }, { ...E07, mrt: 0.5, rule: 'spp' }];
  for (const inputs of cases) {
    const r = lab.compute(inputs);
    close(r.totalChange, r.aProfitChange + r.fProfitChange, 1e-6, 'split');
  }
});

const BAD = [
  ['negative load', { D: -1 }, /Yük/],
  ['load above both units', { D: 301 }, /300 MW/],
  ['load no unit can serve', { pmaxA: 10, D: 30 }, /Karşılanabilir/],
  ['EcoMin above EcoMax', { ecoMin: 150, D: 250 }, /EcoMin/],
  ['zero EcoMax', { ecoMax: 0 }, /EcoMax/],
  ['zero run time', { mrt: 0 }, /Minimum çalışma/],
  ['run time too long', { mrt: 9 }, /Minimum çalışma/],
  ['offer above the limit', { cF: 2001 }, /F teklifi/],
  ['not a number', { nl: Number.NaN }, /No-load/],
  ['missing input', { su: undefined }, /Start-up/],
  ['unknown rule', { rule: 'caiso' }, /kural/],
];

for (const [name, change, message] of BAD) {
  test(`out of range gives a clear message: ${name}`, () => {
    assert.throws(() => lab.compute({ ...E07, ...change }), message);
  });
}

function fakeApi() {
  const outputs = { formula: [], table: [], chart: [], text: [] };
  const inputs = [];
  const format = {
    num: (value, decimals) => Number(value).toFixed(decimals === undefined ? 2 : decimals),
    money: (value) => Number(value).toFixed(0),
    int: (value) => Number(value).toFixed(0),
  };
  const take = (kind) => (fn) => outputs[kind].push(fn);
  const field = (key, options) => inputs.push({ key, ...options });
  const api = {
    values: { ...lab.defaults },
    format,
    example() {},
    presets(list) {
      api.presetList = list;
    },
    group() {},
    number: field,
    slider: field,
    choice: field,
    note() {},
    formula: take('formula'),
    table: take('table'),
    chart: take('chart'),
    text: take('text'),
  };
  lab.mount(null, api);
  return { api, outputs, inputs };
}

test('mount: every input declares a label, and numbers declare units and limits', () => {
  const { inputs } = fakeApi();
  assert.deepEqual(
    inputs.map((one) => one.key).sort(),
    ['D', 'cA', 'cF', 'ecoMax', 'ecoMin', 'mrt', 'nl', 'pmaxA', 'rule', 'su'],
  );
  for (const input of inputs.filter((one) => one.key !== 'rule')) {
    assert.ok(input.label, input.key);
    assert.ok(input.unit, `${input.key} unit`);
    assert.equal(typeof input.min, 'number', `${input.key} min`);
    assert.ok(input.max !== undefined, `${input.key} max`);
  }
});

test('mount: every preset renders with no NaN, undefined or Infinity', () => {
  const { api, outputs } = fakeApi();
  const states = [lab.defaults, ...api.presetList.map((preset) => preset.values)];
  for (const values of states) {
    const r = lab.compute(values);
    const seen = [
      ...outputs.formula.map((fn) => fn(values, r, (n, d) => Number(n).toFixed(d ?? 2))),
      ...outputs.table.map((fn) => fn(values, r)),
      ...outputs.text.map((fn) => fn(values, r)),
    ];
    const specs = outputs.chart.map((fn) => fn(values, r));
    for (const spec of specs) {
      const ys = spec.series.flatMap((one) => one.points.flat());
      assert.ok(ys.length > 0);
      assert.ok(ys.every(Number.isFinite), spec.title);
    }
    assert.doesNotMatch(JSON.stringify(seen), /NaN|undefined|Infinity/);
  }
});

test('charts keep a jump as a jump', () => {
  const { outputs } = fakeApi();
  const spec = outputs.chart[0](lab.defaults, lab.compute(lab.defaults));
  const pricing = new Map(spec.series[1].points);
  assert.equal(pricing.get(200), 30);
  assert.equal(spec.series[0].points.at(-1)[1], 50);
  assert.equal(spec.series[1].points.at(-1)[1], 65);
  assert.equal(spec.marker, 220);
  const xs = spec.series[0].points.map((point) => point[0]);
  assert.ok(xs.includes(220), 'the current load is on the grid');
  assert.ok(xs.every((q, i) => i === 0 || xs[i - 1] <= q), 'the grid is sorted');
});

test('charts skip loads nothing can serve', () => {
  const { outputs } = fakeApi();
  const values = { ...lab.defaults, pmaxA: 20, ecoMin: 50, D: 60 };
  const spec = outputs.chart[1](values, lab.compute(values));
  const xs = spec.series[0].points.map((point) => point[0]);
  assert.ok(xs.every((q) => q <= 20 || q >= 50));
});

test('charts survive capacity above the load limit', () => {
  const { outputs } = fakeApi();
  const values = { ...lab.defaults, pmaxA: 5000, ecoMax: 100, D: 4900 };
  for (const chart of outputs.chart) {
    const spec = chart(values, lab.compute(values));
    assert.ok(spec.series[0].points.every(([q]) => q <= 5000), spec.title);
    assert.ok(spec.series[0].points.length > 0, spec.title);
  }
});

test('the formula lines carry the example numbers, for both settlements', () => {
  const { outputs } = fakeApi();
  const tex = (n, d) => Number(n).toFixed(d ?? (Number.isInteger(n) ? 0 : 2));
  const lines = outputs.formula[0](lab.defaults, lab.compute(lab.defaults), tex).join('\n');
  assert.match(lines, /= 65/, 'composite');
  assert.match(lines, /1000 \+ 500 \\times 1 \+ 50 \\times 50 \\times 1 = 4000/, 'cost of F');
  assert.match(lines, /= 2500/, 'make-whole at the dispatch price');
  assert.match(lines, /= 750/, 'make-whole at the pricing price');
  assert.match(lines, /= 1050/, 'LOC');
  assert.match(lines, /= 1800/, 'uplift');
  assert.match(lines, /= 14300/, 'load pays');
});

test('the result sentence credits the unit that really gains', () => {
  const { outputs } = fakeApi();
  const say = (values) => outputs.text.map((fn) => fn(values, lab.compute(values))).join(' ');
  const e07 = say(lab.defaults);
  assert.match(e07, /A'nın kârı 7000 \$/);
  const fAlone = say({ ...lab.defaults, cA: 60, cF: 20, nl: 100, su: 200, D: 80 });
  assert.doesNotMatch(fAlone, /kârı [0-9]+ \$ artıyor/);
  assert.match(fAlone, /toplamı değişmiyor/);
});

test('the start-up slider reaches the cap preset', () => {
  const { inputs, api } = fakeApi();
  const su = inputs.find((one) => one.key === 'su');
  const capped = api.presetList.find((preset) => preset.values.su > 10000).values;
  assert.ok(su.max(capped) >= capped.su);
  assert.equal(su.max(lab.defaults), 10000);
});

test('the table has the two settlement columns and every row fills them', () => {
  const { outputs } = fakeApi();
  const table = outputs.table[0](lab.defaults, lab.compute(lab.defaults));
  assert.deepEqual([...table.columns], ['Kalem', 'Dispatch fiyatı', 'Pricing fiyatı']);
  for (const row of table.rows) {
    assert.equal((Array.isArray(row) ? row : row.cells).length, 3);
  }
});
