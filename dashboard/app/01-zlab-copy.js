// Shared calculator interface copy. Lab-specific catalogues live with their calculators.
(function () {
  'use strict';
  window.KB.addMessages({
    en: {
      'lab.invalidInput': 'Enter a valid number in every input to see the results, or return to the example.',
      'lab.failed': 'Cannot calculate with these inputs: {message}',
      'lab.reset': 'Back to example',
      'lab.changed': 'You changed the inputs; these are no longer the example results.',
      'lab.presets': 'Preset scenarios',
      'lab.label': 'Calculator: {title}',
      'lab.missing': 'The calculator for {title} is not available yet. It will appear when dashboard/labs/{id}.js is added.',
      'lab.openFailed': 'Could not open {title}. Details are in the browser console.',
      'chart.keyboard': '{title}. Use the left and right arrow keys to read values.',
      'chart.table': 'View as table',
    },
    tr: {
      'lab.invalidInput': 'Sonuçları görmek için her alana geçerli bir sayı girin veya örneğe dönün.',
      'lab.failed': 'Bu girdilerle hesap yapılamadı: {message}',
      'lab.reset': 'Örneğe dön',
      'lab.changed': 'Değerleri değiştirdin, sonuçlar artık örnek değil.',
      'lab.presets': 'Hazır durumlar',
      'lab.label': 'Hesaplayıcı: {title}',
      'lab.missing': '{title} için hesaplayıcı henüz yazılmadı. Dosya dashboard/labs/{id}.js olarak eklenince burada açılır.',
      'lab.openFailed': '{title} açılamadı. Ayrıntı tarayıcı konsolunda.',
      'chart.keyboard': '{title}. Sol ve sağ ok tuşlarıyla değerleri oku.',
      'chart.table': 'Tablo olarak gör',
    },
  });
})();
