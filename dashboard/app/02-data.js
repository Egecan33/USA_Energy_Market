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
      pillars: list(source.pillars).map((pillar) => ({ ...pillar, name: PILLAR_NAMES[pillar.id] || pillar.name })),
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

  KB.loadData = function loadData() {
    const node = document.getElementById('kb-data');
    let raw = null;
    KB.dataProblem = '';
    if (!node) {
      KB.dataProblem = 'Sayfada veri bloğu yok.';
    } else {
      try {
        raw = JSON.parse(node.textContent);
      } catch (error) {
        KB.dataProblem = 'Veri bloğu okunamadı.';
      }
    }
    KB.data = normalize(raw);
    KB.idx = buildIndex(KB.data);
    return KB.data;
  };

  KB.pillarName = function pillarName(id) {
    const pillar = KB.idx.pillar.get(id);
    if (pillar && pillar.name) return pillar.name;
    return PILLAR_NAMES[id] || String(id);
  };

  // A lesson's neighbours along the course, for the previous and next links.
  KB.courseNeighbours = function courseNeighbours(id) {
    const { course } = KB.idx;
    const index = course.findIndex((lesson) => lesson.id === id);
    if (index < 0) return { previous: null, next: null };
    return { previous: course[index - 1] || null, next: course[index + 1] || null };
  };
})();
