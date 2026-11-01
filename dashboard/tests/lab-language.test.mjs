import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import { readFileSync, readdirSync } from 'node:fs';
import { Element, documentStub } from './lab-dom.mjs';

function load() {
  const context = { window: {}, document: documentStub(), URL, console };
  vm.createContext(context);
  const run = (file) => vm.runInContext(readFileSync(new URL(`../${file}`, import.meta.url), 'utf8'), context);
  run('app/00-core.js');
  const KB = context.window.KB; context.KB = KB;
  KB.language = 'en';
  const messages = { en: {}, tr: {} };
  KB.addMessages = (rows) => Object.keys(rows).forEach((lang) => Object.assign(messages[lang], rows[lang]));
  KB.t = (key, params = {}) => (messages[KB.language][key] || key).replace(/\{(\w+)\}/g, (_, name) => params[name] ?? `{${name}}`);
  KB.ui = { nextId: (() => { let id = 0; return () => `test-${++id}`; })() };
  run('app/01-text.js');
  // The test explicitly loads the calculator copy when it exists, so missing copy is a failure.
  if (readdirSync(new URL('../app/', import.meta.url)).includes('01-zlab-copy.js')) run('app/01-zlab-copy.js');
  run('app/06-chart.js');
  run('app/07-lab.js');
  for (const file of readdirSync(new URL('../labs/', import.meta.url))) run(`labs/${file}`);
  return { KB, context };
}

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
  stopA(); stopB(); KB.language = 'tr';
  stopA = KB.mountLab(a, 'spark-spread', { instanceKey: 'page:spark-spread' });
  KB.mountLab(b, 'spark-spread', { instanceKey: 'lesson:spark:spark-spread:0' });
  assert.equal(Number(a.querySelector('input').value), 80);
  assert.equal(Number(b.querySelector('input').value), KB.getLab('spark-spread').defaults.P);
  assert.equal(a.querySelector('details').open, true);
  assert.equal(a.querySelector('.chart__readout').hidden, false);
  assert.ok(readout.length > 0);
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
