import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in research note
//   15-calc-utility-retail-policy.md, Calculation 1, worked example A (Transource West
//   Virginia, H-26, rate year 2027) and worked example B (illustrative utility).
// 18-verification-calc-b.md corrects nothing in Calculation 1.
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/gelir-hesabi.js', import.meta.url), 'utf8');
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

function assertAllFinite(result) {
  for (const [key, value] of Object.entries(result)) {
    if (typeof value === 'number') assert.ok(Number.isFinite(value), `${key} is ${value}`);
  }
}

const lab = loadLab();
const base = lab.defaults;
const run = (changes) => lab.compute({ ...base, ...changes });

function rejected(changes, fragment) {
  const r = run(changes);
  assert.equal(r.ok, false, `expected a rejection for ${JSON.stringify(changes)}`);
  assert.ok(r.problems.length > 0);
  assert.equal(r.rr, undefined, 'a rejected input must not return numbers');
  if (fragment) {
    assert.ok(r.problems.join(' ').includes(fragment), `${r.problems.join(' ')} lacks ${fragment}`);
  }
}

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'gelir-hesabi');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(base);
  lab.compute(base);
  assert.equal(JSON.stringify(base), before, 'compute must not change its inputs');
  assert.equal(lab.compute(base).ok, true);
  assert.equal(lab.compute(base).problems.length, 0);
});

test('note 15, example B: the opening state reproduces every printed number', () => {
  const r = lab.compute(base);
  close(r.cwc, 77.5, 1e-9, 'cash working capital');
  close(r.rb, 7557.5, 1e-9, 'rate base');
  close(r.R, 0.07544, 1e-12, 'WACC');
  close(r.T, 0.26135, 1e-12, 'composite tax');
  close(r.cit, 0.2436, 0.000005, 'CIT');
  close(r.ret, 570.1, 0.05, 'return');
  close(r.interest, 177.6, 0.05, 'interest');
  close(r.equityReturn, 392.5, 0.05, 'equity return');
  close(r.tax, 138.9, 0.05, 'income tax');
  close(r.preTaxWacc, 0.09382, 0.000005, 'pre-tax WACC');
  close(r.rr, 2735.0, 0.05, 'revenue requirement');
  close(r.price, 11.396, 0.0005, 'cents per kWh');
  close(r.priceMwh, 113.96, 0.005, 'dollars per MWh');
  close(r.roe50, 27.1, 0.05, '50 bp of ROE');
  close(r.roe50Cent, 0.113, 0.0005, '50 bp in cents');
});

test('note 15, example A: Transource West Virginia, H-26, rate year 2027', () => {
  const debt = 26273677;
  const equity = 39786463;
  const r = lab.compute({
    gross: 75.199426,
    accDep: 9.354992,
    adit: 0,
    materials: (76770 - 348835 / 8) / 1e6,
    prepay: 0,
    om: 0.348835,
    fuel: 0,
    dep: 1.539285,
    otherTax: 0.82611,
    credits: 0,
    wd: (100 * debt) / (debt + equity),
    kd: 2.95,
    ke: 10.5,
    fit: 21,
    sit: 6.5,
    sales: 1,
  });
  assert.equal(r.ok, true, r.problems.join(' '));
  close(r.rb * 1e6, 65921204, 1, 'rate base');
  close(r.R, 0.074972, 0.0000005, 'WACC');
  close(r.cit, 0.298449, 0.0000005, 'CIT');
  close(r.ret * 1e6, 4942236, 1, 'return');
  close(r.tax * 1e6, 1475007, 1, 'income tax');
  close(r.rr * 1e6, 9131473, 2, 'gross requirement');
  close(r.grossUp, 1.353821, 0.000001, '1/(1-T)');
});

test('sensitivity: the 50 bp line equals a real rerun at the higher ROE', () => {
  const low = run({});
  const high = run({ ke: 10.3 });
  close(high.rr - low.rr, low.roe50, 1e-9, 'RR difference');
  close(high.price - low.price, low.roe50Cent, 1e-9, 'price difference');
});

test('one more dollar of rate base costs the pre-tax WACC', () => {
  const low = run({});
  const high = run({ gross: base.gross + 1000 });
  close(high.rr - low.rr, 1000 * low.preTaxWacc, 1e-9, 'RR difference');
  close(high.rr - low.rr, 93.82, 0.005, 'printed per $1bn');
});

test('note 15 inference: the cost of debt cannot change the income tax', () => {
  close(run({ kd: 3 }).tax, run({ kd: 9 }).tax, 1e-9, 'tax');
  const r = run({});
  close(r.tax, r.equityReturn * (r.T / (1 - r.T)), 1e-9, 'shortcut');
});

test('note 15 inference: each dollar of equity return costs about 1.35', () => {
  close(run({}).grossUp, 1.3538, 0.00005, 'gross-up');
});

test('the parts add up to the total', () => {
  const r = run({});
  close(r.interest + r.equityReturn, r.ret, 1e-9, 'return split');
  const sum = r.items.reduce((total, item) => total + item.value, 0);
  close(sum, r.rr, 1e-9, 'items');
  assert.equal(r.items.length, 8);
  close(r.items[r.items.length - 1].value, -40, 1e-12, 'credits are negative');
});

test('zero: no equity means no ROE effect and no income tax', () => {
  const r = run({ wd: 100 });
  assert.equal(r.ok, true);
  close(r.we, 0, 1e-12, 'equity share');
  close(r.tax, 0, 1e-12, 'tax');
  close(r.cit, 0, 1e-12, 'CIT');
  close(r.roe50, 0, 1e-12, '50 bp');
  close(r.ret, 7557.5 * 0.05, 1e-9, 'return is all interest');
  close(run({ wd: 100, ke: 25 }).rr, r.rr, 1e-9, 'ROE does nothing');
  assertAllFinite(r);
});

test('zero: all equity gives the full gross-up', () => {
  const r = run({ wd: 0 });
  close(r.interest, 0, 1e-12, 'interest');
  close(r.cit, 0.26135 / 0.73865, 1e-12, 'CIT');
  close(r.R, 0.098, 1e-12, 'WACC');
  close(r.tax, r.ret * r.cit, 1e-9, 'tax');
});

test('zero: free capital does not divide by zero', () => {
  const r = run({ kd: 0, ke: 0 });
  assert.equal(r.ok, true);
  assert.equal(r.R, 0);
  assert.equal(r.cit, 0);
  assert.equal(r.ret, 0);
  assert.equal(r.tax, 0);
  close(r.rr, 620 + 900 + 416 + 130 - 40, 1e-9, 'expenses only');
  assertAllFinite(r);
});

test('zero: no income tax rates means no gross-up', () => {
  const r = run({ fit: 0, sit: 0 });
  assert.equal(r.T, 0);
  assert.equal(r.tax, 0);
  assert.equal(r.grossUp, 1);
  close(r.preTaxWacc, r.R, 1e-12, 'pre-tax equals after-tax');
});

test('zero: a shell with nothing in it gives zero, not NaN', () => {
  const r = run({
    gross: 0, accDep: 0, adit: 0, materials: 0, prepay: 0,
    om: 0, fuel: 0, dep: 0, otherTax: 0, credits: 0,
  });
  assert.equal(r.ok, true);
  assert.equal(r.rb, 0);
  assert.equal(r.rr, 0);
  assert.equal(r.price, 0);
  assertAllFinite(r);
});

test('binding limit: accumulated depreciation can reach gross plant but not pass it', () => {
  const r = run({ gross: 5000, accDep: 5000, adit: 0 });
  assert.equal(r.ok, true);
  close(r.rb, 77.5 + 200 + 30, 1e-9, 'rate base is working capital only');
  rejected({ gross: 5000, accDep: 5000.01, adit: 0 }, 'Birikmiş amortisman');
});

test('binding limit: rate base can reach zero but not go negative', () => {
  const r = run({ gross: 5000, accDep: 4000, adit: 1307.5 });
  assert.equal(r.ok, true);
  close(r.rb, 0, 1e-9, 'rate base');
  close(r.ret, 0, 1e-9, 'return');
  rejected({ gross: 5000, accDep: 4000, adit: 1308 }, 'Rate base');
});

test('binding limit: revenue credits can cancel the requirement but not reverse it', () => {
  const raw = run({ credits: 0 }).rr;
  const atLimit = run({ credits: raw });
  assert.equal(atLimit.ok, true);
  close(atLimit.rr, 0, 1e-9, 'requirement');
  close(atLimit.price, 0, 1e-9, 'price');
  rejected({ credits: raw + 1 }, 'Gelir kredileri');
});

test('cap: inputs sit inside their limits, inclusive at each end', () => {
  assert.equal(run({ ke: 25 }).ok, true);
  rejected({ ke: 25.01 }, 'ROE');
  assert.equal(run({ fit: 50, sit: 20 }).ok, true);
  rejected({ fit: 50.5 }, 'Federal');
  rejected({ sit: 20.5 }, 'Eyalet');
  rejected({ wd: 100.5 }, 'Borç payı');
  rejected({ wd: -1 }, 'Borç payı');
  rejected({ kd: 21 }, 'Borç maliyeti');
  rejected({ gross: 500001 }, 'Brüt tesis');
  rejected({ om: -1 }, 'O&M');
  close(run({ fit: 50, sit: 20 }).T, 0.6, 1e-12, 'the tax cap keeps 1 - T above zero');
});

test('sales must be positive, so the price always exists', () => {
  rejected({ sales: 0 }, 'Yıllık satış');
  rejected({ sales: -5 }, 'Yıllık satış');
  close(run({ sales: 1 }).price, 273500, 5, 'lower limit still computes');
});

test('anything that is not a number is rejected with a message', () => {
  rejected({ ke: Number.NaN }, 'ROE');
  rejected({ gross: Number.POSITIVE_INFINITY }, 'Brüt tesis');
  rejected({ sales: '24000' }, 'Yıllık satış');
  rejected({ wd: null }, 'Borç payı');
  const { fit, ...missing } = base;
  assert.equal(fit, 21);
  assert.equal(lab.compute(missing).ok, false);
});

test('every problem is reported at once', () => {
  const r = run({ ke: 99, kd: 99, sales: 0 });
  assert.equal(r.problems.length, 3);
});

// A stand-in for the page runtime: it records what mount declares and redraws on demand.
function mounted() {
  const outputs = { formula: [], table: [], text: [], chart: [] };
  const labels = [];
  const notes = [];
  const declare = (key, options) => labels.push({ key, ...options });
  const num = (value, decimals = 0) => Number(value).toFixed(decimals);
  lab.mount(null, {
    format: { num, money: (value) => num(value), int: (value) => num(value) },
    example() {},
    presets() {},
    group() {},
    number: declare,
    slider: declare,
    formula: (fn) => outputs.formula.push(fn),
    table: (fn) => outputs.table.push(fn),
    text: (fn) => outputs.text.push(fn),
    chart: (fn) => outputs.chart.push(fn),
    note: (text) => notes.push(text),
  });
  const draw = (values) => {
    const result = lab.compute(values);
    return {
      formula: outputs.formula.flatMap((fn) => fn(values, result, (n, d) => num(n, d))),
      table: outputs.table.map((fn) => fn(values, result)),
      text: outputs.text.map((fn) => fn(values, result)),
      chart: outputs.chart.map((fn) => fn(values, result)),
    };
  };
  return { labels, notes, draw };
}

test('every input is drawn with a unit and limits', () => {
  const { labels } = mounted();
  assert.deepEqual(labels.map((one) => one.key).sort(), Object.keys(base).sort());
  for (const one of labels) {
    assert.ok(one.unit, `${one.key} has no unit`);
    assert.equal(typeof one.min, 'number');
    assert.equal(typeof one.max, 'number');
    assert.ok(one.min <= base[one.key] && base[one.key] <= one.max, `${one.key} example is out of range`);
  }
});

test('the substituted formula carries the opening numbers', () => {
  const lines = mounted().draw(base).formula.join('\n');
  for (const piece of ['13000', '4500', '1250', '7557.5', '7.544', '26.135', '24.360', '570.1', '138.9', '2735.0', '11.396', '27.1']) {
    assert.ok(lines.includes(piece), `formula lacks ${piece}`);
  }
});

test('the formula prints an exact share, so it can be redone by hand', () => {
  const lines = mounted().draw({ ...base, wd: 33.33, sit: 6.25 }).formula.join('\n');
  assert.ok(lines.includes('0.3333'), 'debt share');
  assert.ok(lines.includes('0.6667'), 'equity share');
  assert.ok(lines.includes('0.0625'), 'state tax');
});

test('no state shows NaN or Infinity, and a rejected state shows only the problems', () => {
  const { draw } = mounted();
  const screens = [
    base,
    { ...base, wd: 100 },
    { ...base, wd: 0 },
    { ...base, kd: 0, ke: 0 },
    { ...base, ke: 0 },
    { ...base, ke: 25 },
    { ...base, sales: 1 },
    { ...base, gross: 0, accDep: 0, adit: 0, materials: 0, prepay: 0, om: 0, fuel: 0, dep: 0, otherTax: 0, credits: 0 },
  ];
  for (const values of screens) {
    const screen = draw(values);
    const printed = JSON.stringify(screen, (key, value) => (typeof value === 'number' ? String(value) : value));
    assert.ok(!/NaN|Infinity|undefined/.test(printed), printed);
    assert.equal(screen.chart.length, 2);
    assert.ok(screen.chart.every(Boolean), 'charts are drawn');
  }

  const bad = draw({ ...base, ke: 99 });
  assert.deepEqual(bad.formula, []);
  assert.deepEqual(bad.chart, [null, null]);
  assert.equal(bad.table[0].columns.length, 1);
  assert.ok(bad.table[0].rows[0][0].includes('ROE'));
  assert.ok(!/NaN/.test(JSON.stringify(bad)));
});

test('the ROE chart passes through the current state', () => {
  const { draw } = mounted();
  const chart = draw(base).chart[0];
  assert.equal(chart.marker, 9.8);
  const point = chart.series[0].points.find(([roe]) => roe === 9.8);
  close(point[1], lab.compute(base).price, 1e-9, 'line at the marker');
  const tax = chart.series[1].points.find(([roe]) => roe === 9.8);
  const r = lab.compute(base);
  close(tax[1], r.price - r.taxCents, 1e-9, 'line without tax');
  const atTop = draw({ ...base, ke: 25 }).chart[0];
  assert.equal(atTop.series[0].points.at(-1)[0], 25);
});
