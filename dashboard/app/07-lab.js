// Calculator runtime. A lab file calls KB.registerLab({ id, title, defaults, compute, mount })
// and mount(el, api) only declares inputs and outputs. The api keeps them in step:
//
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

  function createApi(lab, parts) {
    const values = copy(lab.defaults || {});
    const inputs = [];
    const outputs = [];
    let targetInputs = parts.inputs;
    let exampleBar = null;
    let presetButtons = [];

    function refresh() {
      let result = null;
      let failure = null;
      try {
        result = lab.compute(values);
      } catch (error) {
        failure = error;
      }
      parts.problem.hidden = !failure;
      parts.problem.textContent = failure ? `Bu girdilerle hesap yapılamadı: ${failure.message}` : '';
      // A refused input must not sit beside numbers from the input before it.
      parts.outputs.hidden = Boolean(failure);
      if (result) outputs.forEach((update) => update(values, result));
      for (const { button, preset } of presetButtons) {
        const on = Object.entries(preset).every(([key, value]) => values[key] === value);
        button.setAttribute('aria-pressed', String(on));
      }
      if (exampleBar) exampleBar();
    }

    function setValue(key, value) {
      values[key] = value;
      inputs.forEach((sync) => sync(key));
      refresh();
    }

    const inputText = (value, decimals) => (decimals === undefined ? String(value) : String(Number(Number(value).toFixed(decimals))));

    function row(label, unit, help, control, id) {
      const helpId = help ? `${id}-help` : null;
      if (helpId) control.setAttribute('aria-describedby', helpId);
      targetInputs.append(h('div', { class: 'lab-field' },
        h('label', { class: 'field__label', for: id }, label),
        h('div', { class: 'lab-field__control' }, control, unit ? h('span', { class: 'lab-field__unit' }, unit) : null),
        help ? h('p', { class: 'lab-field__help', id: helpId }, help) : null));
    }

    function numberInput(key, options, id) {
      const input = h('input', {
        class: 'input lab-number num',
        id,
        type: 'number',
        step: options.step === undefined ? 'any' : options.step,
        min: typeof options.min === 'number' ? options.min : null,
        max: typeof options.max === 'number' ? options.max : null,
        oninput: () => {
          const next = input.valueAsNumber;
          const valid = Number.isFinite(next);
          input.setAttribute('aria-invalid', String(!valid));
          if (valid) setValue(key, next);
        },
      });
      inputs.push((changed) => {
        if ((changed === undefined || changed === key) && document.activeElement !== input) {
          input.value = inputText(values[key], options.decimals);
          input.removeAttribute('aria-invalid');
        }
      });
      return input;
    }

    const api = {
      values,
      format: { num: fmt.num, money: fmt.money, int: fmt.int },

      example(text) {
        const reset = h('button', {
          class: 'linkish',
          type: 'button',
          onclick: () => {
            Object.assign(values, copy(lab.defaults));
            inputs.forEach((sync) => sync());
            refresh();
          },
        }, 'Örneğe dön');
        const note = h('span', null, text);
        const bar = h('p', { class: 'lab__example' }, note, ' ', reset);
        parts.head.append(bar);
        exampleBar = () => {
          const untouched = JSON.stringify(values) === JSON.stringify(lab.defaults);
          reset.hidden = untouched;
          note.textContent = untouched ? text : 'Değerleri değiştirdin, sonuçlar artık örnek değil.';
        };
      },

      presets(list) {
        const buttons = list.map((preset) => {
          const button = h('button', {
            class: 'btn btn--small',
            type: 'button',
            'aria-pressed': 'false',
            onclick: () => {
              Object.assign(values, copy(preset.values));
              inputs.forEach((sync) => sync());
              refresh();
            },
          }, preset.label);
          presetButtons.push({ button, preset: preset.values });
          return button;
        });
        parts.head.append(h('div', { class: 'lab__presets', role: 'group', 'aria-label': 'Hazır durumlar' }, buttons));
      },

      group(title) {
        targetInputs = h('fieldset', { class: 'lab-group' }, h('legend', null, title));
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
          step: options.step === undefined ? 1 : options.step,
          'aria-label': options.label,
          oninput: () => setValue(key, range.valueAsNumber),
        });
        inputs.push((changed) => {
          range.min = limit('min', 0);
          range.max = limit('max', 100);
          if (changed === undefined || changed === key) range.value = values[key];
          range.setAttribute('aria-valuetext', `${fmt.num(values[key], options.decimals || 0)} ${options.unit || ''}`.trim());
        });
        row(options.label, options.unit, options.help, box, id);
        targetInputs.lastChild.insertBefore(range, targetInputs.lastChild.children[2] || null);
      },

      choice(key, options) {
        const id = KB.ui.nextId('lab');
        const control = h('select', {
          class: 'select',
          id,
          onchange: () => setValue(key, control.value),
        }, options.options.map((option) => h('option', { value: option.value }, option.label)));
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
            renderTex(line, tex);
            return line;
          }));
        });
      },

      table(fn) {
        const box = h('div', { class: 'table-wrap' });
        parts.outputs.append(box);
        outputs.push((v, result) => {
          const table = fn(v, result);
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
        parts.outputs.append(box);
        outputs.push((v, result) => {
          latest = fn(v, result);
          KB.chart.draw(box, latest);
        });
        if ('ResizeObserver' in window) {
          let width = 0;
          const observer = new ResizeObserver(() => {
            if (box.clientWidth !== width) {
              width = box.clientWidth;
              if (latest) KB.chart.draw(box, latest);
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
          line.textContent = text || '';
        });
      },

      note(text) {
        parts.outputs.append(h('p', { class: 'lab__note' }, text));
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
    if (!lab) {
      const meta = KB.idx ? KB.idx.lab.get(id) : null;
      host.replaceChildren(h('p', { class: 'lab-missing' },
        `${meta && meta.title ? meta.title : id} için hesaplayıcı henüz yazılmadı. `
        + `Dosya dashboard/labs/${id}.js olarak eklenince burada açılır.`));
      return () => {};
    }
    const parts = {
      head: h('div', { class: 'lab__head' }),
      inputs: h('div', { class: 'lab__inputs' }),
      outputs: h('div', { class: 'lab__outputs' }),
      problem: h('p', { class: 'lab__problem', role: 'alert', hidden: true }),
      teardown: [],
    };
    const root = h('section', { class: 'lab', 'aria-label': `Hesaplayıcı: ${lab.title}` });
    if (settings.title) {
      root.append(h('h3', { class: 'lab__title' }, h('a', { href: `#lab-${id}` }, settings.title)));
    }
    root.append(parts.head, h('div', { class: 'lab__grid' }, parts.inputs, h('div', { class: 'lab__results' }, parts.problem, parts.outputs)));
    host.replaceChildren(root);
    try {
      const api = createApi(lab, parts);
      lab.mount(root, api);
      api.start();
    } catch (error) {
      console.error(error);
      host.replaceChildren(h('p', { class: 'lab-missing' }, `${lab.title} açılamadı. Ayrıntı tarayıcı konsolunda.`));
    }
    return () => parts.teardown.forEach((stop) => stop());
  };
})();
