// The frame around every view: rail, top bar, menu sheet, theme switch and the track strip.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, s } = KB;

  const NAV = [
    ['pano', 'Pano'],
    ['laboratuvar', 'Laboratuvar'],
    ['piyasalar', 'Piyasalar'],
    ['veri', 'Veri atlası'],
    ['rehberler', 'Rehberler'],
    ['sozluk', 'Sözlük'],
    ['kutuphane', 'Kütüphane'],
    ['kanit', 'Kanıt'],
    ['nasil', 'Nasıl kullanılır'],
  ];

  const ICONS = {
    search: 'M10.5 3a7.5 7.5 0 1 0 4.6 13.4l4.8 4.8 1.4-1.4-4.8-4.8A7.5 7.5 0 0 0 10.5 3zm0 2a5.5 5.5 0 1 1 0 11 5.5 5.5 0 0 1 0-11z',
    menu: 'M3 6h18v2H3zM3 11h18v2H3zM3 16h18v2H3z',
    close: 'M6.4 5 5 6.4 10.6 12 5 17.6 6.4 19l5.6-5.6 5.6 5.6 1.4-1.4-5.6-5.6L19 6.4 17.6 5 12 10.6z',
  };

  const icon = (name) => s('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true' },
    s('path', { d: ICONS[name], fill: 'currentColor' }));

  const navLists = [];
  const trackHosts = [];
  const themeInputs = [];
  let activeTrack = null;
  let activeLesson = null;
  let menu = null;

  function navList(onPick) {
    const links = NAV.map(([route, label]) => h('li', null,
      h('a', { href: `#${route}`, 'data-nav': route, onclick: onPick || null }, label)));
    const list = h('ul', { class: 'nav-list' }, links);
    navLists.push(list);
    return list;
  }

  function themeSwitch(name) {
    const options = [['system', 'Sistem'], ['light', 'Açık'], ['dark', 'Koyu']];
    const group = h('fieldset', { class: 'seg' },
      h('legend', { class: 'sr-only' }, 'Görünüm'),
      options.map(([value, label]) => {
        const input = h('input', {
          type: 'radio',
          name,
          value,
          checked: KB.theme.value === value,
          onchange: () => KB.theme.set(value),
        });
        themeInputs.push(input);
        return h('label', null, input, h('span', null, label));
      }));
    return group;
  }

  function trackStrip() {
    const fallback = KB.progress.next();
    const track = activeTrack || (fallback ? fallback.track : null);
    if (!track) return null;
    let live = true;
    return h('section', { class: 'track-rail', style: `--track-hue:${track.hueVar}`, 'aria-label': `Hat: ${track.title}` },
      h('a', { class: 'track-rail__title', href: '#pano' }, track.title),
      h('ol', null, track.lessons.map((lesson) => {
        const entry = KB.idx.lessonMeta.get(lesson.id);
        const done = KB.progress.isDone(lesson.id);
        const cls = done ? 'bk bk--closed' : entry.status === 'plan' ? 'bk bk--plan' : 'bk';
        const row = h('li', { class: live ? 'is-live' : null },
          h('a', {
            href: `#ders-${lesson.id}`,
            'aria-current': lesson.id === activeLesson ? 'page' : null,
          }, lesson.title),
          h('span', { class: cls, 'aria-hidden': 'true' }));
        live = live && done;
        return row;
      })));
  }

  function drawTrackStrips() {
    for (const host of trackHosts) host.replaceChildren(...[trackStrip()].filter(Boolean));
  }

  function openMenu() {
    if (!menu.open) menu.showModal();
  }

  function closeMenu() {
    if (menu.open) menu.close();
  }

  function railContents() {
    const trackHost = h('div');
    trackHosts.push(trackHost);
    return h('div', { class: 'rail__inner' },
      h('a', { class: 'brand', href: '#pano' }, 'ABD Elektrik Piyasası'),
      h('button', { class: 'search-trigger', type: 'button', onclick: () => KB.search.open() },
        h('span', null, 'Ara'), h('kbd', null, KB.search.shortcutLabel())),
      h('nav', { 'aria-label': 'Ana menü' }, navList()),
      trackHost,
      h('div', { class: 'rail__foot' }, themeSwitch('theme-rail')));
  }

  function menuSheet() {
    const trackHost = h('div');
    trackHosts.push(trackHost);
    menu = h('dialog', { class: 'menu-sheet', 'aria-label': 'Menü' },
      h('div', { class: 'menu-sheet__head' },
        h('a', { class: 'brand', href: '#pano', onclick: closeMenu }, 'ABD Elektrik Piyasası'),
        h('button', { class: 'icon-btn', type: 'button', 'aria-label': 'Menüyü kapat', onclick: closeMenu }, icon('close'))),
      h('div', { class: 'menu-sheet__body' },
        h('nav', { 'aria-label': 'Ana menü' }, navList(closeMenu)),
        trackHost,
        themeSwitch('theme-menu')));
    trackHost.addEventListener('click', (event) => {
      if (event.target instanceof Element && event.target.closest('a')) closeMenu();
    });
    return menu;
  }

  KB.shell = {
    mount(root) {
      const main = h('main', { class: 'main', id: 'main', tabindex: '-1' });
      const app = h('div', { class: 'app' },
        h('header', { class: 'topbar' },
          h('a', { class: 'brand topbar__brand', href: '#pano' }, 'ABD Elektrik Piyasası'),
          h('button', { class: 'icon-btn', type: 'button', 'aria-label': 'Ara', onclick: () => KB.search.open() }, icon('search')),
          h('button', { class: 'icon-btn', type: 'button', 'aria-label': 'Menüyü aç', onclick: openMenu }, icon('menu'))),
        h('aside', { class: 'rail' }, railContents()),
        main);
      root.append(
        h('button', { class: 'skip', type: 'button', onclick: () => main.focus() }, 'İçeriğe geç'),
        app,
        menuSheet(),
      );
      KB.on('progress', drawTrackStrips);
      KB.on('theme', () => {
        for (const input of themeInputs) input.checked = input.value === KB.theme.value;
      });
      KB.on('route', () => {
        activeTrack = null;
        activeLesson = null;
      });
      drawTrackStrips();
      return main;
    },

    setActive(route) {
      for (const list of navLists) {
        for (const link of list.querySelectorAll('a')) {
          if (link.dataset.nav === route) link.setAttribute('aria-current', 'page');
          else link.removeAttribute('aria-current');
        }
      }
      drawTrackStrips();
    },

    // A lesson names its track. Other views fall back to the reader's own position.
    setTrack(track, lessonId) {
      activeTrack = track;
      activeLesson = lessonId;
      drawTrackStrips();
    },
  };
})();
