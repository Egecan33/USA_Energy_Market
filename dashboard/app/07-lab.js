// Calculator runtime. A lab file calls KB.registerLab({ id, title, defaults, compute, mount })
// and mount(el, api) only declares inputs and outputs. The api keeps them in step:
//
//   api.onCleanup(fn)    disconnects a lab observer or listener when the instance unmounts
//   api.values            live inputs, starting as a copy of defaults
//   api.format            { num(value, decimals), money(value), int(value) }
//   api.example(text)     says the opening state is an example, with a way back to it
//   api.presets(list)     [{ label, values }] buttons that fill the inputs
//   api.group(title)      starts a named group of inputs
//   api.number(key, opt)  { label, unit, min, max, step, decimals, help }
//   api.slider(key, opt)  same, and min or max may be a function of the values
//   api.choice(key, opt)  { label, options: [{ value, label }], help }
//   api.formula(fn)       fn(values, result, tex) returns TeX lines; tex(number, decimals)
//   api.table(fn)         fn(values, result) returns { caption, columns, rows }; a row is
//                         an array of cells, or { total: true, cells }
//   api.chart(fn)         fn(values, result) returns a spec for KB.chart.draw
//   api.text(fn)          fn(values, result) returns a sentence, or '' to hide it
//   api.note(text)        a fixed remark under the results
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  KB.labs = new Map();

  KB.registerLab = function registerLab(definition) {
    if (definition && definition.id) KB.labs.set(definition.id, definition);
  };

  KB.getLab = (id) => KB.labs.get(id) || null;

  const copy = (value) => JSON.parse(JSON.stringify(value));

  const texNumber = (value, decimals) => {
    const digits = decimals === undefined ? (Number.isInteger(value) ? 0 : 2) : decimals;
    return fmt.num(value, digits).replace('−', '-').replace(/\./g, '{.}').replace(/,/g, '{,}');
  };

  function renderTex(host, tex) {
    if (window.katex) {
      try {
        window.katex.render(tex, host, { displayMode: true, throwOnError: false, strict: false });
        return;
      } catch (error) {
        // Falls through to the plain source, which still carries the numbers.
      }
    }
    host.replaceChildren(h('code', null, tex));
  }

  // A presentation-only adapter: it never traverses compute inputs or results.
  // The tr catalogue supplies source phrases and named-placeholder templates; the en
  // catalogue supplies their translations. Captured fragments are themselves presented,
  // so conditional labels inside a sentence are translated without changing machine enums.
  const translators = new WeakMap();
  const escapePattern = (text) => text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  function translator(lab) {
    if (translators.has(lab)) return translators.get(lab);
    const source = lab.strings && lab.strings.tr || {};
    const target = lab.strings && lab.strings.en || {};
    const pairs = Object.entries(source).filter(([key, text]) => text && target[key] && text !== target[key]);
    const exact = new Map(pairs.map(([key, text]) => [text, target[key]]));
    const templates = pairs.filter(([, text]) => /\{p\d+\}/.test(text)).map(([key, text]) => {
      const names = [...text.matchAll(/\{(p\d+)\}/g)].map((match) => match[1]);
      const chunks = text.split(/\{p\d+\}/);
      // Validation templates distinguish numeric ranges from multiword labels.
      // Without these constraints "Minimum run time" can split into two parameters.
      const numeric = new Set();
      for (const match of text.matchAll(/\{(p\d+)\} ile \{(p\d+)\}/g)) { numeric.add(match[1]); numeric.add(match[2]); }
      for (const match of text.matchAll(/(?:Girilen: |girilen |Hesap )\{(p\d+)\}/g)) numeric.add(match[1]);
      const bus = /^Bara \{(p\d+)\}/.exec(text);
      if (bus) numeric.add(bus[1]);
      const percent = /^%\{(p\d+)\}$/.exec(text);
      if (percent) numeric.add(percent[1]);
      const numberPattern = '([-−]?(?:[0-9][0-9.,]*(?:e[+-]?[0-9]+)?|NaN|Infinity))';
      const pattern = escapePattern(chunks[0]) + names.map((name, i) =>
        (numeric.has(name) ? numberPattern : '([\\s\\S]*)') + escapePattern(chunks[i + 1])).join('');
      return { pattern, names, translated: target[key], weight: chunks.join('').length };
    }).sort((a, b) => b.weight - a.weight);
    const words = [...exact.keys()].filter((text) => !/\{p\d+\}/.test(text)).sort((a, b) => b.length - a.length);
    const staticPattern = words.length ? new RegExp(words.map(escapePattern).join('|'), 'g') : null;
    function present(value, depth = 0) {
      if (typeof value !== 'string' || KB.language === 'tr') return value;
      if (depth && lab.errorNumberLocale === 'tr' && /^[-−]?\d+(?:\.\d{3})*(?:,\d+)?$/.test(value)) {
        const decimals = (value.split(',')[1] || '').length;
        return fmt.num(Number(value.replace('−', '-').replace(/\./g, '').replace(',', '.')), decimals);
      }
      if (exact.has(value) && !/\{p\d+\}/.test(value)) return exact.get(value);
      if (depth < 16) {
        // Translate one source match at a time. Never feed newly translated English
        // back into source matching (for example the letters "ve" inside "give").
        for (const whole of [true, false]) for (const rule of templates) {
          const pattern = whole ? `^${rule.pattern}$` : rule.pattern + (rule.pattern.endsWith('([\\s\\S]*)') ? '$' : '');
          const match = new RegExp(pattern).exec(value);
          if (!match || !match[0]) continue;
          const params = Object.fromEntries(rule.names.map((name, i) => [name, present(match[i + 1], depth + 1)]));
          const translated = rule.translated.replace(/\{(p\d+)\}/g, (_, name) => params[name]);
          return present(value.slice(0, match.index), depth + 1) + translated
            + present(value.slice(match.index + match[0].length), depth + 1);
        }
      }
      return staticPattern ? value.replace(staticPattern, (match) => exact.get(match)) : value;
    }
    translators.set(lab, present);
    return present;
  }
  KB.labText = (lab, text) => translator(lab)(text);

  const snapshots = new Map();
  const mountedHosts = new WeakMap();

  function createApi(lab, parts, state) {
    const values = copy(state.values || lab.defaults || {});
    state.values = values;
    const drafts = state.drafts || (state.drafts = {});
    const present = translator(lab);
    const display = (value) => {
      if (typeof value === 'string') return present(value);
      if (Array.isArray(value)) return value.map(display);
      if (value && typeof value === 'object') return Object.fromEntries(Object.entries(value).map(([key, item]) => [key, display(item)]));
      return value;
    };
    const presentTex = (tex) => {
      if (KB.language === 'tr') return tex;
      // Translate TeX prose only. Generic sentence templates can consume operators,
      // braces or escaped percent signs, so the mathematical source stays opaque.
      return tex.replace(/(\\(?:text|mathrm)\{)([^{}]*)(\})/g,
        (_, start, text, end) => start + present(text).replace(/(^|[^\\])\$/g, '$1\\$') + end)
        .replace(/\\%([-−]?[\d.,{}]+)/g, '$1\\%');
    };
    let chartIndex = 0;
    const inputs = [];
    const outputs = [];
    let targetInputs = parts.inputs;
    let exampleBar = null;
    let presetButtons = [];

    function refresh() {
      let result = null;
      let failure = null;
      const invalidDraft = Object.keys(drafts).length > 0;
      if (!invalidDraft) {
        try {
          result = lab.compute(values);
        } catch (error) {
          failure = error;
        }
      }
      parts.problem.hidden = !invalidDraft && !failure;
      parts.problem.textContent = invalidDraft ? KB.t('lab.invalidInput')
        : failure ? KB.t('lab.failed', { message: present(failure.message) }) : '';
      // A refused input must not sit beside numbers from the input before it.
      parts.outputs.hidden = invalidDraft || Boolean(failure);
      if (result) outputs.forEach((update) => update(values, result));
      for (const { button, preset } of presetButtons) {
        const on = Object.entries(preset).every(([key, value]) => values[key] === value);
        button.setAttribute('aria-pressed', String(on));
      }
      if (exampleBar) exampleBar();
    }

    function setValue(key, value) {
      values[key] = value;
      delete drafts[key];
      inputs.forEach((sync) => sync(key));
      refresh();
    }

    const inputText = (value, decimals) => (decimals === undefined ? String(value) : String(Number(Number(value).toFixed(decimals))));

    function row(label, unit, help, control, id) {
      const helpId = help ? `${id}-help` : null;
      if (helpId) control.setAttribute('aria-describedby', helpId);
      targetInputs.append(h('div', { class: 'lab-field' },
        h('label', { class: 'field__label', for: id }, present(label)),
        h('div', { class: 'lab-field__control' }, control, unit ? h('span', { class: 'lab-field__unit' }, present(unit)) : null),
        help ? h('p', { class: 'lab-field__help', id: helpId }, present(help)) : null));
    }

    function numberInput(key, options, id) {
      const input = h('input', {
        class: 'input lab-number num',
        id,
        type: 'number',
        'data-focus-key': `${parts.focusKey}:number:${key}`,
        step: options.step === undefined ? 'any' : options.step,
        min: typeof options.min === 'number' ? options.min : null,
        max: typeof options.max === 'number' ? options.max : null,
        oninput: () => {
          const next = input.valueAsNumber;
          const valid = Number.isFinite(next);
          input.setAttribute('aria-invalid', String(!valid));
          if (valid) setValue(key, next);
          else {
            drafts[key] = input.value;
            refresh();
          }
        },
      });
      inputs.push((changed) => {
        if ((changed === undefined || changed === key) && document.activeElement !== input) {
          input.value = Object.hasOwn(drafts, key) ? drafts[key] : inputText(values[key], options.decimals);
          if (Object.hasOwn(drafts, key)) input.setAttribute('aria-invalid', 'true');
          else input.removeAttribute('aria-invalid');
        }
      });
      return input;
    }

    const api = {
      values,
      t(key, params = {}) {
        const strings = lab.strings || {};
        const text = (strings[KB.language] || strings.en || {})[key] ?? (strings.tr || {})[key] ?? key;
        return text.replace(/\{(\w+)\}/g, (_, name) => params[name] === undefined ? `{${name}}` : present(String(params[name])));
      },
      format: { num: fmt.num, money: fmt.money, int: fmt.int },
      onCleanup(stop) { parts.teardown.push(stop); },

      example(text) {
        const reset = h('button', {
          class: 'linkish',
          type: 'button',
          'data-focus-key': `${parts.focusKey}:reset`,
          onclick: () => {
            Object.assign(values, copy(lab.defaults));
            Object.keys(drafts).forEach((key) => delete drafts[key]);
            inputs.forEach((sync) => sync());
            refresh();
          },
        }, KB.t('lab.reset'));
        const note = h('span', null, present(text));
        const bar = h('p', { class: 'lab__example' }, note, ' ', reset);
        parts.head.append(bar);
        exampleBar = () => {
          const untouched = !Object.keys(drafts).length && JSON.stringify(values) === JSON.stringify(lab.defaults);
          reset.hidden = untouched;
          note.textContent = untouched ? present(text) : KB.t('lab.changed');
        };
      },

      presets(list) {
        const buttons = list.map((preset, index) => {
          const button = h('button', {
            class: 'btn btn--small',
            type: 'button',
            'data-focus-key': `${parts.focusKey}:preset:${index}`,
            'aria-pressed': 'false',
            onclick: () => {
              Object.assign(values, copy(preset.values));
              Object.keys(drafts).forEach((key) => delete drafts[key]);
              inputs.forEach((sync) => sync());
              refresh();
            },
          }, present(preset.label));
          presetButtons.push({ button, preset: preset.values });
          return button;
        });
        parts.head.append(h('div', { class: 'lab__presets', role: 'group', 'aria-label': KB.t('lab.presets') }, buttons));
      },

      group(title) {
        targetInputs = h('fieldset', { class: 'lab-group' }, h('legend', null, present(title)));
        parts.inputs.append(targetInputs);
      },

      number(key, options) {
        const id = KB.ui.nextId('lab');
        row(options.label, options.unit, options.help, numberInput(key, options, id), id);
      },

      slider(key, options) {
        const id = KB.ui.nextId('lab');
        const box = numberInput(key, options, id);
        const limit = (bound, fallback) => {
          const value = options[bound];
          if (typeof value === 'function') return value(values);
          return value === undefined ? fallback : value;
        };
        const range = h('input', {
          class: 'lab-range',
          type: 'range',
          'data-focus-key': `${parts.focusKey}:range:${key}`,
          step: options.step === undefined ? 1 : options.step,
          'aria-label': present(options.label),
          oninput: () => setValue(key, range.valueAsNumber),
        });
        inputs.push((changed) => {
          range.min = limit('min', 0);
          range.max = limit('max', 100);
          if (changed === undefined || changed === key) range.value = values[key];
          range.setAttribute('aria-valuetext', `${fmt.num(values[key], options.decimals || 0)} ${present(options.unit || '')}`.trim());
        });
        row(options.label, options.unit, options.help, box, id);
        targetInputs.lastChild.insertBefore(range, targetInputs.lastChild.children[2] || null);
      },

      choice(key, options) {
        const id = KB.ui.nextId('lab');
        const control = h('select', {
          class: 'select',
          id,
          'data-focus-key': `${parts.focusKey}:choice:${key}`,
          onchange: () => setValue(key, control.value),
        }, options.options.map((option) => h('option', { value: option.value }, present(option.label))));
        inputs.push((changed) => {
          if (changed === undefined || changed === key) control.value = values[key];
        });
        row(options.label, options.unit, options.help, control, id);
      },

      formula(fn) {
        const box = h('div', { class: 'lab__formula' });
        parts.outputs.append(box);
        outputs.push((v, result) => {
          box.replaceChildren(...[].concat(fn(v, result, texNumber)).filter(Boolean).map((tex) => {
            const line = h('div', { class: 'lab__formula-line' });
            renderTex(line, presentTex(tex));
            return line;
          }));
        });
      },

      table(fn) {
        const box = h('div', { class: 'table-wrap' });
        parts.outputs.append(box);
        outputs.push((v, result) => {
          const table = display(fn(v, result));
          box.replaceChildren(h('table', { class: 'data-table' },
            table.caption ? h('caption', null, table.caption) : null,
            h('thead', null, h('tr', null, table.columns.map((column, i) => h('th', {
              scope: 'col',
              class: i ? 'is-right' : null,
            }, column)))),
            h('tbody', null, table.rows.map((entry) => {
              const cells = Array.isArray(entry) ? entry : entry.cells;
              return h('tr', { class: entry.total ? 'is-total' : null }, cells.map((cell, i) => (i
                ? h('td', { class: 'is-right' }, cell)
                : h('th', { scope: 'row' }, cell))));
            }))));
        });
      },

      chart(fn) {
        const box = h('div', { class: 'chart' });
        let latest = null;
        const index = chartIndex++;
        const chartState = state.charts[index] || (state.charts[index] = {});
        chartState.focusKey = `${parts.focusKey}:chart:${index}`;
        parts.outputs.append(box);
        parts.teardown.push(() => KB.chart.save(box, chartState));
        outputs.push((v, result) => {
          latest = display(fn(v, result));
          KB.chart.draw(box, latest, chartState);
        });
        if ('ResizeObserver' in window) {
          let width = 0;
          const observer = new ResizeObserver(() => {
            if (box.clientWidth !== width) {
              width = box.clientWidth;
              if (latest) KB.chart.draw(box, latest, chartState);
            }
          });
          observer.observe(box);
          parts.teardown.push(() => observer.disconnect());
        }
      },

      text(fn) {
        const line = h('p', { class: 'lab__result', 'aria-live': 'polite' });
        parts.outputs.append(line);
        outputs.push((v, result) => {
          const text = fn(v, result);
          line.hidden = !text;
          line.textContent = present(text) || '';
        });
      },

      note(text) {
        parts.outputs.append(h('p', { class: 'lab__note' }, present(text)));
      },

      start() {
        inputs.forEach((sync) => sync());
        refresh();
      },
    };

    return api;
  }

  // Draws a lab into host and returns a function that removes its observers.
  KB.mountLab = function mountLab(host, id, options) {
    const lab = KB.getLab(id);
    const settings = options || {};
    if (mountedHosts.has(host)) mountedHosts.get(host)();
    const key = settings.instanceKey || host;
    const state = snapshots.get(key) || { charts: [] };
    snapshots.set(key, state);
    if (!lab) {
      const meta = KB.idx ? KB.idx.lab.get(id) : null;
      host.replaceChildren(h('p', { class: 'lab-missing', lang: KB.language },
        KB.t('lab.missing', { title: meta && meta.title ? meta.title : id, id })));
      return () => {};
    }
    const parts = {
      focusKey: `lab:${settings.instanceKey || id}`,
      head: h('div', { class: 'lab__head' }),
      inputs: h('div', { class: 'lab__inputs' }),
      outputs: h('div', { class: 'lab__outputs' }),
      problem: h('p', { class: 'lab__problem', role: 'alert', hidden: true }),
      teardown: [],
    };
    const root = h('section', { class: 'lab', lang: KB.language, 'aria-label': KB.t('lab.label', { title: translator(lab)(lab.title) }) });
    if (settings.title) {
      root.append(h('h3', { class: 'lab__title' }, h('a', { href: `#lab-${id}` }, settings.title)));
    }
    root.append(parts.head, h('div', { class: 'lab__grid' }, parts.inputs, h('div', { class: 'lab__results' }, parts.problem, parts.outputs)));
    host.replaceChildren(root);
    try {
      const api = createApi(lab, parts, state);
      lab.mount(root, api);
      api.start();
    } catch (error) {
      console.error(error);
      host.replaceChildren(h('p', { class: 'lab-missing', lang: KB.language }, KB.t('lab.openFailed', { title: translator(lab)(lab.title) })));
    }
    let stopped = false;
    const stop = () => {
      if (stopped) return;
      stopped = true;
      parts.teardown.forEach((cleanup) => cleanup());
      if (mountedHosts.get(host) === stop) mountedHosts.delete(host);
    };
    mountedHosts.set(host, stop);
    return stop;
  };
})();
