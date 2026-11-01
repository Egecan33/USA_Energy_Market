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
      step('Harita', 'Pano bir tek hat şemasıdır. Her besleyici bir hat, her kesici bir derstir. Bir dersi bitirince kesicisi kapanır, enerji bir sonraki derse kadar ilerler.'),
      step('Dersler', 'Her ders aynı sırayı izler: giriş, nasıl çalışır, hesap, örnek, laboratuvar, veride nerede görürsün, kendini sına, kaynaklar. Sonradan başvurmak için de bu sırayı kullanabilirsin.'),
      step('Laboratuvar', 'Hesaplayıcılar gerçekçi bir örnekle açılır. Girdileri değiştirince formül senin sayılarınla yeniden yazılır.'),
      step('Arama', `${KB.search.shortcutLabel()} ile derslerde, hesaplayıcılarda, terimlerde, rehberlerde, kaynaklarda ve kanıtlarda ararsın. Türkçe harfleri yazmak zorunda değilsin: uzlastirma da bulur.`),
      step('İlerleme', 'İlerleme yalnızca bu tarayıcıda durur. Hesap yok, sunucu yok. Sayfa internet olmadan da çalışır.'),
      h('section', null,
        h('h2', null, 'Sayfayı yenilemek'),
        h('p', null, 'Yeni transkript, makale ve kanıtlar bir sonraki derlemede sayfaya girer.'),
        h('ul', null, code('uv run kb dashboard build'), code('make dashboard'))));
  }

  KB.route('nasil', {
    nav: 'nasil',
    title: 'Nasıl kullanılır',
    render(main) {
      const html = howtoHtml();
      const column = h('article', { class: 'read-column' }, KB.ui.pageHead('Nasıl kullanılır', ''));
      main.append(h('div', { class: 'sheet' }, column));
      if (html) {
        const body = h('div', { class: 'prose' });
        column.append(body);
        return KB.prose.fill(body, html);
      }
      column.append(fallback());
      return null;
    },
  });
})();
