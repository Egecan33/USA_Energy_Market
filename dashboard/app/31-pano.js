// Pano: the course map first, then the next lesson and the knowledge base pipeline.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  const quantity = (kind, count) => KB.t(`view.quantity.${kind}.${Number(count) === 1 ? 'one' : 'other'}`, { count: fmt.int(count) });
  const counted = (key, count, params) => KB.t(`${key}${Number(count) === 1 ? '.one' : ''}`, params);

  function score() {
    const { total, written, done, minutesLeft } = KB.progress.summary();
    if (!total) return null;
    const parts = [counted('view.progress.done', total, { done: fmt.int(done), total: fmt.int(total) })];
    if (written < total) parts.push(KB.t('view.progress.written', { count: fmt.int(written) }));
    if (minutesLeft) parts.push(counted('view.progress.remaining', minutesLeft, { count: fmt.int(minutesLeft) }));
    return parts.join(', ');
  }

  function nextLesson() {
    const next = KB.progress.next();
    const title = h('h2', { class: 'section-title' }, KB.t('view.next.lesson.2'));
    if (!next) {
      return h('section', { class: 'next-lesson' }, title,
        h('p', null, KB.t('view.all.lessons.are.complete.new.lessons.will.appear.here.as.they.are.adde')));
    }
    const written = next.status !== 'plan';
    return h('section', { class: 'next-lesson' },
      title,
      h('p', { class: 'next-lesson__name' }, h('a', { href: `#ders-${next.id}` }, next.title)),
      KB.ui.facts([
        [KB.t('view.track'), next.track.title],
        [KB.t('view.duration'), next.minutes ? counted('view.minutes', next.minutes, { count: fmt.int(next.minutes) }) : ''],
        [KB.t('view.status'), KB.ui.statusName(next.status)],
      ]),
      h('p', null, written
        ? next.track.summary || ''
        : KB.t('view.this.lesson.is.planned.its.text.will.be.available.here.when.written')),
      h('div', { class: 'next-lesson__actions' },
        h('a', { class: written ? 'btn btn--primary' : 'btn', href: `#ders-${next.id}` }, written ? KB.t('view.open.lesson') : KB.t('view.view.plan'))));
  }

  function pipeline() {
    const { stats, as_of: asOf } = KB.data;
    const notes = stats.notes === undefined ? stats.terms + stats.guides : stats.notes;
    const stations = [
      { count: stats.shows_with_feed, label: KB.t('view.feed'), note: KB.t('view.pipeline.shows', { shows: quantity('show', stats.shows) }) },
      {
        count: stats.selected,
        label: KB.t('view.selected.episodes'),
        note: KB.t('view.pipeline.episodes', { episodes: quantity('episode', stats.episodes), hours: quantity('hour', stats.selected_hours) }),
      },
      { count: stats.transcripts, label: KB.t('view.transcript'), note: KB.t('view.pipeline.transcripts.library') },
      {
        count: stats.mined_episodes + stats.mined_documents,
        label: KB.t('view.mined.sources'),
        note: KB.t('view.pipeline.mined', { episodes: quantity('episode', stats.mined_episodes), documents: quantity('document', stats.mined_documents) }),
      },
      { count: notes, label: KB.t('view.notes'), note: KB.t('view.pipeline.notes', { terms: quantity('term', stats.terms), guides: quantity('guide', stats.guides) }) },
      { count: stats.lessons_written, label: KB.t('view.written.lessons'), note: KB.t('view.pipeline.planned', { lessons: quantity('lesson', stats.lessons_planned) }) },
    ];
    return h('section', { class: 'pipeline' },
      h('h2', { class: 'section-title' }, KB.t('view.knowledge.base')),
      asOf ? h('p', { class: 'muted' }, KB.t('view.pipeline.date', { date: fmt.date(asOf) })) : null,
      h('ol', null, stations.map((station) => h('li', null,
        h('span', { class: 'pipeline__count' }, fmt.int(station.count)),
        h('span', { class: 'pipeline__wire', 'aria-hidden': 'true' }),
        h('span', { class: 'pipeline__label' }, station.label),
        h('span', { class: 'pipeline__note' }, station.note)))));
  }

  function footer() {
    return h('section', { class: 'pano-foot' },
      KB.progress.persisted ? null : h('p', null, KB.t('view.browser.storage.is.unavailable.progress.will.be.lost.when.this.tab.clo')),
      h('button', {
        class: 'btn btn--small',
        type: 'button',
        onclick: async () => {
          const yes = await KB.ui.confirm({
            title: KB.t('view.reset.progress'),
            text: KB.t('view.completed.lessons.and.quiz.answers.will.be.deleted.from.this.browser.t'),
            confirmLabel: KB.t('view.reset.progress.2'),
          });
          if (yes) KB.progress.reset();
        },
      }, KB.t('view.reset.progress.2')));
  }

  KB.route('pano', {
    nav: 'pano',
    title: '',
    render(main) {
      const { tracks } = KB.data;
      const scoreLine = h('p', { class: 'pano-score num' }, score());
      const lower = h('div', { class: 'pano-lower' });
      const mapHost = h('div');
      const board = h('div', { class: 'board' },
        h('header', { class: 'pano-head' },
          h('h1', null, KB.t('view.us.electricity.markets')),
          scoreLine,
          h('p', { class: 'lede' }, tracks.length
            ? KB.t('view.these.tracks.explain.us.electricity.markets.from.pricing.and.settlemen')
            : KB.t('view.tracks.on.pricing.settlement.and.capacity.will.appear.here.as.lessons.'))),
        mapHost,
        lower);
      main.append(board);

      const drawLower = () => {
        scoreLine.textContent = score();
        lower.replaceChildren(nextLesson(), pipeline(), footer());
      };
      drawLower();

      const stopProgress = KB.on('progress', drawLower);
      let stopMap = () => {};
      if (tracks.length) {
        stopMap = KB.courseMap(mapHost);
      } else {
        mapHost.append(KB.ui.empty({
          title: KB.t('view.no.curriculum.yet'),
          text: KB.t('view.tracks.and.lessons.have.not.been.built.yet'),
          how: KB.t('view.add.tracks.to.dashboard.content.tracks.yaml.and.run.kb.dashboard.build'),
        }));
      }
      return () => {
        stopProgress();
        stopMap();
      };
    },
  });
})();
