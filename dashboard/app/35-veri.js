// Veri atlası: EPTR-to-US crosswalk and one card per data system.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  function usEntry(entry) {
    const system = KB.idx.system.get(entry.system);
    return h('li', null,
      system ? h('a', { href: `#veri-${system.id}` }, system.name) : entry.system ? `${entry.system}` : null,
      entry.name ? h('span', { class: 'cross__field', lang: 'en' }, ` ${entry.name}`) : null,
      entry.note ? h('p', { class: 'muted' }, entry.note) : null);
  }

  function crosswalk(rows) {
    return h('section', { class: 'cross', 'aria-labelledby': 'cross-title' },
      h('h2', { id: 'cross-title' }, 'EPTR\'deki veri, ABD\'de nerede'),
      h('div', { class: 'table-wrap' },
        h('table', { class: 'data-table cross__table' },
          h('thead', null, h('tr', null,
            h('th', { scope: 'col' }, 'Konu'),
            h('th', { scope: 'col' }, 'EPTR'),
            h('th', { scope: 'col' }, 'ABD sistemleri'))),
          h('tbody', null, rows.map((row) => h('tr', null,
            h('th', { scope: 'row' }, row.topic),
            h('td', null, row.eptr),
            h('td', null, h('ul', { class: 'plain-list' }, (Array.isArray(row.us) ? row.us : []).map(usEntry)))))))));
  }

  function systemRow(system) {
    return h('li', { class: 'row' },
      h('h3', { class: 'row__title' }, h('a', { href: `#veri-${system.id}` }, system.name)),
      system.summary ? h('p', null, system.summary) : null,
      KB.ui.facts([
        ['İşleten', system.owner],
        ['Tür', system.kind],
        ['Erişim', system.access],
        ['Giriş', system.auth],
      ]));
  }

  KB.route('veri', {
    nav: 'veri',
    title: 'Veri atlası',
    render(main) {
      const { systems, crosswalk: rows } = KB.data.atlas;
      const sheet = h('div', { class: 'sheet' },
        KB.ui.pageHead('Veri atlası', 'EPTR\'de bildiğin bir veriyi ABD\'de hangi sistemde, hangi alanda bulacağını gösterir.'));
      main.append(sheet);
      if (!systems.length && !rows.length) {
        sheet.append(KB.ui.empty({
          title: 'Atlas henüz boş',
          text: 'EPTR eşleştirmesi ve sistem kartları henüz derlenmedi.',
          how: 'dashboard/content/atlas.yaml dolunca kb dashboard build bu sayfayı doldurur.',
        }));
        return;
      }
      if (rows.length) sheet.append(crosswalk(rows));
      if (systems.length) {
        sheet.append(h('section', { class: 'system-list' },
          h('h2', null, 'Veri sistemleri'),
          h('ul', { class: 'rows' }, systems.filter((system) => system && system.id).map(systemRow))));
      }
    },
  });

  KB.routePrefix('veri-', {
    nav: 'veri',
    title: 'Veri atlası',
    render(main, id) {
      const system = KB.idx.system.get(id);
      if (!system) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: 'Bu sistem yok',
          page: true,
          text: 'Atlasta bu adla bir sistem bulunamadı.',
          action: h('a', { class: 'btn', href: '#veri' }, 'Atlasa dön'),
        })));
        return null;
      }
      KB.setTitle(system.name);
      const body = h('div', { class: 'prose' });
      const mentions = KB.data.atlas.crosswalk.filter((row) => (Array.isArray(row.us) ? row.us : []).some((entry) => entry.system === id));
      main.append(h('div', { class: 'sheet' },
        h('article', { class: 'read-column' },
          KB.ui.pageHead(system.name, system.summary || ''),
          KB.ui.facts([
            ['İşleten', system.owner],
            ['Tür', system.kind],
            ['Erişim', system.access],
            ['Giriş', system.auth],
          ]),
          KB.safeUrl(system.url) ? h('p', { class: 'space-top' }, KB.extLink(system.url, 'Sistemin sayfasını aç')) : null,
          body,
          mentions.length ? h('section', { class: 'space-top' },
            h('h2', { class: 'section-title' }, 'EPTR\'deki karşılığı'),
            h('ul', { class: 'plain-list' }, mentions.map((row) => h('li', null, `${row.topic}: ${row.eptr}`)))) : null,
          h('p', { class: 'space-top' }, h('a', { href: '#veri' }, 'Atlasa dön')))));
      return system.html ? KB.prose.fill(body, system.html) : null;
    },
  });
})();
