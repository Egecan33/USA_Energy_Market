// Search across everything. The index is built once, after the first paint, and folds
// Turkish letters, so "uzlastirma" finds "uzlaştırma". Keyboard first: Cmd/Ctrl+K, arrows, Enter.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  const GROUPS = ['lesson', 'lab', 'term', 'guide', 'market', 'system', 'source', 'evidence'];
  const PER_GROUP = 6;
  const MAX_HITS = 400;
  const BODY_LIMIT = 8000;

  let docs = null;
  let index = null;
  let dialog = null;
  let input = null;
  let results = null;
  let flat = [];
  let selected = -1;
  let returnFocus = null;
  let keysHint = null;

  const plain = (html) => (typeof html === 'string' ? html.replace(/<[^>]*>/g, ' ').slice(0, BODY_LIMIT) : '');

  function collect() {
    const list = [];
    const add = (type, title, sub, route, body) => {
      if (title) list.push({ type, title: String(title), sub: sub || '', route, body: body || '' });
    };
    const { data } = KB;
    for (const lesson of KB.idx.course) {
      const written = data.lessons[lesson.id];
      add('lesson', lesson.title, `${lesson.code} ${lesson.track.title}`, `#ders-${lesson.id}`,
        [lesson.bridge, written ? plain(written.html) : ''].join(' '));
    }
    for (const lab of data.labs) add('lab', lab.title, lab.summary, `#lab-${lab.id}`, '');
    for (const term of data.terms) {
      add('term', term.name, term.tr || '', `#terim-${term.id}`,
        [...(Array.isArray(term.aliases) ? term.aliases : []), term.tr, term.definition].join(' '));
    }
    for (const guide of data.guides) {
      add('guide', guide.title, KB.t('search.guideEnglish'), `#rehber-${guide.id}`, plain(guide.html));
    }
    for (const market of data.markets) add('market', market.name, market.summary, `#piyasa-${market.id}`, '');
    for (const system of data.atlas.systems) add('system', system.name, system.owner, `#veri-${system.id}`, system.summary);
    for (const show of data.shows) add('source', show.name, KB.t('search.show'), `#kaynak-${show.id}`, show.focus);
    for (const episode of data.episodes) {
      add('source', episode.title, KB.library.showName(episode.show), `#kaynak-${episode.id}`, episode.one_liner);
    }
    for (const doc of data.documents) add('source', doc.title, doc.year ? String(doc.year) : '', `#kaynak-${doc.id}`, doc.why);
    for (const set of data.datasets) add('source', set.name, set.publisher, `#kaynak-${set.id}`, set.what);
    for (const item of data.evidence.items) {
      if (!item) continue;
      const known = KB.idx.document.has(item.source) || KB.idx.episode.has(item.source) || KB.idx.show.has(item.source);
      add('evidence', item.text, item.source_title, known ? `#kaynak-${item.source}` : '#kanit', '');
    }
    return list;
  }

  function prepare() {
    if (index) return;
    docs = collect();
    index = new KB.PrefixIndex();
    docs.forEach((doc, id) => index.add(id, doc.title, doc.body));
    index.freeze();
  }

  function setSelected(position) {
    selected = position;
    flat.forEach((option, i) => {
      option.setAttribute('aria-selected', String(i === position));
      if (i === position) {
        option.scrollIntoView({ block: 'nearest' });
        input.setAttribute('aria-activedescendant', option.id);
      }
    });
    if (position < 0) input.removeAttribute('aria-activedescendant');
  }

  function go(route) {
    close();
    if (window.location.hash === route) KB.refreshView();
    else window.location.hash = route;
  }

  function draw(query) {
    const text = query.trim();
    flat = [];
    selected = -1;
    input.removeAttribute('aria-activedescendant');
    if (!text) {
      results.replaceChildren(h('p', { class: 'search__hint' }, KB.t('search.hint')));
      return;
    }
    prepare();
    const hits = index.search(text, MAX_HITS).map((id) => docs[id]);
    if (!hits.length) {
      results.replaceChildren(h('p', { class: 'search__hint' }, KB.t('search.empty')));
      return;
    }
    const sections = GROUPS.map((type) => {
      const label = KB.t(`search.${type}`);
      const rows = hits.filter((doc) => doc.type === type).slice(0, PER_GROUP);
      if (!rows.length) return null;
      return h('section', { class: 'search__group', role: 'group', 'aria-label': label },
        h('p', { class: 'search__label', 'aria-hidden': 'true' }, label),
        rows.map((doc) => {
          const option = h('a', {
            class: 'search__row',
            href: doc.route,
            role: 'option',
            id: KB.ui.nextId('hit'),
            'aria-selected': 'false',
            tabindex: '-1',
            onclick: (event) => {
              event.preventDefault();
              go(doc.route);
            },
            onpointermove: () => {
              const position = flat.indexOf(option);
              if (position !== selected) setSelected(position);
            },
          }, h('span', { class: 'search__title' }, doc.title),
          doc.sub ? h('span', { class: 'search__sub' }, doc.sub) : null);
          flat.push(option);
          return option;
        }));
    }).filter(Boolean);
    results.replaceChildren(...sections);
    setSelected(0);
  }

  function ensureDialog() {
    if (dialog) return;
    results = h('div', { class: 'search__results', id: 'search-results', role: 'listbox', 'aria-label': KB.t('search.results') });
    input = h('input', {
      class: 'search__input',
      type: 'text',
      autocomplete: 'off',
      spellcheck: 'false',
      role: 'combobox',
      'aria-expanded': 'true',
      'aria-controls': 'search-results',
      'aria-label': KB.t('search.label'),
      placeholder: KB.t('search.label'),
      oninput: () => draw(input.value),
      onkeydown: (event) => {
        if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
          event.preventDefault();
          if (!flat.length) return;
          const delta = event.key === 'ArrowDown' ? 1 : -1;
          setSelected((selected + delta + flat.length) % flat.length);
        } else if (event.key === 'Enter' && flat[selected]) {
          event.preventDefault();
          go(flat[selected].getAttribute('href'));
        } else if (event.key === 'Escape') {
          event.preventDefault();
          close();
        }
      },
    });
    keysHint = h('p', { class: 'search__keys' }, KB.t('search.keys'));
    dialog = h('dialog', { class: 'overlay search', 'aria-label': KB.t('search.label') },
      input,
      results,
      keysHint);
    dialog.addEventListener('click', (event) => {
      if (event.target === dialog) close();
    });
    dialog.addEventListener('close', () => {
      if (returnFocus) returnFocus();
      returnFocus = null;
    });
    document.body.append(dialog);
  }

  function open() {
    ensureDialog();
    if (dialog.open) {
      input.select();
      return;
    }
    returnFocus = KB.captureFocus(document.activeElement);
    dialog.showModal();
    input.value = '';
    draw('');
    input.focus();
  }

  function close() {
    if (dialog && dialog.open) dialog.close();
  }

  function isMac() {
    const platform = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || '';
    return /mac|iphone|ipad/i.test(platform);
  }

  KB.search = {
    open,
    close,
    shortcutLabel: () => (isMac() ? '⌘K' : 'Ctrl+K'),

    invalidate({ keepQuery = false } = {}) {
      const selectedRoute = flat[selected] ? flat[selected].getAttribute('href') : null;
      docs = null;
      index = null;
      if (!dialog) return;
      dialog.setAttribute('aria-label', KB.t('search.label'));
      input.setAttribute('aria-label', KB.t('search.label'));
      input.placeholder = KB.t('search.label');
      results.setAttribute('aria-label', KB.t('search.results'));
      keysHint.textContent = KB.t('search.keys');
      if (!keepQuery) input.value = '';
      if (dialog.open) {
        const top = results.scrollTop;
        draw(input.value);
        const position = selectedRoute ? flat.findIndex((row) => row.getAttribute('href') === selectedRoute) : -1;
        if (position >= 0) setSelected(position);
        results.scrollTop = top;
      }
    },

    install() {
      KB.on('route', close);
      document.addEventListener('keydown', (event) => {
        if ((event.metaKey || event.ctrlKey) && !event.altKey && event.key.toLowerCase() === 'k') {
          event.preventDefault();
          open();
        }
      });
      const later = window.requestIdleCallback || ((run) => window.setTimeout(run, 200));
      later(prepare);
    },
  };
})();
