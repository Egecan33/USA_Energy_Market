// Nasıl kullanılır: the howto content when the build supplies it, otherwise a built-in guide
// to the page itself, so this view is never empty.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  function howtoHtml() {
    const value = KB.data.howto;
    if (typeof value === 'string') return value;
    if (value && typeof value === 'object' && typeof value.html === 'string') return value.html;
    return '';
  }

  function step(title, text) {
    return h('section', null, h('h2', null, title), ...[].concat(text).map((line) => h('p', null, line)));
  }

  function code(text) {
    return h('li', null, h('code', null, text));
  }

  function fallback() {
    return h('div', { class: 'prose' },
      step(KB.t('view.map'), KB.t('view.the.dashboard.is.a.one.line.diagram.each.feeder.is.a.track.and.each.br')),
      step(KB.t('view.lessons'), KB.t('view.every.lesson.follows.the.same.sequence.introduction.mechanism.calculat')),
      step(KB.t('view.lab'), KB.t('view.calculators.open.with.a.realistic.example.change.the.inputs.to.see.the')),
      step(KB.t('view.search'), KB.t('view.howto.search', { shortcut: KB.search.shortcutLabel() })),
      step(KB.t('view.progress'), KB.t('view.progress.stays.in.this.browser.no.account.or.server.is.needed.the.page')),
      h('section', null,
        h('h2', null, KB.t('view.rebuild.the.page')),
        h('p', null, KB.t('view.new.transcripts.papers.and.evidence.appear.after.the.next.build')),
        h('ul', null, code('uv run kb dashboard build'), code('make dashboard'))));
  }

  KB.route('nasil', {
    nav: 'nasil',
    title: () => KB.t('view.how.to.use.this.page'),
    render(main) {
      const html = howtoHtml();
      const column = h('article', { class: 'read-column' }, KB.ui.pageHead(KB.t('view.how.to.use.this.page'), ''));
      main.append(h('div', { class: 'sheet' }, column));
      if (html) {
        const contentLanguage = (KB.data.howto && KB.data.howto.contentLanguage) === 'en' ? 'en' : 'tr';
        const body = h('div', { class: 'prose', lang: contentLanguage });
        column.append(KB.ui.sourceNotice(contentLanguage), body);
        return KB.prose.fill(body, html);
      }
      column.append(fallback());
      return null;
    },
  });
})();
