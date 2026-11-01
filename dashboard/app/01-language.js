// Language selection and one shared UI message catalogue. Source content keeps its own language.
(function () {
  'use strict';
  const KB = window.KB;
  const valid = (value) => value === 'en' || value === 'tr';
  const messages = { en: Object.create(null), tr: Object.create(null) };
  let language = 'en';
  try {
    const saved = window.localStorage.getItem('kb-lang');
    if (valid(saved)) language = saved;
  } catch (error) { /* Storage is optional, including on file://. */ }
  Object.defineProperty(KB, 'language', { get: () => language });

  KB.addMessages = function addMessages(catalogue) {
    for (const lang of ['en', 'tr']) {
      for (const [key, value] of Object.entries((catalogue && catalogue[lang]) || {})) {
        if (typeof value === 'string') messages[lang][key] = value;
      }
    }
  };
  KB.t = function t(key, params = {}) {
    const template = messages[language][key] ?? messages.en[key] ?? String(key);
    return template.replace(/\{([a-zA-Z0-9_]+)\}/g, (match, name) => (
      Object.prototype.hasOwnProperty.call(params, name) ? String(params[name]) : match
    ));
  };

  KB.setLanguage = function setLanguage(next) {
    if (!valid(next) || next === language) return false;
    language = next;
    try { window.localStorage.setItem('kb-lang', next); } catch (error) { /* Keep session choice. */ }
    document.documentElement.lang = next;
    if (KB.applyLanguageData) KB.applyLanguageData();
    KB.emit('language', next);
    if (KB.search) KB.search.invalidate({ keepQuery: true });
    if (KB.shell) KB.shell.refreshLanguage();
    if (KB.refreshView) KB.refreshView({ reason: 'language', focus: false });
    return true;
  };
  document.documentElement.lang = language;

  KB.addMessages({
    en: {
      'site.title': 'US Electricity Markets', 'nav.pano': 'Dashboard', 'nav.laboratuvar': 'Calculators',
      'nav.piyasalar': 'Markets', 'nav.veri': 'Data atlas', 'nav.rehberler': 'Field guides',
      'nav.sozluk': 'Glossary', 'nav.kutuphane': 'Library', 'nav.kanit': 'Evidence', 'nav.nasil': 'How to use',
      'shell.search': 'Search', 'shell.menu': 'Menu', 'shell.mainMenu': 'Main navigation',
      'shell.openMenu': 'Open menu', 'shell.closeMenu': 'Close menu', 'shell.skip': 'Skip to content',
      'shell.track': 'Track: {title}', 'shell.language': 'Language',
      'theme.label': 'Appearance', 'theme.system': 'System', 'theme.light': 'Light', 'theme.dark': 'Dark',
      'router.missingTitle': 'Page not found', 'router.missingText': 'This may be an outdated link.',
      'router.back': 'Back to dashboard', 'router.errorTitle': 'Unable to open this view',
      'router.errorText': 'The view could not be displayed. Details are in the browser console.',
      'data.missing': 'This page has no data block.', 'data.unreadable': 'The data block could not be read.',
      'data.errorTitle': 'Unable to read data', 'data.rebuild': 'Rebuild the page with uv run kb dashboard build.',
      'search.lesson': 'Lessons', 'search.lab': 'Calculators', 'search.term': 'Terms', 'search.guide': 'Field guides',
      'search.market': 'Markets', 'search.system': 'Data systems', 'search.source': 'Sources', 'search.evidence': 'Evidence',
      'search.guideEnglish': 'Field guide · English', 'search.show': 'Podcast',
      'search.hint': 'Search lessons, terms, guides, sources or evidence. Accents are optional.',
      'search.empty': 'No matches. Try a shorter word.', 'search.results': 'Search results',
      'search.label': 'Search', 'search.keys': 'Arrows select, Enter opens, Esc closes.',
    },
    tr: {
      'site.title': 'ABD Elektrik Piyasası', 'nav.pano': 'Pano', 'nav.laboratuvar': 'Laboratuvar',
      'nav.piyasalar': 'Piyasalar', 'nav.veri': 'Veri atlası', 'nav.rehberler': 'Rehberler',
      'nav.sozluk': 'Sözlük', 'nav.kutuphane': 'Kütüphane', 'nav.kanit': 'Kanıt', 'nav.nasil': 'Nasıl kullanılır',
      'shell.search': 'Ara', 'shell.menu': 'Menü', 'shell.mainMenu': 'Ana menü',
      'shell.openMenu': 'Menüyü aç', 'shell.closeMenu': 'Menüyü kapat', 'shell.skip': 'İçeriğe geç',
      'shell.track': 'Hat: {title}', 'shell.language': 'Dil',
      'theme.label': 'Görünüm', 'theme.system': 'Sistem', 'theme.light': 'Açık', 'theme.dark': 'Koyu',
      'router.missingTitle': 'Bu sayfa yok', 'router.missingText': 'Adres eski bir bağlantıdan gelmiş olabilir.',
      'router.back': 'Panoya dön', 'router.errorTitle': 'Bu görünüm açılamadı',
      'router.errorText': 'Görünüm çizilirken bir hata oluştu. Ayrıntı tarayıcı konsolunda.',
      'data.missing': 'Sayfada veri bloğu yok.', 'data.unreadable': 'Veri bloğu okunamadı.',
      'data.errorTitle': 'Veri okunamadı', 'data.rebuild': 'Sayfayı uv run kb dashboard build ile yeniden üret.',
      'search.lesson': 'Dersler', 'search.lab': 'Laboratuvar', 'search.term': 'Terimler', 'search.guide': 'Rehberler',
      'search.market': 'Piyasalar', 'search.system': 'Veri sistemleri', 'search.source': 'Kaynaklar', 'search.evidence': 'Kanıt',
      'search.guideEnglish': 'Rehber, İngilizce', 'search.show': 'Program',
      'search.hint': 'Ders, terim, rehber, kaynak veya kanıt ara. Türkçe harf zorunlu değil.',
      'search.empty': 'Eşleşme yok. Daha kısa bir sözcük dene.', 'search.results': 'Arama sonuçları',
      'search.label': 'Ara', 'search.keys': 'Oklar seçer, Enter açar, Esc kapatır.',
    },
  });
})();
