import { selectLabLanguage } from './lab-test-language.mjs';
// Expected values come from the Python-checked examples in the research notes:
//   note 13-calc-capacity-adequacy.md
//     Calculation 1.1 (priced requirement), 1.2 (Net CONE), 1.3 (the curve and the collar),
//     and the d_pjm_rpm.py output for the 2028/29 RTO and COMED curves and BRA result
//   note 18-verification-calc-b.md
//     correction C2, the 2029/30 curve with the FRR obligation subtracted
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

function loadLab() {
  const source = readFileSync(new URL('../labs/vrr-egrisi.js', import.meta.url), 'utf8');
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

const BASE = { coneYear: 233111, easYear: 137559, rref: 0.76, rr: 158712.4, supply: 158712.4, collar: 'var' };
const at = (changes) => lab.compute({ ...BASE, ...changes });

// 2028/29 posted UCAP values, turned back into the ICAP $/MW-yr the lab takes.
const year2829 = (coneUcap, easUcap) => ({
  coneYear: coneUcap * 0.79 * 365,
  easYear: easUcap * 0.79 * 365,
  rref: 0.79,
});

test('the lab registers itself with defaults and pure compute', () => {
  assert.equal(lab.id, 'vrr-egrisi');
  assert.equal(typeof lab.compute, 'function');
  assert.equal(typeof lab.mount, 'function');
  const before = JSON.stringify(lab.defaults);
  lab.compute(lab.defaults);
  assert.equal(JSON.stringify(lab.defaults), before, 'compute must not change its inputs');
});

test('the opening state is the note 13 2029/30 RTO example', () => {
  for (const [key, value] of Object.entries(BASE)) assert.equal(lab.defaults[key], value, key);
});

test('note 13, 1.3: the 2029/30 RTO curve', () => {
  const r = at({});
  close(r.coneDay, 638.660, 0.0005, 'CONE per day');
  close(r.easDay, 376.874, 0.0005, 'EAS per day');
  close(r.p1, 594.48, 0.005, 'P1');
  close(r.p2, 297.24, 0.005, 'P2');
  close(r.cap, 337.83, 0.005, 'cap');
  close(r.floor, 181.91, 0.005, 'floor');
  close(r.q1, 157125, 0.5, 'Q1');
  close(r.q2, 161093, 0.5, 'Q2');
  close(r.q3, 168235, 0.5, 'Q3');
  close(r.qa, 160551, 0.5, 'Qa');
  close(r.qc, 163864, 0.5, 'Qc');
});

test('note 13, 1.3: price at exactly the requirement, with and without the collar', () => {
  const r = at({});
  close(r.uncappedAtTarget, 475.58, 0.005, 'uncapped');
  close(r.priceAtTarget, 337.83, 0.005, 'capped');
  assert.equal(r.capBindsAtTarget, true);
});

test('note 13, 1.3: the 0.2 × CONE branch is the smaller one in the example', () => {
  const r = at({});
  close(r.branchCone, 127.732, 0.0005, '0.2 × CONE');
  close(r.branchNet, 451.804, 0.0005, '1.15 × CONE − 0.75 × EAS');
  assert.equal(r.p1Branch, 'net');
});

test('note 13, 1.2: Net CONE and Gross CONE in UCAP terms', () => {
  const r = at({});
  close(r.netConeIcap, 261.786, 0.0005, 'Net CONE ICAP');
  close(r.netConeUcap, 344.46, 0.005, 'Net CONE UCAP');
  close(r.grossConeUcap, 840.34, 0.005, 'Gross CONE UCAP');
});

test('note 13, open discrepancy: reading point 2 as divided twice gives 391.10', () => {
  close(at({}).literalP2, 391.10, 0.005, 'literal P2');
});

test('note 13, 1.1: the requirement priced at the collar for a year', () => {
  const r = at({});
  close(r.annual, 19.57e9, 0.005e9, 'annual at RR');
  close(r.rr * r.floor * 365, 10.54e9, 0.005e9, 'the same MW at the floor');
});

test('note 18, C2: 2029/30 with the FRR obligation subtracted', () => {
  const r = at({ rr: 147779.5, supply: 147779.5 });
  close(r.qa, 149491.7, 0.1, 'point a');
  close(r.q2, 149996.2, 0.1, 'kink');
  close(r.qc, 152576.5, 0.1, 'floor line starts');
  close(r.q3, 156646.3, 0.1, 'point d');
  close(r.cap, 337.83, 0.005, 'prices do not move');
  close(r.priceAtTarget, 337.83, 0.005, 'the collar still binds at the target');
  close(r.annual, 18.22e9, 0.005e9, 'RPM-only requirement priced at the cap');
});

test('note 13 output and C2: the 2028/29 RTO curve, posted corners', () => {
  const r = at({ ...year2829(776.14, 450.448), rr: 145149.085 });
  close(r.p1, 554.72, 0.005, 'P1');
  close(r.cap, 325.00, 0.005, 'cap');
  close(r.floor, 175.00, 0.005, 'floor');
  assert.deepEqual([...r.points].map((point) => point.id), ['a', 'b', 'c', 'd']);
  close(r.points[0].price, 325.00, 0.005, 'a price');
  close(r.points[0].mw, 146703.0, 0.2, 'a MW');
  close(r.points[1].price, 277.36, 0.005, 'b price');
  close(r.points[1].mw, 147326.3, 0.2, 'b MW');
  close(r.points[2].price, 175.00, 0.005, 'c price');
  close(r.points[2].mw, 149736.8, 0.2, 'c MW');
  close(r.points[3].price, 175.00, 0.005, 'd price');
  close(r.points[3].mw, 153858.0, 0.2, 'd MW');
});

test('note 13 output: the 2028/29 BRA result sits on the cap', () => {
  const r = at({ ...year2829(776.14, 450.448), rr: 145149.085, supply: 138317.8 });
  close(r.price, 325.00, 0.005, 'clearing price');
  close(r.shortfall, 6831.3, 0.1, 'shortfall');
  close(r.annual, 16.4e9, 0.05e9, 'auction value');
  close(r.uncappedPrice, 554.72, 0.005, 'PJM simulated uncapped price');
});

test('note 13, 1.3: when the cap is under P2 the kink is gone (COMED 2028/29)', () => {
  const r = at({ ...year2829(860.07, 283.19), rr: 24186.2 / 1.06, supply: 23000 });
  close(r.p1, 776.69, 0.01, 'P1');
  assert.ok(r.cap < r.p2, 'the cap is under P2');
  assert.deepEqual([...r.points].map((point) => point.id), ['a', 'b', 'c']);
  close(r.points[0].mw, 23327.0, 0.5, 'a MW');
  close(r.points[1].price, 175.00, 0.005, 'b is the floor intersection');
  close(r.points[1].mw, 23723.5, 0.5, 'b MW');
  close(r.points[2].mw, 24186.2, 0.01, 'c is Q3 at the floor');
});

test('clearing on the upper slope, checked by hand', () => {
  const r = at({ supply: 161000 });
  const slope = (r.p1 - r.p2) / (r.q2 - r.q1);
  close(r.price, r.p1 - slope * (161000 - r.q1), 1e-9, 'price');
  close(r.price, 304.21, 0.005, 'by hand: 594.479 − (297.239 / 3967.81) × 3874.72');
  assert.equal(r.segment, 'upper');
});

test('clearing on the lower slope, checked by hand', () => {
  const r = at({ supply: 162000 });
  close(r.price, 259.50, 0.005, 'by hand: 297.239 × (168235.14 − 162000) / 7142.06');
  assert.equal(r.segment, 'lower');
});

test('a binding cap: short supply clears at the cap', () => {
  const r = at({ supply: 155000 });
  close(r.price, r.cap, 1e-9, 'price');
  close(r.uncappedPrice, r.p1, 1e-9, 'uncapped stays at P1');
  close(r.shortfall, 3712.4, 1e-6, 'shortfall');
  assert.equal(r.segment, 'cap');
});

test('a binding floor: long supply clears at the floor', () => {
  const r = at({ supply: 165000 });
  close(r.price, r.floor, 1e-9, 'price');
  assert.ok(r.uncappedPrice < r.floor, 'the line has fallen under the floor');
  close(r.shortfall, -6287.6, 1e-6, 'a surplus is a negative shortfall');
  assert.equal(r.segment, 'floor');
});

test('past Q3 nothing more clears, and the price stays at the floor', () => {
  const r = at({ supply: 170000 });
  close(r.price, r.floor, 1e-9, 'price');
  close(r.cleared, r.q3, 1e-9, 'cleared stops at Q3');
  assert.equal(r.beyondCurve, true);
  close(r.annual, r.q3 * r.floor * 365, 1e-3, 'annual uses cleared MW');
  assert.equal(at({ supply: 168000 }).beyondCurve, false);
});

test('zero supply clears nothing at the cap', () => {
  const r = at({ supply: 0 });
  close(r.price, r.cap, 1e-9, 'price');
  assert.equal(r.cleared, 0);
  assert.equal(r.annual, 0);
  close(r.shortfall, 158712.4, 1e-9, 'shortfall');
});

test('when P1 is under the dollar cap, point 1 is the cap', () => {
  const r = at({ coneYear: 120000, easYear: 100000, supply: 150000 });
  close(r.p1, ((1.15 * 120000 - 0.75 * 100000) / 365) / 0.76, 1e-9, 'P1');
  close(r.cap, r.p1, 1e-12, 'cap');
  close(r.qa, r.q1, 1e-9, 'the cap line ends at Q1');
  assert.equal(r.capIsPoint1, true);
  assert.equal(r.points[0].id, 'a');
  close(r.points[0].mw, r.q1, 1e-9, 'a sits at Q1');
});

test('a higher E&AS lowers the curve; a lower accreditation raises the collar', () => {
  assert.ok(at({ easYear: 160000 }).p1 < at({}).p1);
  close(at({ rref: 0.79 }).cap, 325.00, 0.005, 'Calc 1.1: 79% gives $325.00');
  close(at({ rref: 0.79 }).floor, 175.00, 0.005, 'floor at 79%');
});

test('the 0.2 × CONE branch takes over when E&AS is large', () => {
  const r = at({ easYear: 300000 });
  assert.equal(r.p1Branch, 'cone');
  close(r.p1, (0.2 * (233111 / 365)) / 0.76, 1e-9, 'P1');
});

test('a cap under the floor: the curve is flat at the floor and the case is flagged', () => {
  const r = at({ easYear: 300000 });
  assert.ok(r.cap < r.floor);
  assert.equal(r.inverted, true);
  assert.equal(r.flat, true);
  for (const supply of [0, 150000, 160000, 165000]) {
    close(at({ easYear: 300000, supply }).price, r.floor, 1e-9, `price at ${supply}`);
  }
  assert.deepEqual([...r.points].map((point) => point.id), ['a']);
  close(r.points[0].mw, r.q3, 1e-9, 'the flat line ends at Q3');
});

test('no collar: 2030/31 shape on the same numbers', () => {
  const r = at({ collar: 'yok' });
  close(r.price, 475.58, 0.005, 'price at RR');
  close(r.floor, 0, 0, 'no floor');
  close(r.cap, r.p1, 1e-12, 'the top line is P1');
  assert.equal(r.capBindsAtTarget, false);
  assert.deepEqual([...r.points].map((point) => point.id), ['a', 'b', 'c']);
  close(r.points[2].price, 0, 1e-12, 'ends at zero');
  close(r.points[2].mw, r.q3, 1e-9, 'at Q3');
  assert.equal(at({ collar: 'yok', supply: 170000 }).price, 0);
});

test('zero CONE and zero E&AS stay finite, with and without the collar', () => {
  const collared = at({ coneYear: 0, easYear: 0 });
  close(collared.p1, 0, 0, 'P1');
  close(collared.price, collared.floor, 1e-9, 'the floor still stands');
  const bare = at({ coneYear: 0, easYear: 0, collar: 'yok' });
  assert.equal(bare.price, 0);
  assert.equal(bare.annual, 0);
  assert.equal(bare.inverted, false);
});

test('zero E&AS: only CONE drives point 1', () => {
  close(at({ easYear: 0 }).p1, (1.15 * (233111 / 365)) / 0.76, 1e-9, 'P1');
});

test('the curve never rises and has no jumps', () => {
  for (const changes of [{}, { rr: 24000, ...year2829(860.07, 283.19) }, { collar: 'yok' }, { easYear: 300000 }]) {
    const base = at(changes);
    const prices = [];
    const stride = base.rr / 4000;
    for (let q = base.rr * 0.97; q <= base.q3; q += stride) {
      prices.push(at({ ...changes, supply: q }).price);
    }
    // No step can fall further than the steepest sloped line does over one stride.
    const steepest = ((base.p1 - base.p2) / (base.q2 - base.q1)) * stride;
    for (let i = 1; i < prices.length; i += 1) {
      assert.ok(prices[i] <= prices[i - 1] + 1e-9, 'never rises');
      assert.ok(prices[i - 1] - prices[i] <= steepest + 1e-6, 'no jump');
    }
  }
});

for (const [name, changes, pattern] of [
  ['ELCC of zero', { rref: 0 }, /ELCC/],
  ['ELCC over one', { rref: 1.2 }, /ELCC/],
  ['negative CONE', { coneYear: -1 }, /CONE/],
  ['negative E&AS', { easYear: -1 }, /E&AS/],
  ['zero requirement', { rr: 0 }, /gereksinim/i],
  ['negative supply', { supply: -5 }, /arz/i],
  ['text instead of a number', { rr: 'yok' }, /gereksinim/i],
  ['not a number', { coneYear: Number.NaN }, /CONE/],
]) {
  test(`out of range gives a clear message: ${name}`, () => {
    assert.throws(() => at(changes), pattern);
  });
}

// A stand-in for the runtime api that keeps what mount declares.
function mountLab() {
  const seen = { presets: [], formula: [], table: [], text: [], chart: [], notes: [], inputs: {}, example: '' };
  const num = (value, decimals) => Number(value).toFixed(decimals === undefined ? 2 : decimals);
  const api = {
    values: { ...lab.defaults },
    format: { num, money: (value) => num(value, 0), int: (value) => num(value, 0) },
    example(text) { seen.example = text; },
    presets(list) { seen.presets = list; },
    group() {},
    number(key, options) { seen.inputs[key] = options; },
    slider(key, options) { seen.inputs[key] = options; },
    choice(key, options) { seen.inputs[key] = options; },
    formula(fn) { seen.formula.push(fn); },
    table(fn) { seen.table.push(fn); },
    chart(fn) { seen.chart.push(fn); },
    text(fn) { seen.text.push(fn); },
    note(text) { seen.notes.push(text); },
  };
  lab.mount({}, api);
  return { seen, api };
}

function render(seen, values) {
  const r = lab.compute(values);
  const tex = (value, decimals) => Number(value).toFixed(decimals === undefined ? 2 : decimals);
  const lines = [];
  for (const fn of seen.formula) lines.push(...[].concat(fn(values, r, tex)));
  for (const fn of seen.table) lines.push(JSON.stringify(fn(values, r)));
  for (const fn of seen.text) lines.push(fn(values, r));
  const charts = seen.chart.map((fn) => fn(values, r));
  return { r, lines, charts };
}

const { seen } = mountLab();

test('it opens as a marked example, and every input has a unit and limits', () => {
  assert.match(seen.example, /Örnek/);
  for (const [key, options] of Object.entries(seen.inputs)) {
    if (key === 'collar') continue;
    assert.ok(options.unit, `${key} unit`);
    assert.notEqual(options.min, undefined, `${key} min`);
    assert.notEqual(options.max, undefined, `${key} max`);
  }
  assert.ok(seen.inputs.collar, 'the collar is a choice');
});

test('it gives the C2 warning with its date, and the other US curve shapes', () => {
  const all = seen.notes.join(' ');
  assert.match(all, /FRR, 2026-11-04'te kontrol edildi.*10\/27\/26.*147\.779,5 MW/);
  assert.match(all, /147\.779,5 MW/);
  assert.match(all, /NYISO/);
  assert.match(all, /MISO ve ISO-NE/);
});

test('the supply slider brackets the curve and every preset, and the box limits stand', () => {
  const { min, max } = seen.inputs.supply;
  for (const preset of seen.presets) {
    const v = preset.values;
    const r = lab.compute(v);
    assert.ok(min(v) <= v.supply && v.supply <= max(v), `${preset.label} supply`);
    assert.ok(min(v) <= r.q1 && r.q3 <= max(v), `${preset.label} curve`);
  }
  assert.throws(() => at({ supply: 600001 }), /arz/i);
  assert.equal(at({ supply: 600000 }).cleared, at({}).q3);
});

const SCREENS = [
  ['default', {}],
  ['upper slope', { supply: 161000 }],
  ['lower slope', { supply: 162000 }],
  ['floor', { supply: 165000 }],
  ['past Q3', { supply: 170000 }],
  ['zero supply', { supply: 0 }],
  ['cap under the floor', { easYear: 300000 }],
  ['P1 as the cap', { coneYear: 120000, easYear: 100000, supply: 150000 }],
  ['kink gone', { ...year2829(860.07, 283.19), rr: 24186.2 / 1.06, supply: 23000 }],
  ['no collar', { collar: 'yok' }],
  ['no collar past Q3', { collar: 'yok', supply: 170000 }],
  ['zero CONE', { coneYear: 0, easYear: 0 }],
  ['zero CONE, no collar', { coneYear: 0, easYear: 0, collar: 'yok' }],
];

const BAD_TEXT = /NaN|undefined|Infinity|null/;

for (const [name, changes] of SCREENS) {
  test(`nothing broken reaches the screen: ${name}`, () => {
    const { lines, charts } = render(seen, { ...BASE, ...changes });
    for (const line of lines) assert.doesNotMatch(String(line), BAD_TEXT);
    for (const chart of charts) {
      assert.ok(chart.series.length >= 1);
      for (const series of chart.series) {
        assert.equal(series.points.length, chart.series[0].points.length, 'series share their x values');
        for (const [x, y] of series.points) {
          assert.ok(Number.isFinite(x) && Number.isFinite(y), `point ${x}, ${y}`);
        }
      }
      const xs = chart.series[0].points.map((point) => point[0]);
      for (let i = 1; i < xs.length; i += 1) assert.ok(xs[i] > xs[i - 1], 'x values ascend');
      assert.ok(xs.includes(chart.marker), 'the supply marker sits on a plotted x');
    }
  });
}

test('every preset fills every input and renders cleanly', () => {
  assert.ok(seen.presets.length >= 4);
  for (const preset of seen.presets) {
    assert.deepEqual(Object.keys(preset.values).sort(), Object.keys(lab.defaults).sort(), preset.label);
    const { lines } = render(seen, preset.values);
    for (const line of lines) assert.doesNotMatch(String(line), BAD_TEXT, preset.label);
  }
});

test('the formula shows the current numbers', () => {
  const { lines } = render(seen, { ...BASE });
  const text = lines.join('\n');
  for (const number of ['594.48', '297.24', '337.83', '181.91', '734.459', '282.655']) {
    assert.ok(text.includes(number), `formula shows ${number}`);
  }
});

test('the formula follows the segment the supply lands on', () => {
  const formula = (changes) => render(seen, { ...BASE, ...changes }).lines.join('\n');
  assert.ok(formula({ supply: 161000 }).includes('304.21'), 'upper slope substitutes the price');
  assert.ok(formula({ supply: 162000 }).includes('259.50'), 'lower slope substitutes the price');
});

test('the real 2028/29 preset lands on the posted result', () => {
  const preset = seen.presets.find((one) => one.label.includes('2028/29'));
  const r = lab.compute(preset.values);
  close(r.p1, 554.72, 0.01, 'P1');
  close(r.price, 325.00, 0.005, 'clearing price');
  close(r.shortfall, 6831.3, 0.1, 'shortfall');
});

test('the FRR preset uses the C2 requirement', () => {
  const preset = seen.presets.find((one) => one.label.includes('FRR'));
  assert.equal(preset.values.rr, 147779.5);
});

test('the sentences change with the case', () => {
  const said = (changes) => render(seen, { ...BASE, ...changes }).lines.join(' ');
  assert.match(said({ supply: 170000 }), /Q_3|Q3/);
  assert.match(said({ easYear: 300000 }), /tanımlamıyor/);
  assert.match(said({ supply: 165000 }), /taban/i);
});

test('the chart paints the collared curve last, so the shared slope stays visible', () => {
  const [chart] = render(seen, { ...BASE }).charts;
  assert.deepEqual([...chart.series].map((one) => one.name), ["Collar'sız çizgi", 'VRR, tavan ve tabanlı']);
  const curve = chart.series[1].points;
  const r = lab.compute(BASE);
  const kink = curve.find(([q]) => q === r.q2);
  close(kink[1], r.p2, 1e-9, 'the kink is a plotted point');
  assert.equal(chart.x.format(r.q3 + 1), '', 'a tick past the data stays blank');
  assert.notEqual(chart.x.format(r.q3), '', 'a tick on the data prints');
});

test('with no collar the table drops the row that would repeat the price', () => {
  const table = (changes) => JSON.stringify(render(seen, { ...BASE, ...changes }).lines);
  assert.match(table({}), /Collar'sız çizginin fiyatı/);
  assert.doesNotMatch(table({ collar: 'yok' }), /Collar'sız/);
});

test('with no collar the copy never talks about a cap or a floor that is not there', () => {
  const said = (changes) => render(seen, { ...BASE, collar: 'yok', ...changes }).lines.join(' ');
  const short = said({ supply: 150000 });
  assert.match(short, /Q₁ noktasında ya da solunda/);
  assert.match(short, /150000\.0 \\le Q_1/);
  assert.doesNotMatch(short, /tavan \$/);
  assert.doesNotMatch(said({ supply: 160000 }), /tavan ve taban bu noktada/);
  const long = said({ supply: 170000 });
  assert.match(long, /fiyat sıfıra indi/);
  assert.match(long, /170000\.0 \\ge Q_3/);
  assert.equal(render(seen, { ...BASE, collar: 'yok' }).charts[0].series[0].name, 'VRR');
});
