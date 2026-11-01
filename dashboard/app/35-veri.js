// Veri atlası: EPTR-to-US crosswalk and one card per data system.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  function usEntry(entry) {
    const system = KB.idx.system.get(entry.system);
    // Legacy entries name US data fields; editorial exceptions carry explicit metadata.
    const nameLanguage = entry.name_lang === 'tr' ? 'tr' : 'en';
    return h('li', null,
      system ? h('a', { href: `#veri-${system.id}` }, system.name) : entry.system ? `${entry.system}` : null,
      entry.name ? h('span', { class: 'cross__field', lang: nameLanguage }, ` ${entry.name}`) : null,
      entry.note ? h('p', { class: 'muted', lang: 'tr' }, entry.note) : null);
  }

  function crosswalk(rows) {
    return h('section', { class: 'cross', 'aria-labelledby': 'cross-title' },
      h('h2', { id: 'cross-title' }, KB.t('view.where.to.find.eptr.data.concepts.in.the.us')),
      h('div', { class: 'table-wrap' },
        h('table', { class: 'data-table cross__table' },
          h('thead', null, h('tr', null,
            h('th', { scope: 'col' }, KB.t('view.topic')),
            h('th', { scope: 'col' }, KB.t('view.eptr')),
            h('th', { scope: 'col' }, KB.t('view.us.systems')))),
          h('tbody', null, rows.map((row) => h('tr', null,
            h('th', { scope: 'row', lang: 'tr' }, row.topic),
            h('td', { lang: 'tr' }, row.eptr),
            h('td', null, h('ul', { class: 'plain-list' }, (Array.isArray(row.us) ? row.us : []).map(usEntry)))))))));
  }

  function systemRow(system) {
    return h('li', { class: 'row' },
      h('h3', { class: 'row__title' }, h('a', { href: `#veri-${system.id}` }, system.name)),
      system.summary ? h('p', { lang: 'tr' }, system.summary) : null,
      KB.ui.facts([
        [KB.t('view.operator'), h('span', { lang: 'tr' }, system.owner)],
        [KB.t('view.type'), h('span', { lang: 'tr' }, system.kind)],
        [KB.t('view.access'), h('span', { lang: 'tr' }, system.access)],
        [KB.t('view.authentication'), h('span', { lang: 'tr' }, system.auth)],
      ]));
  }

  KB.route('veri', {
    nav: 'veri',
    title: () => KB.t('view.data.atlas'),
    render(main) {
      const { systems, crosswalk: rows } = KB.data.atlas;
      const sheet = h('div', { class: 'sheet' },
        KB.ui.sourceNotice('tr'),
        KB.ui.pageHead(KB.t('view.data.atlas'), KB.t('view.find.the.us.systems.and.fields.that.correspond.to.familiar.eptr.data.c')));
      main.append(sheet);
      if (!systems.length && !rows.length) {
        sheet.append(KB.ui.empty({
          title: KB.t('view.the.atlas.is.empty'),
          text: KB.t('view.the.eptr.crosswalk.and.system.cards.have.not.been.built.yet'),
          how: KB.t('view.add.entries.to.dashboard.content.atlas.yaml.and.run.kb.dashboard.build'),
        }));
        return;
      }
      if (rows.length) sheet.append(crosswalk(rows));
      if (systems.length) {
        sheet.append(h('section', { class: 'system-list' },
          h('h2', null, KB.t('view.data.systems')),
          h('ul', { class: 'rows' }, systems.filter((system) => system && system.id).map(systemRow))));
      }
    },
  });

  KB.routePrefix('veri-', {
    nav: 'veri',
    title: () => KB.t('view.data.atlas'),
    render(main, id) {
      const system = KB.idx.system.get(id);
      if (!system) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: KB.t('view.system.not.found'),
          page: true,
          text: KB.t('view.no.system.with.this.name.was.found.in.the.atlas'),
          action: h('a', { class: 'btn', href: '#veri' }, KB.t('view.back.to.atlas')),
        })));
        return null;
      }
      KB.setTitle(system.name);
      const body = h('div', { class: 'prose', lang: 'tr' });
      const mentions = KB.data.atlas.crosswalk.filter((row) => (Array.isArray(row.us) ? row.us : []).some((entry) => entry.system === id));
      main.append(h('div', { class: 'sheet' },
        h('article', { class: 'read-column' },
          KB.ui.sourceNotice('tr'),
          h('div', { lang: 'tr' }, KB.ui.pageHead(system.name, system.summary || '')),
          KB.ui.facts([
            [KB.t('view.operator'), h('span', { lang: 'tr' }, system.owner)],
            [KB.t('view.type'), h('span', { lang: 'tr' }, system.kind)],
            [KB.t('view.access'), h('span', { lang: 'tr' }, system.access)],
            [KB.t('view.authentication'), h('span', { lang: 'tr' }, system.auth)],
          ]),
          KB.safeUrl(system.url) ? h('p', { class: 'space-top' }, KB.extLink(system.url, KB.t('view.open.system.website'))) : null,
          body,
          mentions.length ? h('section', { class: 'space-top' },
            h('h2', { class: 'section-title' }, KB.t('view.eptr.counterpart')),
            h('ul', { class: 'plain-list' }, mentions.map((row) => h('li', { lang: 'tr' }, `${row.topic}: ${row.eptr}`)))) : null,
          h('p', { class: 'space-top' }, h('a', { href: '#veri' }, KB.t('view.back.to.atlas'))))));
      return system.html ? KB.prose.fill(body, system.html) : null;
    },
  });
})();
