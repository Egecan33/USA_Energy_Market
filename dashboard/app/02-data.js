// The embedded JSON, made safe to read. Views may assume every section exists: a missing or
// malformed section becomes empty here, and each view then shows its designed empty state.
(function () {
  'use strict';

  const KB = window.KB;

  const STAT_KEYS = [
    'shows', 'shows_with_feed', 'episodes', 'selected', 'selected_hours', 'transcripts',
    'mined_episodes', 'papers', 'reports', 'books', 'datasets', 'documents_with_text',
    'mined_documents', 'terms', 'guides', 'lessons_written', 'lessons_planned', 'labs',
  ];

  // The registry names pillars in English. The reader sees these.
  const PILLAR_NAMES = {
    'grid-fundamentals': 'Şebeke temelleri',
    'wholesale-design': 'Toptan piyasa tasarımı',
    'capacity-adequacy': 'Kapasite ve yeterlilik',
    'regional-markets': 'Bölgesel piyasalar',
    'transmission-interconnection': 'İletim ve şebeke bağlantısı',
    'regulation-institutions': 'Düzenleme ve kurumlar',
    'utilities-finance': 'Elektrik şirketleri ve finans',
    generation: 'Üretim',
    'storage-flexibility': 'Depolama ve esneklik',
    'demand-load-growth': 'Talep ve yük artışı',
    'natural-gas': 'Doğal gaz',
    'oil-refined-products': 'Petrol ve ürünleri',
    'coal-nuclear-fuel': 'Kömür ve nükleer yakıt',
    'environmental-markets': 'Çevre ve karbon piyasaları',
    'federal-policy-tax': 'Federal politika ve vergi',
    'trading-risk': 'Ticaret ve risk',
    'project-finance-development': 'Proje finansmanı ve geliştirme',
    'retail-affordability': 'Perakende ve karşılanabilirlik',
    'reliability-resilience': 'Güvenilirlik ve dayanıklılık',
    'data-analytics': 'Veri ve analitik',
  };

  const list = (value) => (Array.isArray(value) ? value : []);
  const object = (value) => (value && typeof value === 'object' && !Array.isArray(value) ? value : {});
  const count = (value) => (Number.isFinite(Number(value)) ? Number(value) : 0);

  function normalize(raw) {
    const source = object(raw);
    const stats = object(source.stats);
    const atlas = object(source.atlas);
    const evidence = object(source.evidence);
    const totals = object(evidence.totals);
    const shown = object(evidence.shown);
    const items = list(evidence.items);
    const counts = (from) => ({
      claims: count(from.claims),
      numbers: count(from.numbers),
      predictions: count(from.predictions),
    });
    return {
      ...source,
      as_of: typeof source.as_of === 'string' ? source.as_of : '',
      stats: Object.fromEntries(STAT_KEYS.map((key) => [key, count(stats[key])]).concat(
        stats.notes === undefined ? [] : [['notes', count(stats.notes)]],
      )),
      pillars: list(source.pillars).map((pillar) => ({ ...pillar, name: KB.language === 'tr' ? (PILLAR_NAMES[pillar.id] || pillar.name) : pillar.name })),
      tracks: list(source.tracks).map((track) => ({ ...track, lessons: list(object(track).lessons) })),
      lessons: object(source.lessons),
      labs: list(source.labs),
      markets: list(source.markets),
      atlas: { systems: list(atlas.systems), crosswalk: list(atlas.crosswalk) },
      guides: list(source.guides),
      terms: list(source.terms),
      shows: list(source.shows),
      episodes: list(source.episodes),
      documents: list(source.documents),
      datasets: list(source.datasets),
      evidence: { totals: counts(totals), shown: counts(shown), items },
    };
  }

  function byId(items, key) {
    const map = new Map();
    for (const item of items) {
      const id = item && item[key || 'id'];
      if (id !== undefined && id !== null && !map.has(id)) map.set(id, item);
    }
    return map;
  }

  function hueOf(track, position) {
    const hue = Number(track.hue);
    return Number.isInteger(hue) && hue >= 1 && hue <= 9 ? hue : (position % 9) + 1;
  }

  function buildIndex(data) {
    const course = [];
    const lessonMeta = new Map();
    data.tracks.forEach((track, t) => {
      track.number = t + 1;
      track.hueVar = `var(--hue-${hueOf(track, t)})`;
      track.lessons.forEach((lesson, i) => {
        const written = data.lessons[lesson.id];
        const entry = {
          ...lesson,
          status: lesson.status || (written ? written.status : '') || 'plan',
          track,
          position: i,
          code: `${t + 1}.${i + 1}`,
        };
        course.push(entry);
        lessonMeta.set(lesson.id, entry);
      });
    });
    return {
      course,
      lessonMeta,
      track: byId(data.tracks),
      pillar: byId(data.pillars),
      lab: byId(data.labs),
      term: byId(data.terms),
      guide: byId(data.guides),
      market: byId(data.markets),
      system: byId(data.atlas.systems),
      show: byId(data.shows),
      episode: byId(data.episodes),
      document: byId(data.documents),
      dataset: byId(data.datasets),
    };
  }

  function localized(row, language) {
    const result = { ...object(row) };
    for (const field of ['title', 'summary', 'bridge']) {
      if (language === 'tr' && typeof result[`${field}_tr`] === 'string' && result[`${field}_tr`]) {
        result[field] = result[`${field}_tr`];
      }
    }
    return result;
  }

  // A projection is disposable. No index or view may write back into canonical source data.
  KB.projectData = function projectData(raw, language) {
    const source = JSON.parse(JSON.stringify(object(raw)));
    const data = normalize(source);
    data.pillars = list(source.pillars).map((pillar) => ({
      ...pillar,
      name: language === 'tr' ? (PILLAR_NAMES[pillar.id] || pillar.name) : pillar.name,
    }));
    data.lessons = {};
    for (const [id, record] of Object.entries(object(source.lessons))) {
      const row = object(record);
      // Pre-language builds stored Turkish lessons flat; accept them without mislabelling them.
      const variants = row.en || row.tr || 'en' in row || 'tr' in row ? row : { tr: row };
      const usable = (value) => value && typeof value.html === 'string' && value.html.trim();
      const other = language === 'en' ? 'tr' : 'en';
      const selected = usable(variants[language]) ? language : usable(variants[other]) ? other : null;
      if (!selected) continue;
      data.lessons[id] = { ...variants[selected], id, contentLanguage: selected, isFallback: selected !== language };
    }
    data.tracks = data.tracks.map((track) => ({
      ...localized(track, language),
      lessons: track.lessons.map((lesson) => {
        const row = localized(lesson, language);
        const written = data.lessons[row.id];
        if (!row.title) row.title = written ? written.title : row.id;
        row.status = written ? written.status || row.status || 'taslak' : 'plan';
        return row;
      }),
    }));
    data.labs = data.labs.map((lab) => localized(lab, language));
    return data;
  };

  KB.applyLanguageData = function applyLanguageData() {
    KB.data = KB.projectData(KB.rawData, KB.language);
    KB.idx = buildIndex(KB.data);
    if (KB.dataProblemKey) KB.dataProblem = KB.t(KB.dataProblemKey);
    return KB.data;
  };

  KB.loadData = async function loadData() {
    const node = document.getElementById('kb-data');
    let raw = null;
    KB.dataProblemKey = '';
    KB.dataProblem = '';
    if (!node) {
      KB.dataProblemKey = 'data.missing';
    } else {
      try {
        const value = JSON.parse(node.textContent);
        raw = KB.decodeData ? await KB.decodeData(value) : value;
      } catch (error) {
        KB.dataProblemKey = 'data.unreadable';
      }
    }
    KB.rawData = object(raw);
    return KB.applyLanguageData();
  };

  KB.pillarName = function pillarName(id) {
    const pillar = KB.idx.pillar.get(id);
    if (pillar && pillar.name) return pillar.name;
    return (KB.language === 'tr' ? PILLAR_NAMES[id] : '') || String(id);
  };

  // A lesson's neighbours along the course, for the previous and next links.
  KB.courseNeighbours = function courseNeighbours(id) {
    const { course } = KB.idx;
    const index = course.findIndex((lesson) => lesson.id === id);
    if (index < 0) return { previous: null, next: null };
    return { previous: course[index - 1] || null, next: course[index + 1] || null };
  };
})();
