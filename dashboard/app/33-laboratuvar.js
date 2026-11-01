// Laboratuvar: calculators by track, and one page per calculator.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  function metaEntries() {
    const entries = KB.data.labs.filter((lab) => lab && lab.id).map((lab) => ({ ...lab, ready: Boolean(KB.getLab(lab.id)) }));
    // Code with no entry in labs.yaml still shows up.
    const listed = new Set(entries.map((entry) => entry.id));
    for (const [id, lab] of KB.labs) {
      if (!listed.has(id)) entries.push({ id, title: lab.title, summary: lab.summary || '', track: '', lesson: '', ready: true });
    }
    return entries;
  }

  function row(lab) {
    const lesson = lab.lesson ? KB.idx.lessonMeta.get(lab.lesson) : null;
    return h('li', { class: 'row' },
      h('h3', { class: 'row__title' }, h('a', { href: `#lab-${lab.id}` }, lab.title || lab.id)),
      lab.summary ? h('p', null, lab.summary) : null,
      KB.ui.facts([
        ['Durum', lab.ready ? 'Hazır' : 'Kodu henüz yazılmadı'],
        ['Ders', lesson ? h('a', { href: `#ders-${lesson.id}` }, lesson.title) : ''],
      ]));
  }

  function group(title, hue, labs) {
    return h('section', { class: 'lab-track' },
      h('h2', { style: hue ? `--track-hue:${hue}` : null, class: hue ? 'keyed' : null }, title),
      h('ul', { class: 'rows' }, labs.map(row)));
  }

  KB.route('laboratuvar', {
    nav: 'laboratuvar',
    title: 'Laboratuvar',
    render(main) {
      const entries = metaEntries();
      const sheet = h('div', { class: 'sheet' },
        KB.ui.pageHead('Laboratuvar', 'Hesapları elinle çalıştır. Her hesaplayıcı gerçekçi bir örnekle açılır, formülü senin sayılarınla yazar.'));
      main.append(sheet);
      if (!entries.length) {
        sheet.append(KB.ui.empty({
          title: 'Laboratuvar boş',
          text: 'Henüz hesaplayıcı yok.',
          how: 'dashboard/content/labs.yaml listesi ve dashboard/labs/ altındaki dosyalar dolunca burada görünür.',
        }));
        return;
      }
      for (const track of KB.data.tracks) {
        const labs = entries.filter((entry) => entry.track === track.id);
        if (labs.length) sheet.append(group(track.title, track.hueVar, labs));
      }
      const known = new Set(KB.data.tracks.map((track) => track.id));
      const rest = entries.filter((entry) => !known.has(entry.track));
      if (rest.length) sheet.append(group('Hatta bağlı olmayanlar', null, rest));
    },
  });

  KB.routePrefix('lab-', {
    nav: 'laboratuvar',
    title: 'Laboratuvar',
    render(main, id) {
      const meta = KB.idx.lab.get(id);
      const lab = KB.getLab(id);
      if (!meta && !lab) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: 'Bu hesaplayıcı yok',
          page: true,
          text: 'Listede bu adla bir hesaplayıcı bulunamadı.',
          action: h('a', { class: 'btn', href: '#laboratuvar' }, 'Laboratuvara dön'),
        })));
        return null;
      }
      const title = (meta && meta.title) || lab.title;
      KB.setTitle(title);
      const lesson = meta && meta.lesson ? KB.idx.lessonMeta.get(meta.lesson) : null;
      if (lesson) KB.shell.setTrack(lesson.track, lesson.id);
      const host = h('div', { class: 'lab-page' });
      main.append(h('div', { class: 'sheet' },
        KB.ui.pageHead(title, (meta && meta.summary) || lab.summary || '',
          lesson ? h('p', null, 'Ders: ', h('a', { href: `#ders-${lesson.id}` }, lesson.title)) : null),
        host));
      return KB.mountLab(host, id);
    },
  });
})();
