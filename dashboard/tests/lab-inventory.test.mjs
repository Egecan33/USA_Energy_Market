import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import { readFileSync } from 'node:fs';
import { Element } from './lab-dom.mjs';
import { loadLabRuntime } from './lab-runtime.mjs';
const baseline = JSON.parse(readFileSync(new URL('./fixtures/lab-baseline.json', import.meta.url), 'utf8'));

// Use the bundled parser, independently of the fake DOM used to exercise runtime events.
const parser = {};
vm.runInNewContext(readFileSync(new URL('../vendor/katex/katex.min.js', import.meta.url), 'utf8'), parser);

test('both languages render all 13 defaults and 70 presets with valid TeX and stable controls', () => {
  const { KB, context } = loadLabRuntime();
  let formulas = 0;
  const errors = [];
  context.window.katex = {
    render(tex, host) {
      try { parser.katex.renderToString(tex, { throwOnError: true, strict: false }); }
      catch (error) { errors.push(`${KB.language}: ${tex}: ${error.message}`); }
      host.textContent = tex;
      formulas += 1;
    },
  };
  let renders = 0;
  for (const language of ['en', 'tr']) {
    KB.language = language;
    for (const row of baseline.labs) {
      const original = KB.getLab(row.id), declared = [], presets = [];
      KB.registerLab({ ...original, mount(el, api) {
        const localizedApi = new Proxy(api, { get(target, key) {
          if (['number', 'slider', 'choice'].includes(key)) return (name, options) => {
            const entry = { kind: key, key: name };
            for (const field of ['min', 'max', 'step', 'decimals']) if (typeof options[field] === 'number') entry[field] = options[field];
            if (options.options) entry.choices = options.options.map((option) => option.value);
            declared.push(entry);
            return target[key](name, options);
          };
          if (key === 'presets') return (items) => { presets.push(...items.map((item) => item.values)); return target.presets(items); };
          return target[key];
        } });
        original.mount(el, localizedApi);
      } });
      const host = new Element();
      const stop = KB.mountLab(host, row.id, { instanceKey: `${language}:${row.id}` });
      assert.equal(JSON.stringify(declared), JSON.stringify(row.controls), `${language}/${row.id}: ranges, steps and machine enums`);
      assert.equal(JSON.stringify(presets), JSON.stringify(row.presets.map((preset) => preset.values)), `${row.id}: original preset values`);
      const validate = () => {
        assert.doesNotMatch(host.textContent, /NaN|\{p\d+\}/, `${language}/${row.id}: incomplete output`);
        if (language === 'en') assert.doesNotMatch(host.textContent, /[çğıöşüÇĞİÖŞÜ]/, `${row.id}: untranslated output`);
        assert.equal(host.querySelector('.lab__problem').hidden, true, `${row.id}: valid scenario`);
        renders += 1;
      };
      validate();
      for (const button of host.querySelectorAll('button').filter((el) => el.attrs['aria-pressed'] !== undefined)) { button.dispatch('click'); validate(); }
      stop();
      KB.registerLab(original);
    }
  }
  assert.equal(renders, (13 + 70) * 2);
  assert.ok(formulas > 1000);
  assert.deepEqual(errors, []);
});
