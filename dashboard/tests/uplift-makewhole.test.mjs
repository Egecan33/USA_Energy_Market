import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   11-calc-settlement-uplift.md
//     Calculation 4.1, "Why the netting window matters", output of D1, D2 and D5
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/uplift-makewhole.js', import.meta.url), 'utf8');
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
const shares = (r) => Object.fromEntries(r.deviations.map((row) => [row.key, row.share]));

// Everything mount prints, run through a stand-in for the real api in 07-lab.js.
function render(inputs) {
  const outputs = [];
  const presets = [];
  const format = {
    num: (value, decimals) => Number(value).toFixed(decimals === undefined ? 0 : decimals),
    money: (value) => Number(value).toFixed(0),
    int: (value) => Number(value).toFixed(0),
  };
  const api = {
    values: inputs,
    format,
    example() {},
    presets(list) { presets.push(...list); },
    group() {},
    number() {},
    slider() {},
    choice() {},
    note() {},
    formula(fn) { outputs.push(fn); },
    table(fn) { outputs.push(fn); },
    chart(fn) { outputs.push(fn); },
    text(fn) { outputs.push(fn); },
  };
  lab.mount({}, api);
  const tex = (value, decimals) => {
    assert.ok(Number.isFinite(value), `formula got ${value}`);
    return String(Number(value).toFixed(decimals === undefined ? 2 : decimals));
  };
  const result = lab.compute(inputs);
  const printed = outputs.map((fn) => fn(inputs, result, tex));
  return { result, printed, presets };
}

function assertClean(printed) {
  const text = JSON.stringify(printed, (key, value) => {
    if (typeof value === 'number' && !Number.isFinite(value)) return `bad number ${value}`;
    return value === undefined ? 'undefined' : value;
  });
  assert.doesNotMatch(text, /NaN|Infinity|undefined|bad number/);
}

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'uplift-makewhole');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('note 11, Calculation 4.1: the balancing credit for unit C', () => {
  const r = lab.compute(lab.defaults);
  close(r.cost, 2200, 1e-9, 'as-offered cost');
  close(r.revenue, 700, 1e-9, 'revenue');
  close(r.credit, 1500, 1e-9, 'credit');
  assert.deepEqual(r.warnings.length, 0);
});

test('note 11, Calculation 4.1: the deviation rate and each share', () => {
  const r = lab.compute(lab.defaults);
  close(r.deviationTotal, 30, 1e-9, 'total deviation');
  close(r.rate, 50, 1e-9, 'rate');
  const share = shares(r);
  close(share.devLse1, 700, 1e-9, 'LSE-1');
  close(share.devLse2, 300, 1e-9, 'LSE-2');
  close(share.devInc, 300, 1e-9, 'virtual INC');
  close(share.devGen, 200, 1e-9, 'generator');
});

test('note 11, Calculation 4.1: the same credit classed as reliability', () => {
  const r = lab.compute(lab.defaults);
  close(r.reliabilityRate, 4.1899, 0.00005, 'reliability rate');
});

test('note 11, netting window: 1,500 by period and 500 across the day', () => {
  const r = lab.compute(lab.defaults);
  close(r.second.credit, 0, 1e-9, 'evening earns its own profit');
  close(r.byPeriod, 1500, 1e-9, 'by period');
  close(r.byDay, 500, 1e-9, 'by day');
});

test('shares always add back to the credit', () => {
  const r = lab.compute({ ...lab.defaults, devLse1: 3.3, devLse2: 0.7, devInc: 11, devGen: 5 });
  const sum = r.deviations.reduce((total, row) => total + row.share, 0);
  close(sum, r.allocated, 1e-9, 'sum of shares');
  assert.equal(r.unallocated, 0);
});

test('break-even LMP: start-up and no-load per MWh on top of the offer', () => {
  const r = lab.compute(lab.defaults);
  close(r.breakeven, 110, 1e-9, 'one hour at 20 MW');
  const longer = lab.compute({ ...lab.defaults, hours: 4 });
  close(longer.breakeven, 50 + 200 / 20 + 1000 / 80, 1e-9, 'four hours dilute the start');
  const at = lab.compute({ ...lab.defaults, lmp: 110 });
  assert.equal(at.credit, 0, 'exactly at break-even nothing is owed');
});

test('a longer run scales no-load and energy, never the start', () => {
  const r = lab.compute({ ...lab.defaults, hours: 3 });
  close(r.cost, 1000 + 3 * (200 + 20 * 50), 1e-9, 'cost');
  close(r.revenue, 3 * 20 * 35, 1e-9, 'revenue');
  close(r.credit, 4600 - 2100, 1e-9, 'credit');
});

test('the credit leaves the unit exactly whole, and never takes profit away', () => {
  close(lab.compute(lab.defaults).net, 0, 1e-9, 'made whole');
  close(lab.compute({ ...lab.defaults, lmp: -10 }).net, 0, 1e-9, 'made whole at a negative LMP');
  close(lab.compute({ ...lab.defaults, lmp: 110 }).net, 0, 1e-9, 'at break-even');
  close(lab.compute({ ...lab.defaults, lmp: 111 }).net, 20, 1e-9, 'one dollar above break-even');
});

test('zero: revenue above cost pays nothing and the unit keeps its profit', () => {
  const r = lab.compute({ ...lab.defaults, lmp: 120 });
  close(r.gap, -200, 1e-9, 'gap');
  assert.equal(r.credit, 0);
  assert.equal(r.allocated, 0);
  assert.equal(r.rate, 0);
  assert.equal(r.reliabilityRate, 0);
  close(r.net, 200, 1e-9, 'net profit kept');
});

test('zero: no deviations leaves the credit unallocated, without dividing by zero', () => {
  const r = lab.compute({ ...lab.defaults, devLse1: 0, devLse2: 0, devInc: 0, devGen: 0 });
  assert.equal(r.deviationTotal, 0);
  assert.equal(r.rate, 0);
  assert.equal(r.unallocated, 1500);
  assert.ok(r.deviations.every((row) => row.share === 0));
  assert.deepEqual(r.warnings.length, 0);
});

test('zero: no load gives no reliability rate', () => {
  const r = lab.compute({ ...lab.defaults, load: 0 });
  assert.equal(r.reliabilityRate, 0);
});

test('zero: a unit on at no output has no break-even price and still costs', () => {
  const r = lab.compute({ ...lab.defaults, pmin: 0, mw: 0 });
  close(r.cost, 1200, 1e-9, 'start and no-load');
  assert.equal(r.revenue, 0);
  close(r.credit, 1200, 1e-9, 'credit');
  assert.equal(r.breakeven, null);
});

test('the two windows agree when both periods lose money', () => {
  const r = lab.compute({ ...lab.defaults, secondRevenue: 1000 });
  close(r.second.credit, 800, 1e-9, 'evening credit');
  close(r.byPeriod, 2300, 1e-9, 'by period');
  close(r.byDay, 2300, 1e-9, 'by day');
  close(r.allocated, 2300, 1e-9, 'the day charge covers both');
  close(r.rate, 2300 / 30, 1e-9, 'rate');
  const sentences = render({ ...lab.defaults, secondRevenue: 1000 }).printed.filter((entry) => typeof entry === 'string');
  assert.ok(sentences.some((line) => line.includes('2300')), 'the sentence names the whole day credit');
});

test('binding limit: output stays between Pmin and Pmax, with a message', () => {
  const low = lab.compute({ ...lab.defaults, mw: 5 });
  assert.equal(low.inputs.mw, 20);
  assert.equal(low.atPmin, true);
  assert.equal(low.warnings.length, 1);
  assert.match(low.warnings[0], /Üretim/);
  close(low.credit, 1500, 1e-9, 'credit at Pmin');

  const high = lab.compute({ ...lab.defaults, mw: 70 });
  assert.equal(high.inputs.mw, 50);
  assert.equal(high.atPmax, true);
  close(high.cost, 1000 + 200 + 50 * 50, 1e-9, 'cost at Pmax');
  close(high.revenue, 50 * 35, 1e-9, 'revenue at Pmax');
});

test('binding limit: at Pmin with LMP under the offer, more output means more credit', () => {
  const atMin = lab.compute({ ...lab.defaults, mw: 20 }).credit;
  const above = lab.compute({ ...lab.defaults, mw: 30 }).credit;
  close(above - atMin, 10 * (50 - 35), 1e-9, 'each extra MW loses the offer-LMP gap');
});

test('binding limit: at Pmax above the offer, energy margin shrinks the credit', () => {
  const preset = render({ ...lab.defaults }).presets.find((one) => one.label.includes('Pmax'));
  const r = lab.compute(preset.values);
  assert.equal(r.atPmax, true);
  assert.ok(r.inputs.lmp >= r.inputs.offer, 'a unit at Pmax is not priced under its offer');
  close(r.energyMargin, 500, 1e-9, 'energy margin');
  close(r.credit, 700, 1e-9, 'start and no-load less the margin');
  close(r.breakeven, 74, 1e-9, 'break-even');
});

test('Pmax below Pmin is corrected and reported', () => {
  const r = lab.compute({ ...lab.defaults, pmin: 40, pmax: 30, mw: 35 });
  assert.equal(r.inputs.pmax, 40);
  assert.equal(r.inputs.mw, 40);
  assert.equal(r.warnings.length, 2);
});

test('cap: the offer stops at the Order 831 limit of $2,000/MWh, with a message', () => {
  const r = lab.compute({ ...lab.defaults, offer: 2600 });
  assert.equal(r.inputs.offer, 2000);
  close(r.cost, 1000 + 200 + 20 * 2000, 1e-9, 'cost at the cap');
  assert.equal(r.warnings.length, 1);
  assert.match(r.warnings[0], /2\.000/);
  assert.equal(lab.compute({ ...lab.defaults, offer: 2000 }).warnings.length, 0, 'the cap is allowed');
});

test('cap: LMP stays between -500 and 3,700 $/MWh', () => {
  assert.equal(lab.compute({ ...lab.defaults, lmp: 9000 }).inputs.lmp, 3700);
  assert.equal(lab.compute({ ...lab.defaults, lmp: -9000 }).inputs.lmp, -500);
});

test('a negative LMP adds to what the unit must be made whole for', () => {
  const r = lab.compute({ ...lab.defaults, lmp: -10 });
  close(r.revenue, -200, 1e-9, 'revenue');
  close(r.credit, 2400, 1e-9, 'credit');
});

test('text or missing numbers are refused instead of reaching the screen', () => {
  assert.throws(() => lab.compute({ ...lab.defaults, lmp: Number.NaN }), /sayı/);
  assert.throws(() => lab.compute({ ...lab.defaults, offer: Number.POSITIVE_INFINITY }), /sayı/);
  assert.throws(() => lab.compute({ ...lab.defaults, offer: '50' }), /sayı/);
});

test('the formula shows the numbers it uses, including each deviation', () => {
  const { printed } = render({ ...lab.defaults });
  const lines = printed.find((entry) => Array.isArray(entry)).join(' ');
  assert.match(lines, /14\.00 \+ 6\.00 \+ 6\.00 \+ 4\.00/);
  assert.match(lines, /\\max\(2200\.00 - 700\.00,\\ 0\) = 1500\.00/);
  assert.match(lines, /= 110\.00/);
});

test('the chart: credit is the gap down to zero, kinked exactly at break-even', () => {
  const { result, printed } = render({ ...lab.defaults });
  const spec = printed.find((entry) => entry && entry.series);
  const [cost, revenue, credit] = spec.series;
  assert.equal(spec.marker, result.inputs.lmp);
  credit.points.forEach(([price, value], i) => {
    close(value, Math.max(cost.points[i][1] - revenue.points[i][1], 0), 1e-9, `credit at ${price}`);
  });
  const kink = credit.points.find(([price]) => price === result.breakeven);
  assert.ok(kink, 'break-even is a plotted point');
  assert.equal(kink[1], 0);
  assert.ok(credit.points.some(([price]) => price === result.inputs.lmp), 'marker lands on a point');
  const prices = credit.points.map(([price]) => price);
  assert.ok(prices.every((price, i) => i === 0 || price > prices[i - 1]), 'prices rise');
});

test('the chart: the lines run to round axis ends, so the end labels sit on them', () => {
  const ends = (inputs) => {
    const spec = render(inputs).printed.find((entry) => entry && entry.series);
    const prices = spec.series[0].points.map(([price]) => price);
    return [prices[0], prices[prices.length - 1]];
  };
  assert.deepEqual(ends({ ...lab.defaults }), [0, 200]);
  assert.deepEqual(ends({ ...lab.defaults, lmp: -10 }), [-50, 200], 'a negative LMP stays on the chart');
});

test('nothing unreadable reaches the screen, in any preset or at any edge', () => {
  const { presets, printed } = render({ ...lab.defaults });
  assertClean(printed);
  assert.ok(presets.length >= 4);
  assert.ok(presets.some((preset) => JSON.stringify(preset.values) === JSON.stringify(lab.defaults)));
  for (const preset of presets) {
    assert.equal(
      Object.keys(preset.values).join(),
      Object.keys(lab.defaults).join(),
      `${preset.label} must set every input, or it leaves the last preset behind`,
    );
    assertClean(render({ ...preset.values }).printed);
  }
  const edges = [
    { pmin: 0, mw: 0 },
    { pmin: 0, mw: 0, start: 0, noLoad: 0, offer: 0 },
    { lmp: 0 },
    { lmp: -100 },
    { lmp: -9000 },
    { lmp: 9000 },
    { offer: 99999 },
    { hours: 0 },
    { load: 0 },
    { mw: 30 },
    { mw: 50, lmp: 60 },
    { devLse1: 0, devLse2: 0, devInc: 0, devGen: 0 },
    { devLse1: -5 },
    { secondCost: 0, secondRevenue: 0 },
  ];
  for (const edge of edges) assertClean(render({ ...lab.defaults, ...edge }).printed);
});
