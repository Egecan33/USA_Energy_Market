// Starts the page once the whole script has run, so labs appended after this file have
// registered themselves before the first view draws.
(function () {
  'use strict';

  const KB = window.KB;
  const { h } = KB;

  // A breaker as the tab icon. Declaring one also stops the browser asking for favicon.ico.
  function addIcon() {
    const mark = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'><rect x='2' y='2' width='12' height='12' fill='#C2281D'/></svg>";
    const link = document.createElement('link');
    link.rel = 'icon';
    link.href = `data:image/svg+xml,${encodeURIComponent(mark)}`;
    document.head.append(link);
  }

  function boot() {
    if (KB.booted) return;
    KB.booted = true;
    addIcon();
    KB.loadData();
    const main = KB.shell.mount(document.getElementById('app') || document.body);
    KB.search.install();
    KB.startRouter(main);
    if (KB.dataProblem) {
      KB.clear(main);
      main.append(h('div', { class: 'sheet' }, KB.ui.empty({
        title: 'Veri okunamadı',
        page: true,
        text: KB.dataProblem,
        how: 'Sayfayı uv run kb dashboard build ile yeniden üret.',
      })));
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else window.setTimeout(boot, 0);
})();
