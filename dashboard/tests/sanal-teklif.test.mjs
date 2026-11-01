import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   14-calc-ftr-virtuals-hedging.md
//     Calculation 10 (worked example, code for question 2), Calculation 12
//   11-calc-settlement-uplift.md
//     Calculation 1.3
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/sanal-teklif.js', import.meta.url), 'utf8');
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

// Rebuilds the flat rt1..rt12 inputs from one price or a list of twelve.
function prices(rt) {
  const list = Array.isArray(rt) ? rt : new Array(12).fill(rt);
  return Object.fromEntries(list.map((value, i) => [`rt${i + 1}`, value]));
}

const run = (changes, rt) => lab.compute({ ...lab.defaults, ...changes, ...(rt === undefined ? {} : prices(rt)) });

const NO_UPLIFT = { rtoDev: 0, regional: 0, loc: 0, canceled: 0, daRate: 0 };

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'sanal-teklif');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('the inputs are quantity, two prices and the uplift rates, nothing else', () => {
  const keys = Object.keys(lab.defaults).sort();
  const expected = ['q', 'lmpDa', 'rtoDev', 'regional', 'loc', 'canceled', 'daRate'];
  for (let i = 1; i <= 12; i += 1) expected.push(`rt${i}`);
  assert.equal(keys.join(), expected.sort().join());
});

test('note 14, 10: the opening example is the worked example', () => {
  const r = lab.compute(lab.defaults);
  close(r.rtClose, 55.0917, 0.00005, 'RT close');
  close(r.incGross, 365.42, 0.005, 'INC gross');
  close(r.decGross, -365.42, 0.005, 'DEC gross');
  close(r.uInc, 3.121, 1e-9, 'INC rate');
  close(r.uDec, 3.121, 1e-9, 'DEC rate');
  close(r.incUplift, 156.05, 1e-9, 'uplift');
  close(r.incNet, 209.37, 0.005, 'INC net');
  close(r.decNet, -521.47, 0.005, 'DEC net');
  close(r.band, 6.24, 0.005, 'band');
  assert.equal(r.winner, 'inc');
});

test('note 14, 12: East and West rates, and the H1 2025 hurdle', () => {
  const west = run({ regional: 0.034 });
  close(west.uInc, 2.197, 1e-9, 'West 2026');
  const old = run({ rtoDev: 0.545, regional: 0.158, loc: 0.114, canceled: 0 });
  close(old.uInc, 0.817, 1e-9, 'East 2025');
  close(3.121 / old.uInc, 3.8, 0.05, 'the hurdle rose by a factor of 3.8');
});

test('note 11, 1.3: both worked positions, after uplift', () => {
  const inc = run({ q: 50, lmpDa: 50 }, 58.25);
  close(inc.incGross, -412.5, 1e-9, 'INC gross');
  close(inc.incNet, -568.55, 1e-9, 'INC net');
  const dec = run({ q: 30, lmpDa: 44 }, 54.25);
  close(dec.decGross, 307.5, 1e-9, 'DEC gross');
  close(dec.decUplift, 93.63, 1e-9, 'DEC uplift');
  close(dec.decNet, 213.87, 1e-9, 'DEC net');
  close(dec.decShare, 0.3045, 0.0001, 'uplift took about 30% of the gross');
});

test('the day-ahead rate falls on the DEC alone', () => {
  const r = run({ daRate: 0.5 });
  close(r.uInc, 3.121, 1e-9, 'INC unchanged');
  close(r.uDec, 3.621, 1e-9, 'DEC adds the day-ahead rate');
  close(r.band, 6.742, 1e-9, 'band is the sum of the two rates');
  close(r.decNet, 50 * (r.rtClose - 62.4) - 50 * 3.621, 1e-9, 'DEC net');
});

test('RT close is the simple mean, whatever the order', () => {
  const up = run({}, [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]);
  const down = run({}, [120, 110, 100, 90, 80, 70, 60, 50, 40, 30, 20, 10]);
  close(up.rtClose, 65, 1e-9, 'mean');
  close(up.incNet, down.incNet, 1e-9, 'flat profile: order does not matter');
  close(up.rtSum, 780, 1e-9, 'sum shown in the formula');
});

test('zero: no quantity means no money and no winner', () => {
  const r = run({ q: 0 });
  close(r.incNet, 0, 0, 'INC');
  close(r.decNet, 0, 0, 'DEC');
  close(r.incUplift, 0, 0, 'uplift');
  assert.equal(r.winner, 'none');
  close(r.band, 6.242, 1e-9, 'the band is a price, so it stays');
});

test('zero: with no uplift the two sides mirror each other and the band closes', () => {
  const r = run(NO_UPLIFT);
  assert.equal(r.band, 0);
  close(r.incNet, r.incGross, 1e-12, 'no uplift');
  close(r.incNet, -r.decNet, 1e-9, 'zero sum');
});

test('zero: DA equal to RT, both sides lose exactly the uplift', () => {
  const r = run({ lmpDa: 50 }, 50);
  assert.equal(r.spread, 0);
  close(r.incNet, -156.05, 1e-9, 'INC');
  close(r.decNet, -156.05, 1e-9, 'DEC');
  assert.equal(r.winner, 'none');
});

test('binding limit: the edges of the band', () => {
  const edge = { ...NO_UPLIFT, rtoDev: 3, q: 10, lmpDa: 10 };
  const atInc = run(edge, 7);
  close(atInc.incNet, 0, 1e-9, 'INC breaks even at DA minus u');
  assert.equal(atInc.winner, 'none', 'exactly at the edge nobody earns');
  close(atInc.incBreakeven, 7, 1e-9, 'INC break-even');
  const atDec = run(edge, 13);
  close(atDec.decNet, 0, 1e-9, 'DEC breaks even at DA plus u');
  assert.equal(atDec.winner, 'none');
  close(atDec.decBreakeven, 13, 1e-9, 'DEC break-even');
  assert.equal(run(edge, 6.99).winner, 'inc');
  assert.equal(run(edge, 13.01).winner, 'dec');
  assert.equal(run(edge, 10).winner, 'none');
});

test('negative prices keep their sign', () => {
  const r = run({ q: 10, lmpDa: 20, ...NO_UPLIFT }, -30);
  close(r.rtClose, -30, 1e-9, 'RT close');
  close(r.incNet, 500, 1e-9, 'INC buys back at a negative price');
  close(r.decNet, -500, 1e-9, 'DEC sells back at a negative price');
});

test('cap: the virtual price limit stops a DEC above $2,000', () => {
  assert.equal(run({ lmpDa: 2000 }).decCapped, false);
  assert.equal(run({ lmpDa: 2000.01 }).decCapped, true);
  assert.equal(run({ lmpDa: 62.4 }).decCapped, false);
});

test('cap: a DEC past the limit never counts as the winner', () => {
  const blocked = run({ lmpDa: 2100 }, 3000);
  assert.ok(blocked.decNet > 0, 'the arithmetic still shows a profit');
  assert.equal(blocked.winner, 'none');
  assert.equal(blocked.decBlocked, true);
  const open = run({ lmpDa: 2000 }, 3000);
  assert.equal(open.winner, 'dec', 'at the limit itself the bid can clear');
  assert.equal(open.decBlocked, false);
  const inc = run({ lmpDa: 2100 }, 1000);
  assert.equal(inc.winner, 'inc', 'the limit does not touch an INC here');
  assert.equal(inc.decBlocked, false);
});

// Each entry: the key, a value outside its limits, and words the message must carry.
const BAD = [
  ['q', -1, /Miktar/],
  ['q', 10001, /Miktar/],
  ['lmpDa', 10000.5, /Gün öncesi LMP/],
  ['lmpDa', -1000.5, /Gün öncesi LMP/],
  ['rt7', 20000, /7\. aralık/],
  ['rtoDev', -0.1, /RTO deviation/],
  ['regional', 101, /Bölgesel/],
  ['loc', 101, /Lost opportunity/],
  ['canceled', -1, /Canceled/],
  ['daRate', -1, /Day-ahead/],
];

for (const [key, value, words] of BAD) {
  test(`out of range: ${key} = ${value} gives a clear message`, () => {
    assert.throws(() => run({ [key]: value }), words);
  });
}

test('a missing or broken number is refused, never carried as NaN', () => {
  assert.throws(() => run({ q: Number.NaN }), /Miktar/);
  assert.throws(() => run({ lmpDa: Number.POSITIVE_INFINITY }), /Gün öncesi LMP/);
  assert.throws(() => run({ rt1: undefined }), /1\. aralık/);
});

// A stand-in for the runtime that keeps the callbacks, so what reaches the screen can be read.
function fakeApi(values) {
  const parts = { formula: [], table: [], chart: [], text: [], fields: [], presets: [] };
  const num = (value, decimals) => Number(value).toFixed(decimals === undefined ? 0 : decimals);
  const api = {
    values,
    format: { num, money: (value) => num(value, 0), int: (value) => num(value, 0) },
    example: (text) => parts.text.push(() => text),
    presets: (list) => parts.presets.push(...list),
    group: () => {},
    number: (key, options) => parts.fields.push({ key, ...options }),
    slider: (key, options) => parts.fields.push({ key, ...options }),
    choice: (key, options) => parts.fields.push({ key, ...options }),
    formula: (fn) => parts.formula.push(fn),
    table: (fn) => parts.table.push(fn),
    chart: (fn) => parts.chart.push(fn),
    text: (fn) => parts.text.push(fn),
    note: (text) => parts.text.push(() => text),
  };
  lab.mount({}, api);
  return { parts, num };
}

function screen(values) {
  const { parts, num } = fakeApi(values);
  const r = lab.compute(values);
  const tex = (value, decimals) => num(value, decimals === undefined ? 2 : decimals);
  return JSON.stringify({
    formula: parts.formula.map((fn) => fn(values, r, tex)),
    table: parts.table.map((fn) => fn(values, r)),
    chart: parts.chart.map((fn) => fn(values, r)),
    text: parts.text.map((fn) => fn(values, r)),
  });
}

test('every input shows a unit and has limits', () => {
  const { parts } = fakeApi({ ...lab.defaults });
  assert.equal(parts.fields.length, Object.keys(lab.defaults).length);
  const keys = new Set(parts.fields.map((field) => field.key));
  for (const key of Object.keys(lab.defaults)) assert.ok(keys.has(key), `no input for ${key}`);
  for (const field of parts.fields) {
    assert.ok(field.unit, `${field.key} has no unit`);
    assert.notEqual(field.min, undefined, `${field.key} has no lower limit`);
    assert.notEqual(field.max, undefined, `${field.key} has no upper limit`);
  }
});

test('the formula prints the current numbers, so the sum can be redone by hand', () => {
  const values = { ...lab.defaults };
  const { parts, num } = fakeApi(values);
  const lines = parts.formula[0](values, lab.compute(values), (value, decimals) => num(value, decimals === undefined ? 2 : decimals));
  const text = lines.join(' ');
  for (const figure of ['55.0917', '62.40', '3.121', '365.42', '156.05', '209.37', '-521.47', '6.24']) {
    assert.ok(text.includes(figure), `missing ${figure}`);
  }
});

test('every preset opens a valid state', () => {
  const { parts } = fakeApi({ ...lab.defaults });
  assert.ok(parts.presets.length >= 3);
  for (const preset of parts.presets) {
    assert.doesNotThrow(() => lab.compute({ ...lab.defaults, ...preset.values }), preset.label);
  }
});

test('the inside-the-band preset lands inside the band from any starting state', () => {
  const { parts } = fakeApi({ ...lab.defaults });
  const inside = parts.presets.find((preset) => preset.label === 'Fark bandın içinde');
  const r = lab.compute({ ...lab.defaults, lmpDa: 500, rtoDev: 0.1, regional: 0, loc: 0, rt1: 900, ...inside.values });
  assert.equal(r.winner, 'none');
  assert.ok(r.incNet < 0 && r.decNet < 0, 'both sides lose');
});

const SCREENS = [
  ['the opening example', {}],
  ['zero quantity', { q: 0 }],
  ['no uplift', NO_UPLIFT],
  ['DA equal to RT', { lmpDa: 50, ...prices(50) }],
  ['DEC wins', { lmpDa: 40 }],
  ['inside the band', { lmpDa: 56.6 }],
  ['negative prices', { lmpDa: -20, ...prices(-40) }],
  ['past the bid limit', { lmpDa: 2100 }],
  ['past the bid limit, DEC would pay', { lmpDa: 2100, ...prices(3000) }],
  ['top of every price limit', { q: 10000, lmpDa: 10000, ...prices(-1000) }],
];

for (const [name, changes] of SCREENS) {
  test(`nothing broken reaches the screen: ${name}`, () => {
    const text = screen({ ...lab.defaults, ...changes });
    assert.ok(!/NaN|undefined|Infinity/.test(text), text);
  });
}

test('the payoff chart keeps the marker on a drawn point', () => {
  const values = { ...lab.defaults };
  const { parts } = fakeApi(values);
  const r = lab.compute(values);
  assert.equal(parts.chart.length, 1);
  const [chart] = parts.chart.map((fn) => fn(values, r));
  const xs = chart.series[0].points.map((point) => point[0]);
  assert.ok(xs.includes(chart.marker), 'RT close is on the line');
  assert.ok(xs.includes(r.incBreakeven) && xs.includes(r.decBreakeven), 'break-evens are drawn');
  const atClose = chart.series[0].points.find((point) => point[0] === chart.marker);
  close(atClose[1], r.incNet, 1e-9, 'the INC line agrees with compute');
  const decAtClose = chart.series[1].points.find((point) => point[0] === chart.marker);
  close(decAtClose[1], r.decNet, 1e-9, 'the DEC line agrees with compute');
});

test('the chart title only claims a gap when there is one', () => {
  const claim = (changes) => {
    const values = { ...lab.defaults, ...changes };
    const { parts } = fakeApi(values);
    return parts.chart[0](values, lab.compute(values)).title.includes('banttır');
  };
  assert.equal(claim({}), true);
  assert.equal(claim(NO_UPLIFT), false, 'no uplift, the lines cross at zero');
  assert.equal(claim({ q: 0 }), false, 'no quantity, both lines are flat');
});
