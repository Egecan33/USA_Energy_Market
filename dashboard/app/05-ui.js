// Small shared pieces. All text arrives through KB.h, so none of it can become markup.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, s, fmt } = KB;

  let uid = 0;
  const nextId = (stem) => {
    uid += 1;
    return `${stem}-${uid}`;
  };

  // The page's sign for "nothing here yet": a dead section behind an open breaker.
  function deadSection() {
    return s('svg', { viewBox: '0 0 120 24', 'aria-hidden': 'true' },
      s('line', { x1: 0, y1: 12, x2: 52, y2: 12, stroke: 'currentColor', 'stroke-width': 2 }),
      s('rect', { x: 53, y: 5, width: 14, height: 14, fill: 'none', stroke: 'currentColor', 'stroke-width': 2 }),
      s('line', { x1: 68, y1: 12, x2: 120, y2: 12, stroke: 'currentColor', 'stroke-width': 2, 'stroke-dasharray': '4 4' }));
  }

  // page: true when this state is the whole page, so it carries the h1.
  function empty({ title, text, how, action, page }) {
    return h('div', { class: 'empty' },
      deadSection(),
      h(page ? 'h1' : 'h2', null, title),
      text ? h('p', null, text) : null,
      how ? h('p', { class: 'empty__how' }, how) : null,
      action ? h('div', null, action) : null);
  }

  function pageHead(title, lead, extra) {
    return h('header', { class: 'page-head' },
      h('h1', null, title),
      lead ? h('p', { class: 'lede' }, lead) : null,
      extra || null);
  }

  // A definition list set in a line. Pairs with an empty value are left out.
  function facts(pairs) {
    const rows = pairs.filter(([, value]) => value !== '' && value !== null && value !== undefined);
    if (!rows.length) return null;
    return h('dl', { class: 'facts', lang: KB.language },
      rows.map(([label, value]) => h('div', null, h('dt', null, label), h('dd', null, value))));
  }

  function select({ label, options, value, onChange }) {
    const id = nextId('select');
    const control = h('select', {
      class: 'select',
      id,
      onchange: (event) => onChange(event.target.value),
    }, options.map((option) => h('option', { value: option.value }, option.label)));
    control.value = value;
    return h('div', { class: 'field' }, h('label', { class: 'field__label', for: id }, label), control);
  }

  function textField({ label, placeholder, value, onInput }) {
    const id = nextId('field');
    const control = h('input', {
      class: 'input',
      id,
      type: 'search',
      autocomplete: 'off',
      spellcheck: 'false',
      placeholder,
      value: value || '',
      oninput: (event) => onInput(event.target.value),
    });
    return h('div', { class: 'field' }, h('label', { class: 'field__label', for: id }, label), control);
  }

  function pager({ page, size, total, onPage }) {
    const pages = Math.max(1, Math.ceil(total / size));
    const first = total ? page * size + 1 : 0;
    const last = Math.min(total, (page + 1) * size);
    return h('nav', { class: 'pager', 'aria-label': KB.t('view.pages') },
      h('button', {
        class: 'btn btn--small',
        type: 'button',
        disabled: page <= 0,
        onclick: () => onPage(page - 1),
      }, KB.t('view.previous')),
      h('span', { class: 'pager__where num' }, KB.t('view.page.range', { first: fmt.int(first), last: fmt.int(last), total: fmt.int(total) })),
      h('button', {
        class: 'btn btn--small',
        type: 'button',
        disabled: page >= pages - 1,
        onclick: () => onPage(page + 1),
      }, KB.t('view.next')));
  }

  // Arrow keys move between tabs, as the ARIA tab pattern expects. The bar updates itself,
  // so a view only redraws what sits under it and the focused tab stays in place.
  function tabs({ items, active, onChange, label }) {
    const pick = (id) => {
      buttons.forEach((button) => {
        const on = button.dataset.tab === id;
        button.setAttribute('aria-selected', String(on));
        button.setAttribute('tabindex', on ? '0' : '-1');
      });
      onChange(id);
    };

    const buttons = items.map((item) => h('button', {
      class: 'tab',
      type: 'button',
      role: 'tab',
      'data-tab': item.id,
      'aria-selected': String(item.id === active),
      tabindex: item.id === active ? '0' : '-1',
      onclick: () => pick(item.id),
    }, item.label, item.count === undefined ? null : h('span', { class: 'tab__count num' }, fmt.int(item.count))));

    return h('div', {
      class: 'tabs',
      role: 'tablist',
      'aria-label': label,
      onkeydown: (event) => {
        const delta = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
        if (!delta) return;
        event.preventDefault();
        const position = buttons.indexOf(document.activeElement);
        const target = buttons[(position + delta + buttons.length) % buttons.length];
        target.focus();
        pick(target.dataset.tab);
      },
    }, buttons);
  }

  // Headings of the open text. Buttons, because a hash link here would change the route.
  function toc(headings, body) {
    const wanted = headings.length
      ? headings
      : [...body.querySelectorAll('h2[id], h3[id]')].map((el) => ({
        id: el.id,
        text: el.textContent,
        level: Number(el.tagName[1]),
      }));
    const rows = wanted
      .map((heading) => ({ ...heading, element: body.querySelector(`[id="${CSS.escape(String(heading.id))}"]`) }))
      .filter((heading) => heading.element && heading.level <= 3);
    if (!rows.length) return { element: null, destroy() {} };

    const buttons = new Map();
    const list = h('ul', null, rows.map((row) => {
      const button = h('button', {
        type: 'button',
        lang: body.lang || null,
        onclick: () => {
          row.element.setAttribute('tabindex', '-1');
          row.element.scrollIntoView();
          row.element.focus({ preventScroll: true });
        },
      }, row.text);
      buttons.set(row.element, button);
      return h('li', { class: row.level > 2 ? 'is-sub' : null }, button);
    }));

    let observer = null;
    if ('IntersectionObserver' in window) {
      const visible = new Set();
      observer = new IntersectionObserver((entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) visible.add(entry.target);
          else visible.delete(entry.target);
        }
        const current = rows.find((row) => visible.has(row.element));
        if (!current) return;
        for (const [element, button] of buttons) {
          button.classList.toggle('is-current', element === current.element);
        }
      }, { rootMargin: '0px 0px -70% 0px' });
      rows.forEach((row) => observer.observe(row.element));
    }

    return {
      element: h('nav', { class: 'toc', lang: KB.language, 'aria-label': KB.t('view.headings.on.this.page') },
        h('p', { class: 'toc__title' }, KB.t('view.on.this.page')), list),
      destroy() {
        if (observer) observer.disconnect();
      },
    };
  }

  // Asks inside the page and resolves to true or false. The safe choice has the focus.
  function confirm({ title, text, confirmLabel, cancelLabel }) {
    return new Promise((resolve) => {
      const dialog = h('dialog', { class: 'overlay confirm', 'aria-labelledby': 'confirm-title' });
      const finish = (answer) => {
        dialog.close();
        dialog.remove();
        resolve(answer);
      };
      const cancel = h('button', { class: 'btn', type: 'button', onclick: () => finish(false) }, cancelLabel || KB.t('view.cancel'));
      dialog.append(
        h('h2', { id: 'confirm-title' }, title),
        h('p', null, text),
        h('div', { class: 'confirm__actions' },
          cancel,
          h('button', { class: 'btn btn--primary', type: 'button', onclick: () => finish(true) }, confirmLabel)),
      );
      dialog.addEventListener('cancel', (event) => {
        event.preventDefault();
        finish(false);
      });
      document.body.append(dialog);
      dialog.showModal();
      cancel.focus();
    });
  }

  // One tooltip for the page. Content is built with KB.h, and Escape dismisses it.
  const tip = {
    element: null,

    ensure() {
      if (!this.element) {
        this.element = h('div', { class: 'tip', role: 'tooltip', id: 'kb-tip', hidden: true });
        document.body.append(this.element);
        document.addEventListener('keydown', (event) => {
          if (event.key === 'Escape') this.hide();
        });
        window.addEventListener('scroll', () => this.hide(), { passive: true });
      }
      return this.element;
    },

    show(anchor, content) {
      const element = this.ensure();
      element.replaceChildren(...[].concat(content));
      element.hidden = false;
      const box = anchor.getBoundingClientRect();
      const size = element.getBoundingClientRect();
      const margin = 8;
      const left = Math.max(margin, Math.min(box.left, window.innerWidth - size.width - margin));
      const below = box.bottom + 6;
      const top = below + size.height + margin > window.innerHeight ? box.top - size.height - 6 : below;
      element.style.left = `${left}px`;
      element.style.top = `${Math.max(margin, top)}px`;
    },

    hide() {
      if (this.element) this.element.hidden = true;
    },
  };

  // Arrow keys across items that carry data-col and data-row. One Tab stop for the whole set.
  function rovingGrid(root, selector) {
    root.addEventListener('keydown', (event) => {
      const current = event.target instanceof Element ? event.target.closest(selector) : null;
      if (!current) return;
      const items = [...root.querySelectorAll(selector)];
      const col = Number(current.dataset.col);
      const row = Number(current.dataset.row);
      const place = (item) => ({ item, col: Number(item.dataset.col), row: Number(item.dataset.row) });
      const nearest = (candidates, score) => candidates.sort((a, b) => score(a) - score(b))[0];
      const all = items.map(place);
      let found = null;
      if (event.key === 'ArrowDown') {
        found = nearest(all.filter((p) => p.col === col && p.row > row), (p) => p.row);
      } else if (event.key === 'ArrowUp') {
        found = nearest(all.filter((p) => p.col === col && p.row < row), (p) => -p.row);
      } else if (event.key === 'ArrowRight') {
        const cols = all.filter((p) => p.col > col);
        const nextCol = Math.min(...cols.map((p) => p.col));
        found = nearest(cols.filter((p) => p.col === nextCol), (p) => Math.abs(p.row - row));
      } else if (event.key === 'ArrowLeft') {
        const cols = all.filter((p) => p.col < col);
        const nextCol = Math.max(...cols.map((p) => p.col));
        found = nearest(cols.filter((p) => p.col === nextCol), (p) => Math.abs(p.row - row));
      } else if (event.key === 'Home') {
        found = all[0];
      } else if (event.key === 'End') {
        found = all[all.length - 1];
      } else {
        return;
      }
      if (!found) return;
      event.preventDefault();
      items.forEach((item) => item.setAttribute('tabindex', '-1'));
      found.item.setAttribute('tabindex', '0');
      found.item.focus();
    });
  }

  const STATUS = () => ({ plan: KB.t('view.planned'), taslak: KB.t('view.draft'), dogrulandi: KB.t('view.verified') });

  KB.ui = {
    nextId,
    deadSection,
    empty,
    pageHead,
    facts,
    select,
    textField,
    pager,
    tabs,
    toc,
    confirm,
    tip,
    rovingGrid,
    sourceNotice: (language) => language !== KB.language && language === 'tr'
      ? h('p', { class: 'source-language', lang: KB.language, role: 'note' }, KB.t('view.source.turkish')) : null,
    statusName: (status) => STATUS()[status] || status || '',
    pillarList: (pillars) => (Array.isArray(pillars) ? pillars.map(KB.pillarName).join(', ') : ''),
  };
})();
