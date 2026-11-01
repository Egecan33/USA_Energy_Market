// Pano: the course map first, then the next lesson and the knowledge base pipeline.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, fmt } = KB;

  function score() {
    const { total, written, done, minutesLeft } = KB.progress.summary();
    if (!total) return null;
    const parts = [`${fmt.int(total)} dersten ${fmt.int(done)} tanesi bitti`];
    if (written < total) parts.push(`${fmt.int(written)} tanesi yazıldı`);
    if (minutesLeft) parts.push(`okunacak ${fmt.int(minutesLeft)} dakika kaldı`);
    return parts.join(', ');
  }

  function nextLesson() {
    const next = KB.progress.next();
    const title = h('h2', { class: 'section-title' }, 'Sıradaki ders');
    if (!next) {
      return h('section', { class: 'next-lesson' }, title,
        h('p', null, 'Bütün dersler bitti. Yeni dersler eklendikçe burada görünür.'));
    }
    const written = next.status !== 'plan';
    return h('section', { class: 'next-lesson' },
      title,
      h('p', { class: 'next-lesson__name' }, h('a', { href: `#ders-${next.id}` }, next.title)),
      KB.ui.facts([
        ['Hat', next.track.title],
        ['Süre', next.minutes ? `${fmt.int(next.minutes)} dakika` : ''],
        ['Durum', KB.ui.statusName(next.status)],
      ]),
      h('p', null, written
        ? next.track.summary || ''
        : 'Bu ders planda ama metni henüz yazılmadı. Metin eklenince buradan açılır.'),
      h('div', { class: 'next-lesson__actions' },
        h('a', { class: written ? 'btn btn--primary' : 'btn', href: `#ders-${next.id}` }, written ? 'Dersi aç' : 'Plana bak')));
  }

  function pipeline() {
    const { stats, as_of: asOf } = KB.data;
    const notes = stats.notes === undefined ? stats.terms + stats.guides : stats.notes;
    const stations = [
      { count: stats.shows_with_feed, label: 'Akış', note: `${fmt.int(stats.shows)} program içinden` },
      {
        count: stats.selected,
        label: 'Seçilen bölüm',
        note: `${fmt.int(stats.episodes)} bölüm içinden, ${fmt.int(stats.selected_hours)} saat`,
      },
      { count: stats.transcripts, label: 'Transkript', note: 'seçilen bölümler için' },
      {
        count: stats.mined_episodes + stats.mined_documents,
        label: 'Madenlenen kaynak',
        note: `${fmt.int(stats.mined_episodes)} bölüm, ${fmt.int(stats.mined_documents)} belge`,
      },
      { count: notes, label: 'Not', note: `${fmt.int(stats.terms)} terim, ${fmt.int(stats.guides)} rehber` },
      { count: stats.lessons_written, label: 'Yazılan ders', note: `${fmt.int(stats.lessons_planned)} ders planlı` },
    ];
    return h('section', { class: 'pipeline' },
      h('h2', { class: 'section-title' }, 'Bilgi tabanı'),
      asOf ? h('p', { class: 'muted' }, `Son derleme: ${fmt.date(asOf)}. Her derlemede yeniden sayılır.`) : null,
      h('ol', null, stations.map((station) => h('li', null,
        h('span', { class: 'pipeline__count' }, fmt.int(station.count)),
        h('span', { class: 'pipeline__wire', 'aria-hidden': 'true' }),
        h('span', { class: 'pipeline__label' }, station.label),
        h('span', { class: 'pipeline__note' }, station.note)))));
  }

  function footer() {
    return h('section', { class: 'pano-foot' },
      KB.progress.persisted ? null : h('p', null, 'Tarayıcı kaydı kapalı. İlerleme bu sekme kapanınca silinir.'),
      h('button', {
        class: 'btn btn--small',
        type: 'button',
        onclick: async () => {
          const yes = await KB.ui.confirm({
            title: 'İlerleme sıfırlansın mı?',
            text: 'Biten dersler ve sınav cevapları bu tarayıcıdan silinir. Geri alınamaz.',
            confirmLabel: 'İlerlemeyi sıfırla',
          });
          if (yes) KB.progress.reset();
        },
      }, 'İlerlemeyi sıfırla'));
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
          h('h1', null, 'ABD elektrik piyasası'),
          scoreLine,
          h('p', { class: 'lede' }, tracks.length
            ? 'Bu hatlar ABD elektrik piyasasını fiyattan uzlaştırmaya, kapasiteden tarifeye kadar anlatır. Bir dersi bitirdikçe kesicisi kapanır ve hat enerjilenir.'
            : 'Dersler eklenince buradan fiyat, uzlaştırma ve kapasite hatları çıkar.')),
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
          title: 'Müfredat yok',
          text: 'Hatlar ve dersler henüz derlenmedi.',
          how: 'dashboard/content/tracks.yaml dolunca kb dashboard build haritayı buraya çizer.',
        }));
      }
      return () => {
        stopProgress();
        stopMap();
      };
    },
  });
})();
