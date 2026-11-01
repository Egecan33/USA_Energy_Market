// Kütüphane: shows, episodes, papers, reports, books and datasets. Rows are paged and only
// the visible page is in the DOM, so thousands of sources stay fast.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const PAGE = 40;
  const TIERS = () => ({ core: KB.t('view.core'), extended: KB.t('view.extended'), watch: KB.t('view.watch') });
  const ACCESS = () => ({
    open: KB.t('view.open'), partial: KB.t('view.partial'), 'spotify-exclusive': KB.t('view.spotify.only'), free: KB.t('view.free'), 'api-key': KB.t('view.api.key'), paid: KB.t('view.paid'),
  });
  // The generator's scale: seminal 4, core 3, recent 2, supporting 1.
  const IMPORTANCE = () => ({ 4: KB.t('view.seminal'), 3: KB.t('view.core'), 2: KB.t('view.recent'), 1: KB.t('view.supporting') });

  const importanceName = (value) => IMPORTANCE()[value] || '';
  const signal = (value) => Number(value) || 0;

  const bySignalThenDate = (a, b) => Number(Boolean(b.mined)) - Number(Boolean(a.mined))
    || signal(b.signal) - signal(a.signal)
    || String(b.date || '').localeCompare(String(a.date || ''));
  const byImportance = (a, b) => (Number(b.importance) || 0) - (Number(a.importance) || 0)
    || (Number(b.year) || 0) - (Number(a.year) || 0)
    || KB.compare(a.title, b.title);
  const byYear = (a, b) => (Number(b.year) || 0) - (Number(a.year) || 0) || KB.compare(a.title, b.title);
  const byTitle = (a, b) => KB.compare(a.title || a.name, b.title || b.name);

  const showName = (id) => {
    const show = KB.idx.show.get(id);
    return show && show.name ? show.name : String(id || '');
  };

  function metaOfDocument(doc) {
    return [
      Array.isArray(doc.authors) ? doc.authors.slice(0, 3).join(', ') + (doc.authors.length > 3 ? KB.t('view.et.al') : '') : '',
      doc.venue || doc.publisher || '',
      doc.year ? String(doc.year) : '',
    ].filter(Boolean).join(', ');
  }

  function documentRow(doc) {
    return h('li', { class: 'row' },
      h('h3', { class: 'row__title', lang: 'en' }, h('a', { href: `#kaynak-${doc.id}` }, doc.title || doc.id)),
      h('p', { class: 'row__meta', lang: 'en' }, metaOfDocument(doc)),
      doc.why ? h('p', { lang: 'en' }, doc.why) : null,
      KB.ui.facts([
        [KB.t('view.importance'), importanceName(doc.importance)],
        [KB.t('view.text'), doc.has_text ? KB.t('view.available') : KB.t('view.unavailable')],
        [KB.t('view.mining'), doc.mined ? KB.t('view.complete.2') : KB.t('view.pending')],
      ]));
  }

  function documentTab(id, label, kind) {
    return {
      id,
      label,
      rows: () => KB.data.documents.filter((doc) => doc && doc.kind === kind),
      hay: (doc) => [doc.title, doc.why, doc.venue, ...(Array.isArray(doc.authors) ? doc.authors : [])].join(' '),
      pillars: (doc) => doc.pillars,
      kinds: [4, 3, 2, 1].map((value) => ({ value: String(value), label: IMPORTANCE()[value] })),
      kindLabel: KB.t('view.importance'),
      kindOf: (doc, value) => String(doc.importance) === value,
      sorts: [
        { value: 'importance', label: KB.t('view.by.importance'), compare: byImportance },
        { value: 'year', label: KB.t('view.newest'), compare: byYear },
        { value: 'title', label: KB.t('view.by.name'), compare: byTitle },
      ],
      row: documentRow,
      missing: KB.t('view.library.missing.kind', { id }),
    };
  }

  const TABS = () => [
    {
      id: 'shows',
      label: KB.t('view.shows'),
      rows: () => KB.data.shows,
      hay: (show) => [show.name, show.focus, show.perspective, ...(Array.isArray(show.hosts) ? show.hosts : [])].join(' '),
      pillars: (show) => show.pillars,
      kinds: Object.entries(TIERS()).map(([value, name]) => ({ value, label: name })),
      kindLabel: KB.t('view.tier'),
      kindOf: (show, value) => show.tier === value,
      sorts: [
        { value: 'tier', label: KB.t('view.by.tier'), compare: (a, b) => Object.keys(TIERS()).indexOf(a.tier) - Object.keys(TIERS()).indexOf(b.tier) || KB.compare(a.name, b.name) },
        { value: 'episodes', label: KB.t('view.most.episodes'), compare: (a, b) => (Number(b.episodes) || 0) - (Number(a.episodes) || 0) },
        { value: 'recent', label: KB.t('view.latest.episode'), compare: (a, b) => String(b.last_episode || '').localeCompare(String(a.last_episode || '')) },
        { value: 'name', label: KB.t('view.by.name'), compare: byTitle },
      ],
      row: (show) => h('li', { class: 'row' },
        h('h3', { class: 'row__title', lang: 'en' }, h('a', { href: `#kaynak-${show.id}` }, show.name)),
        show.focus ? h('p', { lang: 'en' }, show.focus) : null,
        KB.ui.facts([
          [KB.t('view.tier'), TIERS()[show.tier] || show.tier],
          [KB.t('view.access'), ACCESS()[show.access] || show.access],
          [KB.t('view.episode'), show.episodes ? fmt.int(show.episodes) : ''],
          [KB.t('view.latest.episode'), fmt.date(show.last_episode)],
        ])),
      missing: KB.t('view.no.shows.yet.add.entries.to.registry.podcasts.yaml.to.populate.this.pa'),
    },
    {
      id: 'episodes',
      label: KB.t('view.episodes'),
      rows: () => KB.data.episodes,
      hay: (episode) => [episode.title, episode.one_liner, showName(episode.show)].join(' '),
      pillars: (episode) => {
        const show = KB.idx.show.get(episode.show);
        return show ? show.pillars : [];
      },
      kinds: [
        { value: 'mined', label: KB.t('view.mined') },
        { value: 'transcript', label: KB.t('view.with.transcript') },
      ],
      kindLabel: KB.t('view.status'),
      kindOf: (episode, value) => (value === 'mined' ? Boolean(episode.mined) : Boolean(episode.transcript)),
      sorts: [
        { value: 'signal', label: KB.t('view.highest.signal'), compare: bySignalThenDate },
        { value: 'date', label: KB.t('view.newest'), compare: (a, b) => String(b.date || '').localeCompare(String(a.date || '')) },
      ],
      row: (episode) => h('li', { class: 'row' },
        h('h3', { class: 'row__title', lang: 'en' }, h('a', { href: `#kaynak-${episode.id}` }, episode.title || episode.id)),
        episode.one_liner ? h('p', { lang: 'en' }, episode.one_liner) : null,
        KB.ui.facts([
          [KB.t('view.show'), showName(episode.show)],
          [KB.t('view.date'), fmt.date(episode.date)],
          [KB.t('view.duration'), episode.minutes ? KB.t('view.minutes', { count: fmt.int(episode.minutes) }) : ''],
          [KB.t('view.transcript'), episode.transcript ? KB.t('view.available') : KB.t('view.unavailable')],
          [KB.t('view.mining'), episode.mined ? KB.t('view.complete.2') : KB.t('view.pending')],
        ])),
      missing: KB.t('view.no.selected.or.mined.episodes.yet.run.kb.select.run.and.kb.transcripts'),
    },
    documentTab('papers', KB.t('view.papers'), 'paper'),
    documentTab('reports', KB.t('view.reports'), 'report'),
    documentTab('books', KB.t('view.books'), 'book'),
    {
      id: 'datasets',
      label: KB.t('view.datasets'),
      rows: () => KB.data.datasets,
      hay: (set) => [set.name, set.publisher, set.what].join(' '),
      pillars: (set) => set.pillars,
      kinds: Object.entries({ free: KB.t('view.free'), 'api-key': KB.t('view.api.key'), paid: KB.t('view.paid') }).map(([value, name]) => ({ value, label: name })),
      kindLabel: KB.t('view.access'),
      kindOf: (set, value) => set.access === value,
      sorts: [
        { value: 'name', label: KB.t('view.by.name'), compare: byTitle },
        { value: 'publisher', label: KB.t('view.by.publisher'), compare: (a, b) => KB.compare(a.publisher, b.publisher) || byTitle(a, b) },
      ],
      row: (set) => h('li', { class: 'row' },
        h('h3', { class: 'row__title', lang: 'en' }, h('a', { href: `#kaynak-${set.id}` }, set.name)),
        set.what ? h('p', { lang: 'en' }, set.what) : null,
        KB.ui.facts([
          [KB.t('view.publisher'), set.publisher],
          [KB.t('view.access'), ACCESS()[set.access] || set.access],
        ])),
      missing: KB.t('view.no.datasets.yet.add.entries.to.registry.data.sources.yaml.or.registry.'),
    },
  ];

  const state = { tab: 'shows', pillar: '', kind: '', text: '', sort: '', page: 0 };
  const folded = new WeakMap();

  function haystack(tab, row) {
    if (!folded.has(row)) folded.set(row, KB.fold(tab.hay(row)));
    return folded.get(row);
  }

  function filtered(tab) {
    const words = KB.tokens(state.text);
    const sort = tab.sorts.find((option) => option.value === state.sort) || tab.sorts[0];
    const rows = tab.rows().filter((row) => {
      if (!row || !row.id) return false;
      if (state.kind && !tab.kindOf(row, state.kind)) return false;
      if (state.pillar) {
        const pillars = tab.pillars(row);
        if (!(Array.isArray(pillars) && pillars.includes(state.pillar))) return false;
      }
      if (!words.length) return true;
      const hay = haystack(tab, row);
      return words.every((word) => hay.includes(word));
    });
    return rows.sort(sort.compare);
  }

  function drawPanel(panel) {
    const tab = TABS().find((item) => item.id === state.tab);
    const results = h('div', { 'aria-live': 'polite' });
    const countLine = h('p', { class: 'muted count-line num' });

    const drawResults = () => {
      const rows = filtered(tab);
      const pages = Math.max(1, Math.ceil(rows.length / PAGE));
      state.page = Math.min(state.page, pages - 1);
      const start = state.page * PAGE;
      countLine.textContent = KB.t('view.library.count', { shown: fmt.int(rows.length), total: fmt.int(tab.rows().length) });
      results.replaceChildren(
        rows.length ? h('ul', { class: 'rows' }, rows.slice(start, start + PAGE).map(tab.row))
          : KB.ui.empty({
            title: tab.rows().length ? KB.t('view.no.matching.records') : KB.t('view.library.empty', { type: tab.label }),
            text: tab.rows().length ? KB.t('view.broaden.the.filters.or.try.another.spelling') : tab.missing,
          }),
        rows.length > PAGE ? KB.ui.pager({
          page: state.page,
          size: PAGE,
          total: rows.length,
          onPage: (page) => {
            state.page = page;
            drawResults();
            panel.scrollIntoView();
          },
        }) : null,
      );
    };

    const refilter = () => {
      state.page = 0;
      drawResults();
    };

    panel.replaceChildren(
      h('div', { class: 'filters' },
        KB.ui.textField({
          label: KB.t('view.search.this.list'),
          placeholder: KB.t('view.title.author.or.topic'),
          value: state.text,
          onInput: (value) => {
            state.text = value;
            refilter();
          },
        }),
        KB.ui.select({
          label: KB.t('view.topic'),
          value: state.pillar,
          options: [{ value: '', label: KB.t('view.all.topics') }, ...KB.data.pillars.map((pillar) => ({ value: pillar.id, label: pillar.name }))],
          onChange: (value) => {
            state.pillar = value;
            refilter();
          },
        }),
        KB.ui.select({
          label: tab.kindLabel,
          value: state.kind,
          options: [{ value: '', label: KB.t('view.all') }, ...tab.kinds],
          onChange: (value) => {
            state.kind = value;
            refilter();
          },
        }),
        KB.ui.select({
          label: KB.t('view.sort.order'),
          value: state.sort || tab.sorts[0].value,
          options: tab.sorts,
          onChange: (value) => {
            state.sort = value;
            refilter();
          },
        })),
      countLine,
      results,
    );
    drawResults();
  }

  KB.route('kutuphane', {
    nav: 'kutuphane',
    title: () => KB.t('view.library'),
    render(main) {
      const panel = h('div', { role: 'tabpanel' });
      const items = TABS().map((tab) => ({ id: tab.id, label: tab.label, count: tab.rows().length }));
      main.append(h('div', { class: 'sheet' },
        KB.ui.pageHead(KB.t('view.library'), KB.t('view.the.sources.behind.the.knowledge.base.titles.and.summaries.retain.thei')),
        KB.ui.tabs({
          items,
          active: state.tab,
          label: KB.t('view.source.type'),
          onChange: (id) => {
            Object.assign(state, { tab: id, kind: '', sort: '', page: 0 });
            drawPanel(panel);
          },
        }),
        panel));
      drawPanel(panel);
    },
  });

  function sourceHead(title) {
    return h('div', { lang: 'en' }, KB.ui.pageHead(title, ''));
  }

  function detailLine(label, value) {
    return value ? [label, value] : null;
  }

  function showPage(show) {
    const episodes = KB.data.episodes.filter((episode) => episode && episode.show === show.id).sort(bySignalThenDate).slice(0, 20);
    return [
      sourceHead(show.name),
      show.focus ? h('p', { class: 'read-text', lang: 'en' }, show.focus) : null,
      show.perspective ? h('p', { class: 'read-text', lang: 'en' }, show.perspective) : null,
      KB.ui.facts([
        detailLine(KB.t('view.host'), Array.isArray(show.hosts) ? show.hosts.join(', ') : ''),
        detailLine(KB.t('view.tier'), TIERS()[show.tier] || show.tier),
        detailLine(KB.t('view.access'), ACCESS()[show.access] || show.access),
        detailLine(KB.t('view.episode'), show.episodes ? fmt.int(show.episodes) : ''),
        detailLine(KB.t('view.latest.episode'), fmt.date(show.last_episode)),
        detailLine(KB.t('view.topic'), KB.ui.pillarList(show.pillars)),
      ].filter(Boolean)),
      KB.safeUrl(show.url) ? h('p', { class: 'space-top' }, KB.extLink(show.url, KB.t('view.open.show.website'))) : null,
      episodes.length ? h('section', { class: 'space-top' },
        h('h2', { class: 'section-title' }, KB.t('view.selected.episodes.2')),
        h('ul', { class: 'rows' }, episodes.map(TABS()[1].row))) : null,
    ];
  }

  function episodePage(episode) {
    return [
      sourceHead(episode.title || episode.id),
      episode.one_liner ? h('p', { class: 'read-text', lang: 'en' }, episode.one_liner) : null,
      episode.summary ? h('p', { class: 'read-text', lang: 'en' }, episode.summary) : null,
      KB.ui.facts([
        detailLine(KB.t('view.show'), h('a', { href: `#kaynak-${episode.show}` }, showName(episode.show))),
        detailLine(KB.t('view.date'), fmt.date(episode.date)),
        detailLine(KB.t('view.duration'), episode.minutes ? KB.t('view.minutes', { count: fmt.int(episode.minutes) }) : ''),
        detailLine(KB.t('view.transcript'), episode.transcript || KB.t('view.unavailable')),
        detailLine(KB.t('view.mining'), episode.mined ? KB.t('view.complete.2') : KB.t('view.pending')),
      ].filter(Boolean)),
      KB.safeUrl(episode.url) ? h('p', { class: 'space-top' }, KB.extLink(episode.url, KB.t('view.open.episode.website'))) : null,
    ];
  }

  function documentPage(doc) {
    return [
      sourceHead(doc.title || doc.id),
      h('p', { class: 'row__meta', lang: 'en' }, metaOfDocument(doc)),
      doc.why ? h('p', { class: 'read-text', lang: 'en' }, doc.why) : null,
      doc.summary ? h('p', { class: 'read-text', lang: 'en' }, doc.summary) : null,
      KB.ui.facts([
        detailLine(KB.t('view.importance'), importanceName(doc.importance)),
        detailLine(KB.t('view.text'), doc.has_text ? KB.t('view.available') : KB.t('view.unavailable')),
        detailLine(KB.t('view.mining'), doc.mined ? KB.t('view.complete.2') : KB.t('view.pending')),
        detailLine(KB.t('view.topic'), KB.ui.pillarList(doc.pillars)),
      ].filter(Boolean)),
      KB.safeUrl(doc.url) ? h('p', { class: 'space-top' }, KB.extLink(doc.url, KB.t('view.open.source'))) : null,
    ];
  }

  function datasetPage(set) {
    return [
      sourceHead(set.name || set.id),
      set.what ? h('p', { class: 'read-text', lang: 'en' }, set.what) : null,
      KB.ui.facts([
        detailLine(KB.t('view.publisher'), set.publisher),
        detailLine(KB.t('view.access'), ACCESS()[set.access] || set.access),
        detailLine(KB.t('view.topic'), KB.ui.pillarList(set.pillars)),
      ].filter(Boolean)),
      KB.safeUrl(set.url) ? h('p', { class: 'space-top' }, KB.extLink(set.url, KB.t('view.open.dataset'))) : null,
    ];
  }

  function detailOf(id) {
    const { show, episode, document: doc, dataset } = KB.idx;
    if (doc.has(id)) return { title: doc.get(id).title, nodes: documentPage(doc.get(id)) };
    if (episode.has(id)) return { title: episode.get(id).title, nodes: episodePage(episode.get(id)) };
    if (show.has(id)) return { title: show.get(id).name, nodes: showPage(show.get(id)) };
    if (dataset.has(id)) return { title: dataset.get(id).name, nodes: datasetPage(dataset.get(id)) };
    return null;
  }

  KB.routePrefix('kaynak-', {
    nav: 'kutuphane',
    title: () => KB.t('view.source'),
    render(main, id) {
      const detail = detailOf(id);
      if (!detail) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: KB.t('view.source.not.found'),
          page: true,
          text: KB.t('view.no.record.with.this.name.was.found.in.the.library'),
          action: h('a', { class: 'btn', href: '#kutuphane' }, KB.t('view.back.to.library')),
        })));
        return;
      }
      KB.setTitle(detail.title);
      main.append(h('div', { class: 'sheet' },
        h('article', { class: 'read-column' },
          h('p', { class: 'lesson-where' }, h('a', { href: '#kutuphane' }, KB.t('view.library'))),
          detail.nodes)));
    },
  });

  KB.library = { showName };
})();
