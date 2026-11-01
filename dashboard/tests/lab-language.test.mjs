import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { Element } from './lab-dom.mjs';
import { loadLabRuntime as load } from './lab-runtime.mjs';

test('lab copy is scoped, interpolated, English by default and does not mutate results', () => {
  const { KB } = load();
  KB.registerLab({ id: 'test', title: 'Test', defaults: { amount: 2 }, strings: { en: { amount: 'Amount', outcome: 'Paid {n}', invalid: 'Amount must be positive.' }, tr: { amount: 'Tutar', outcome: 'Ödenen {n}', invalid: 'Tutar pozitif olmalı.' } }, compute(v) { if (v.amount < 0) throw new Error('Tutar pozitif olmalı.'); return { label: 'Ödenen', number: v.amount }; }, mount(_el, api) { api.number('amount', { label: api.t('amount') }); api.text((v, result) => { assert.equal(result.label, 'Ödenen'); return api.t('outcome', { n: result.number }); }); } });
  const host = new Element();
  KB.mountLab(host, 'test', { instanceKey: 'test' });
  assert.match(host.textContent, /Amount/);
  assert.match(host.textContent, /Paid 2/);
  const input = host.querySelector('input'); input.value = '-1'; input.dispatch('input');
  assert.match(host.textContent, /Amount must be positive/);
  assert.ok(host.querySelector('.lab__outputs').hidden);
});

test('language remount preserves independent input values and chart table/cursor', () => {
  const { KB } = load();
  const a = new Element(), b = new Element();
  let stopA = KB.mountLab(a, 'spark-spread', { instanceKey: 'page:spark-spread' });
  const stopB = KB.mountLab(b, 'spark-spread', { instanceKey: 'lesson:spark:spark-spread:0' });
  const field = a.querySelector('input'); field.value = '80'; field.dispatch('input');
  const details = a.querySelector('details'); details.open = true; details.dispatch('toggle');
  const svg = a.querySelector('svg'); svg.dispatch('focus'); svg.dispatch('keydown', { key: 'ArrowRight' });
  const readout = a.querySelector('.chart__readout').textContent;
  const cursor = a.querySelector('.chart__readout-x').textContent.split(': ').at(-1);
  stopA(); stopB(); KB.language = 'tr';
  stopA = KB.mountLab(a, 'spark-spread', { instanceKey: 'page:spark-spread' });
  KB.mountLab(b, 'spark-spread', { instanceKey: 'lesson:spark:spark-spread:0' });
  assert.equal(Number(a.querySelector('input').value), 80);
  assert.equal(Number(b.querySelector('input').value), KB.getLab('spark-spread').defaults.P);
  assert.equal(a.querySelector('details').open, true);
  assert.equal(a.querySelector('.chart__readout').hidden, false);
  assert.ok(readout.length > 0);
  assert.equal(a.querySelector('.chart__readout-x').textContent.split(': ').at(-1).replace(',', '.'), cursor);
  stopA();
});

test('all actual calculators render English defaults and presets without changing enum values', () => {
  const { KB } = load();
  for (const lab of KB.labs.values()) {
    assert.ok(lab.strings?.en && lab.strings?.tr, `${lab.id}: bilingual catalogue`);
    const host = new Element();
    const stop = KB.mountLab(host, lab.id, { instanceKey: `page:${lab.id}` });
    assert.doesNotMatch(host.textContent, /[çğıöşüÇĞİÖŞÜ]/, `${lab.id}: English defaults`);
    for (const button of host.querySelectorAll('button').filter((el) => el.attrs['aria-pressed'] !== undefined)) {
      button.dispatch('click');
      assert.doesNotMatch(host.textContent, /[çğıöşüÇĞİÖŞÜ]/, `${lab.id}: preset ${button.textContent}`);
    }
    for (const select of host.querySelectorAll('select')) for (const option of select.children) assert.ok(option.getAttribute('value'), 'machine options retain values');
    stop();
  }
});

 test('translation does not reinterpret English words introduced by another phrase', () => {
  const { KB } = load();
  const lab = KB.getLab('zirve-yuku');
  assert.equal(KB.labText(lab, '4CP tarifesiyle çarpsaydın $3 bulurdun. Bu, bölenin küçüldüğünü atlar ve $2 yanılır.'),
    'Multiplying by the 4CP tariff would give $3. That overlooks the smaller divisor and is wrong by $2.');
});

 test('invalid compute messages are translated for every original invalid case', () => {
  const { KB } = load();
  const baseline = JSON.parse(readFileSync(new URL('./fixtures/lab-baseline.json', import.meta.url), 'utf8'));
  let checked = 0;
  for (const row of baseline.labs) for (const scenario of row.cases) {
    const lab = KB.getLab(row.id);
    if (scenario.error) {
      const shown = KB.labText(lab, scenario.error);
      assert.doesNotMatch(shown, /[çğıöşüÇĞİÖŞÜ]|\{p\d+\}/, `${row.id}, ${scenario.name}: ${shown}`);
      checked += 1;
    } else {
      const inputs = { ...lab.defaults, ...scenario.values };
      if (scenario.nonfinite) inputs[scenario.nonfinite.key] = Number(scenario.nonfinite.value);
      const result = lab.compute(inputs);
      for (const message of [result.problem, ...(result.problems || []), ...(result.warnings || [])].filter(Boolean)) {
        const shown = KB.labText(lab, message);
        assert.doesNotMatch(shown, /[çğıöşüÇĞİÖŞÜ]|\{p\d+\}|\bmilyon\b|\bgirilen\b/, `${row.id}, ${scenario.name}: ${shown}`);
      }
    }
  }
  assert.equal(checked, 913);
});
 test('chart table state survives redraw before its delayed toggle event', () => {
  const { KB } = load(); const host = new Element();
  KB.mountLab(host, 'spark-spread', { instanceKey: 'page:spark-spread' });
  host.querySelector('details').open = true;
  const field = host.querySelector('input'); field.value = '80'; field.dispatch('input');
  assert.equal(host.querySelector('details').open, true);
});
 test('English presentation uses English grouping in help and errors', () => {
  const { KB } = load(); const host = new Element();
  KB.mountLab(host, 'spark-spread');
  assert.match(host.textContent, /Range: −?[-]?1,000 to 10,000/);
  assert.equal(KB.labText(KB.getLab('pai-ceza'), 'Net CONE 0 ile 2.000 $/MW-gün arasında olmalı.'), 'Net CONE must be between 0 and 2,000 $/MW-day.');
});

 test('English formula percentages preserve valid TeX syntax', () => {
  const { KB } = load(); const host = new Element();
  KB.mountLab(host, 'spark-spread');
  const formulas = host.querySelector('.lab__formula').textContent;
  assert.match(formulas, /48\{\.\}7\\%/);
  assert.doesNotMatch(formulas, /\\48/);
});

 test('nested validation details keep the full translated label and numeric range', () => {
  const { KB } = load();
  assert.equal(KB.labText(KB.getLab('gelir-hesabi'), 'Brüt tesis (gross plant): 0 ile 500.000 milyon $ arasında olmalı, girilen 1.000.000.000.000.'),
    'Gross plant: must be between 0 and 500,000 million $; entered 1,000,000,000,000.');
});

 test('invalid drafts and reset buttons survive a language remount', () => {
  const { KB } = load(); const host = new Element();
  const stop = KB.mountLab(host, 'spark-spread', { instanceKey: 'page:spark-spread' });
  const input = host.querySelector('input'); input.value = ''; input.dispatch('input');
  stop(); KB.language = 'tr';
  KB.mountLab(host, 'spark-spread', { instanceKey: 'page:spark-spread' });
  assert.equal(host.querySelector('input').value, '');
  assert.equal(host.querySelector('input').getAttribute('aria-invalid'), 'true');
  assert.equal(host.querySelector('.lab__outputs').hidden, true);
  assert.equal(host.querySelector('.lab__problem').hidden, false);
  const reset = host.querySelectorAll('button').find((button) => button.textContent === 'Örneğe dön');
  assert.equal(reset.hidden, false, 'reset must be available to a real user');
  reset.dispatch('click');
  assert.equal(host.querySelector('.lab__outputs').hidden, false);
  assert.equal(host.querySelector('.lab__problem').hidden, true);
  assert.equal(Number(host.querySelector('input').value), KB.getLab('spark-spread').defaults.P);
});

 test('cleanup disconnects calculator and chart observers across remounts', () => {
  const { KB, context } = load();
  const active = new Set();
  class Observer {
    observe() { active.add(this); }
    disconnect() { active.delete(this); }
  }
  context.MutationObserver = Observer;
  context.ResizeObserver = Observer; context.window.ResizeObserver = Observer;
  for (const id of ['ftr-getirisi', 'iki-uzlastirma']) {
    const host = new Element();
    const stop = KB.mountLab(host, id, { instanceKey: `page:${id}` });
    assert.ok(active.size >= 2);
    stop(); stop();
    assert.equal(active.size, 0, `${id}: disconnected observers`);
  }
});

 test('calculator and unavailable presentation explicitly use interface language', () => {
  const { KB } = load();
  for (const language of ['en', 'tr']) {
    KB.language = language;
    for (const id of ['spark-spread', 'not-available']) {
      const host = new Element();
      KB.mountLab(host, id);
      assert.equal(host.children[0].getAttribute('lang'), language);
    }
  }
});

 test('multi-chart SVG and summary identities are distinct across stable lab instances', () => {
  const { KB } = load(); const keys = [];
  for (const instanceKey of ['page:iki-uzlastirma', 'lesson:test:iki-uzlastirma:0']) {
    const host = new Element();
    const stop = KB.mountLab(host, 'iki-uzlastirma', { instanceKey });
    const controls = [...host.querySelectorAll('svg'), ...host.querySelectorAll('summary')];
    const before = controls.map(control => control.getAttribute('data-focus-key'));
    assert.ok(before.every(Boolean));
    keys.push(...before);
    stop(); KB.language = 'tr';
    KB.mountLab(host, 'iki-uzlastirma', { instanceKey });
    assert.deepEqual([...host.querySelectorAll('svg'), ...host.querySelectorAll('summary')]
      .map(control => control.getAttribute('data-focus-key')), before);
  }
  assert.equal(new Set(keys).size, keys.length);
});

 test('blank drafts immediately suppress previous results and visible reset clears them', () => {
  const { KB } = load(); const host = new Element();
  KB.mountLab(host, 'spark-spread');
  const field = host.querySelector('input'); field.value = ''; field.dispatch('input');
  assert.equal(host.querySelector('.lab__outputs').hidden, true);
  assert.equal(host.querySelector('.lab__problem').hidden, false);
  assert.match(host.querySelector('.lab__problem').textContent, /valid number/i);
  const reset = host.querySelector('.lab__example').querySelector('button');
  assert.equal(reset.hidden, false);
  reset.dispatch('click');
  assert.equal(Number(field.value), KB.getLab('spark-spread').defaults.P);
  assert.equal(host.querySelector('.lab__outputs').hidden, false);
  assert.equal(host.querySelector('.lab__problem').hidden, true);
});
