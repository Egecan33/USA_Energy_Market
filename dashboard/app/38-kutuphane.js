// Kütüphane: shows, episodes, papers, reports, books and datasets. Rows are paged and only
// the visible page is in the DOM, so thousands of sources stay fast.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const PAGE = 40;
  const TIERS = { core: 'Temel', extended: 'Geniş', watch: 'İzleme' };
  const ACCESS = {
    open: 'Açık', partial: 'Kısmi', 'spotify-exclusive': 'Yalnız Spotify', free: 'Ücretsiz', 'api-key': 'API anahtarı', paid: 'Ücretli',
  };
  // The generator's scale: seminal 4, core 3, recent 2, supporting 1.
  const IMPORTANCE = { 4: 'Çığır açan', 3: 'Temel', 2: 'Güncel', 1: 'Destekleyici' };

  const importanceName = (value) => IMPORTANCE[value] || '';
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
      Array.isArray(doc.authors) ? doc.authors.slice(0, 3).join(', ') + (doc.authors.length > 3 ? ' ve diğerleri' : '') : '',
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
        ['Önem', importanceName(doc.importance)],
        ['Metin', doc.has_text ? 'var' : 'yok'],
        ['Madencilik', doc.mined ? 'yapıldı' : 'bekliyor'],
      ]));
  }

  function documentTab(id, label, kind) {
    return {
      id,
      label,
      rows: () => KB.data.documents.filter((doc) => doc && doc.kind === kind),
      hay: (doc) => [doc.title, doc.why, doc.venue, ...(Array.isArray(doc.authors) ? doc.authors : [])].join(' '),
      pillars: (doc) => doc.pillars,
      kinds: [4, 3, 2, 1].map((value) => ({ value: String(value), label: IMPORTANCE[value] })),
      kindLabel: 'Önem',
      kindOf: (doc, value) => String(doc.importance) === value,
      sorts: [
        { value: 'importance', label: 'Önem sırası', compare: byImportance },
        { value: 'year', label: 'En yeni', compare: byYear },
        { value: 'title', label: 'Ada göre', compare: byTitle },
      ],
      row: documentRow,
      missing: `Bu türde kayıt yok. registry/${id}.yaml veya registry/shards/library/ dolunca buraya gelir.`,
    };
  }

  const TABS = [
    {
      id: 'shows',
      label: 'Programlar',
      rows: () => KB.data.shows,
      hay: (show) => [show.name, show.focus, show.perspective, ...(Array.isArray(show.hosts) ? show.hosts : [])].join(' '),
      pillars: (show) => show.pillars,
      kinds: Object.entries(TIERS).map(([value, name]) => ({ value, label: name })),
      kindLabel: 'Katman',
      kindOf: (show, value) => show.tier === value,
      sorts: [
        { value: 'tier', label: 'Katman sırası', compare: (a, b) => Object.keys(TIERS).indexOf(a.tier) - Object.keys(TIERS).indexOf(b.tier) || KB.compare(a.name, b.name) },
        { value: 'episodes', label: 'En çok bölüm', compare: (a, b) => (Number(b.episodes) || 0) - (Number(a.episodes) || 0) },
        { value: 'recent', label: 'Son yayın', compare: (a, b) => String(b.last_episode || '').localeCompare(String(a.last_episode || '')) },
        { value: 'name', label: 'Ada göre', compare: byTitle },
      ],
      row: (show) => h('li', { class: 'row' },
        h('h3', { class: 'row__title', lang: 'en' }, h('a', { href: `#kaynak-${show.id}` }, show.name)),
        show.focus ? h('p', { lang: 'en' }, show.focus) : null,
        KB.ui.facts([
          ['Katman', TIERS[show.tier] || show.tier],
          ['Erişim', ACCESS[show.access] || show.access],
          ['Bölüm', show.episodes ? fmt.int(show.episodes) : ''],
          ['Son yayın', fmt.date(show.last_episode)],
        ])),
      missing: 'Program yok. registry/podcasts.yaml dolunca buraya gelir.',
    },
    {
      id: 'episodes',
      label: 'Bölümler',
      rows: () => KB.data.episodes,
      hay: (episode) => [episode.title, episode.one_liner, showName(episode.show)].join(' '),
      pillars: (episode) => {
        const show = KB.idx.show.get(episode.show);
        return show ? show.pillars : [];
      },
      kinds: [
        { value: 'mined', label: 'Madenlenen' },
        { value: 'transcript', label: 'Transkripti olan' },
      ],
      kindLabel: 'Durum',
      kindOf: (episode, value) => (value === 'mined' ? Boolean(episode.mined) : Boolean(episode.transcript)),
      sorts: [
        { value: 'signal', label: 'En değerli', compare: bySignalThenDate },
        { value: 'date', label: 'En yeni', compare: (a, b) => String(b.date || '').localeCompare(String(a.date || '')) },
      ],
      row: (episode) => h('li', { class: 'row' },
        h('h3', { class: 'row__title', lang: 'en' }, h('a', { href: `#kaynak-${episode.id}` }, episode.title || episode.id)),
        episode.one_liner ? h('p', { lang: 'en' }, episode.one_liner) : null,
        KB.ui.facts([
          ['Program', showName(episode.show)],
          ['Tarih', fmt.date(episode.date)],
          ['Süre', episode.minutes ? `${fmt.int(episode.minutes)} dakika` : ''],
          ['Transkript', episode.transcript ? 'var' : 'yok'],
          ['Madencilik', episode.mined ? 'yapıldı' : 'bekliyor'],
        ])),
      missing: 'Seçilmiş veya madenlenmiş bölüm yok. kb select run ve kb transcripts fetch çalışınca buraya gelir.',
    },
    documentTab('papers', 'Makaleler', 'paper'),
    documentTab('reports', 'Raporlar', 'report'),
    documentTab('books', 'Kitaplar', 'book'),
    {
      id: 'datasets',
      label: 'Veri setleri',
      rows: () => KB.data.datasets,
      hay: (set) => [set.name, set.publisher, set.what].join(' '),
      pillars: (set) => set.pillars,
      kinds: Object.entries({ free: 'Ücretsiz', 'api-key': 'API anahtarı', paid: 'Ücretli' }).map(([value, name]) => ({ value, label: name })),
      kindLabel: 'Erişim',
      kindOf: (set, value) => set.access === value,
      sorts: [
        { value: 'name', label: 'Ada göre', compare: byTitle },
        { value: 'publisher', label: 'Yayıncıya göre', compare: (a, b) => KB.compare(a.publisher, b.publisher) || byTitle(a, b) },
      ],
      row: (set) => h('li', { class: 'row' },
        h('h3', { class: 'row__title', lang: 'en' }, h('a', { href: `#kaynak-${set.id}` }, set.name)),
        set.what ? h('p', { lang: 'en' }, set.what) : null,
        KB.ui.facts([
          ['Yayıncı', set.publisher],
          ['Erişim', ACCESS[set.access] || set.access],
        ])),
      missing: 'Veri seti yok. registry/data_sources.yaml veya registry/shards/library/ dolunca buraya gelir.',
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
    const tab = TABS.find((item) => item.id === state.tab);
    const results = h('div', { 'aria-live': 'polite' });
    const countLine = h('p', { class: 'muted count-line num' });

    const drawResults = () => {
      const rows = filtered(tab);
      const pages = Math.max(1, Math.ceil(rows.length / PAGE));
      state.page = Math.min(state.page, pages - 1);
      const start = state.page * PAGE;
      countLine.textContent = `${fmt.int(tab.rows().length)} kayıttan ${fmt.int(rows.length)} tanesi gösteriliyor`;
      results.replaceChildren(
        rows.length ? h('ul', { class: 'rows' }, rows.slice(start, start + PAGE).map(tab.row))
          : KB.ui.empty({
            title: tab.rows().length ? 'Eşleşen kayıt yok' : `${tab.label} boş`,
            text: tab.rows().length ? 'Süzgeçleri gevşet ya da başka bir yazım dene.' : tab.missing,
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
          label: 'Bu listede ara',
          placeholder: 'Başlık, yazar veya konu',
          value: state.text,
          onInput: (value) => {
            state.text = value;
            refilter();
          },
        }),
        KB.ui.select({
          label: 'Konu',
          value: state.pillar,
          options: [{ value: '', label: 'Bütün konular' }, ...KB.data.pillars.map((pillar) => ({ value: pillar.id, label: pillar.name }))],
          onChange: (value) => {
            state.pillar = value;
            refilter();
          },
        }),
        KB.ui.select({
          label: tab.kindLabel,
          value: state.kind,
          options: [{ value: '', label: 'Hepsi' }, ...tab.kinds],
          onChange: (value) => {
            state.kind = value;
            refilter();
          },
        }),
        KB.ui.select({
          label: 'Sıralama',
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
    title: 'Kütüphane',
    render(main) {
      const panel = h('div', { role: 'tabpanel' });
      const items = TABS.map((tab) => ({ id: tab.id, label: tab.label, count: tab.rows().length }));
      main.append(h('div', { class: 'sheet' },
        KB.ui.pageHead('Kütüphane', 'Bilgi tabanının dayandığı kaynaklar. Başlıklar ve özetler kaynak dilindedir, çoğu İngilizcedir.'),
        KB.ui.tabs({
          items,
          active: state.tab,
          label: 'Kaynak türü',
          onChange: (id) => {
            Object.assign(state, { tab: id, kind: '', sort: '', page: 0 });
            drawPanel(panel);
          },
        }),
        panel));
      drawPanel(panel);
    },
  });

  function detailLine(label, value) {
    return value ? [label, value] : null;
  }

  function showPage(show) {
    const episodes = KB.data.episodes.filter((episode) => episode && episode.show === show.id).sort(bySignalThenDate).slice(0, 20);
    return [
      KB.ui.pageHead(show.name, ''),
      show.focus ? h('p', { class: 'read-text', lang: 'en' }, show.focus) : null,
      show.perspective ? h('p', { class: 'read-text', lang: 'en' }, show.perspective) : null,
      KB.ui.facts([
        detailLine('Sunucu', Array.isArray(show.hosts) ? show.hosts.join(', ') : ''),
        detailLine('Katman', TIERS[show.tier] || show.tier),
        detailLine('Erişim', ACCESS[show.access] || show.access),
        detailLine('Bölüm', show.episodes ? fmt.int(show.episodes) : ''),
        detailLine('Son yayın', fmt.date(show.last_episode)),
        detailLine('Konu', KB.ui.pillarList(show.pillars)),
      ].filter(Boolean)),
      KB.safeUrl(show.url) ? h('p', { class: 'space-top' }, KB.extLink(show.url, 'Programın sayfasını aç')) : null,
      episodes.length ? h('section', { class: 'space-top' },
        h('h2', { class: 'section-title' }, 'Seçilen bölümler'),
        h('ul', { class: 'rows' }, episodes.map(TABS[1].row))) : null,
    ];
  }

  function episodePage(episode) {
    return [
      KB.ui.pageHead(episode.title || episode.id, ''),
      episode.one_liner ? h('p', { class: 'read-text', lang: 'en' }, episode.one_liner) : null,
      episode.summary ? h('p', { class: 'read-text', lang: 'en' }, episode.summary) : null,
      KB.ui.facts([
        detailLine('Program', h('a', { href: `#kaynak-${episode.show}` }, showName(episode.show))),
        detailLine('Tarih', fmt.date(episode.date)),
        detailLine('Süre', episode.minutes ? `${fmt.int(episode.minutes)} dakika` : ''),
        detailLine('Transkript', episode.transcript || 'yok'),
        detailLine('Madencilik', episode.mined ? 'yapıldı' : 'bekliyor'),
      ].filter(Boolean)),
      KB.safeUrl(episode.url) ? h('p', { class: 'space-top' }, KB.extLink(episode.url, 'Bölümün sayfasını aç')) : null,
    ];
  }

  function documentPage(doc) {
    return [
      KB.ui.pageHead(doc.title || doc.id, ''),
      h('p', { class: 'row__meta', lang: 'en' }, metaOfDocument(doc)),
      doc.why ? h('p', { class: 'read-text', lang: 'en' }, doc.why) : null,
      doc.summary ? h('p', { class: 'read-text', lang: 'en' }, doc.summary) : null,
      KB.ui.facts([
        detailLine('Önem', importanceName(doc.importance)),
        detailLine('Metin', doc.has_text ? 'var' : 'yok'),
        detailLine('Madencilik', doc.mined ? 'yapıldı' : 'bekliyor'),
        detailLine('Konu', KB.ui.pillarList(doc.pillars)),
      ].filter(Boolean)),
      KB.safeUrl(doc.url) ? h('p', { class: 'space-top' }, KB.extLink(doc.url, 'Kaynağı aç')) : null,
    ];
  }

  function datasetPage(set) {
    return [
      KB.ui.pageHead(set.name || set.id, ''),
      set.what ? h('p', { class: 'read-text', lang: 'en' }, set.what) : null,
      KB.ui.facts([
        detailLine('Yayıncı', set.publisher),
        detailLine('Erişim', ACCESS[set.access] || set.access),
        detailLine('Konu', KB.ui.pillarList(set.pillars)),
      ].filter(Boolean)),
      KB.safeUrl(set.url) ? h('p', { class: 'space-top' }, KB.extLink(set.url, 'Veri setini aç')) : null,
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
    title: 'Kaynak',
    render(main, id) {
      const detail = detailOf(id);
      if (!detail) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: 'Bu kaynak yok',
          page: true,
          text: 'Kütüphanede bu adla bir kayıt bulunamadı.',
          action: h('a', { class: 'btn', href: '#kutuphane' }, 'Kütüphaneye dön'),
        })));
        return;
      }
      KB.setTitle(detail.title);
      main.append(h('div', { class: 'sheet' },
        h('article', { class: 'read-column' },
          h('p', { class: 'lesson-where' }, h('a', { href: '#kutuphane' }, 'Kütüphane')),
          detail.nodes)));
    },
  });

  KB.library = { showName };
})();
