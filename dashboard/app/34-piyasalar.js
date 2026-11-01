// Piyasalar: a schematic tile map of states coloured by RTO, and a profile per market.
(function () {
  'use strict';

  const KB = window.KB;
  const { h, s } = KB;

  // Column and row of each state on the usual tile grid.
  const TILES = {
    AK: [0, 0], ME: [10, 0],
    WI: [5, 1], VT: [9, 1], NH: [10, 1],
    WA: [0, 2], ID: [1, 2], MT: [2, 2], ND: [3, 2], MN: [4, 2], IL: [5, 2], MI: [6, 2], NY: [8, 2], MA: [9, 2],
    OR: [0, 3], NV: [1, 3], WY: [2, 3], SD: [3, 3], IA: [4, 3], IN: [5, 3], OH: [6, 3], PA: [7, 3], NJ: [8, 3], CT: [9, 3], RI: [10, 3],
    CA: [0, 4], UT: [1, 4], CO: [2, 4], NE: [3, 4], MO: [4, 4], KY: [5, 4], WV: [6, 4], VA: [7, 4], MD: [8, 4], DE: [9, 4],
    AZ: [1, 5], NM: [2, 5], KS: [3, 5], AR: [4, 5], TN: [5, 5], NC: [6, 5], SC: [7, 5], DC: [8, 5],
    OK: [3, 6], LA: [4, 6], MS: [5, 6], AL: [6, 6], GA: [7, 6],
    HI: [0, 7], TX: [3, 7], FL: [8, 7],
  };

  const NAMES = {
    AK: 'Alaska', AL: 'Alabama', AR: 'Arkansas', AZ: 'Arizona', CA: 'California', CO: 'Colorado', CT: 'Connecticut',
    DC: 'Washington DC', DE: 'Delaware', FL: 'Florida', GA: 'Georgia', HI: 'Hawaii', IA: 'Iowa', ID: 'Idaho', IL: 'Illinois',
    IN: 'Indiana', KS: 'Kansas', KY: 'Kentucky', LA: 'Louisiana', MA: 'Massachusetts', MD: 'Maryland', ME: 'Maine', MI: 'Michigan',
    MN: 'Minnesota', MO: 'Missouri', MS: 'Mississippi', MT: 'Montana', NC: 'North Carolina', ND: 'North Dakota', NE: 'Nebraska',
    NH: 'New Hampshire', NJ: 'New Jersey', NM: 'New Mexico', NV: 'Nevada', NY: 'New York', OH: 'Ohio', OK: 'Oklahoma', OR: 'Oregon',
    PA: 'Pennsylvania', RI: 'Rhode Island', SC: 'South Carolina', SD: 'South Dakota', TN: 'Tennessee', TX: 'Texas', UT: 'Utah',
    VA: 'Virginia', VT: 'Vermont', WA: 'Washington', WI: 'Wisconsin', WV: 'West Virginia', WY: 'Wyoming',
  };

  const CODE_BY_NAME = new Map(Object.entries(NAMES).map(([code, name]) => [KB.fold(name), code]));

  // A market keeps its colour whatever else is on the map. Anything that is not one of the
  // seven RTOs is drawn in the neutral fill, as a region without an RTO.
  const SLOTS = [[/pjm/, 1], [/miso/, 2], [/spp/, 3], [/ercot/, 4], [/caiso/, 5], [/nyiso/, 6], [/iso-?ne/, 7]];

  const CELL = 44;
  const GAP = 2;

  const slotOf = (market) => {
    const key = KB.fold(market.id);
    const found = SLOTS.find(([pattern]) => pattern.test(key));
    return found ? found[1] : 0;
  };

  const fill = (slot) => (slot ? `var(--rto-${slot})` : 'var(--rto-none)');
  const ink = (slot) => (slot ? `var(--rto-ink-${slot})` : 'var(--rto-none-ink)');

  function codesOf(market) {
    return (Array.isArray(market.states) ? market.states : []).map((state) => {
      const text = String(state).trim();
      const code = text.toUpperCase();
      return TILES[code] ? code : CODE_BY_NAME.get(KB.fold(text)) || null;
    }).filter(Boolean);
  }

  function marketsByState(markets) {
    const map = new Map();
    for (const market of markets) {
      for (const code of codesOf(market)) {
        if (!map.has(code)) map.set(code, []);
        map.get(code).push(market);
      }
    }
    return map;
  }

  function tile(code, owners, highlight) {
    const [col, row] = TILES[code];
    const x = col * (CELL + GAP);
    const y = row * (CELL + GAP);
    const slots = owners.length ? owners.map(slotOf) : [0];
    const stripe = CELL / slots.length;
    const dimmed = highlight && !owners.some((market) => market.id === highlight);
    const single = slots.length === 1;
    const label = owners.length ? owners.map((market) => market.name).join(', ') : KB.t('view.non.rto');
    return s('a', {
      class: `tile${dimmed ? ' is-dim' : ''}`,
      href: owners.length ? `#piyasa-${owners[0].id}` : '#piyasalar',
      tabindex: code === 'WA' ? '0' : '-1',
      'aria-label': `${NAMES[code]}: ${label}`,
      'data-col': col,
      'data-row': row,
      'data-code': code,
    },
    slots.map((slot, i) => s('rect', { x: x + stripe * i, y, width: stripe, height: CELL, fill: fill(slot) })),
    single ? null : s('rect', { class: 'tile__plate', x: x + 8, y: y + 13, width: CELL - 16, height: 18 }),
    s('text', {
      class: 'tile__code',
      x: x + CELL / 2,
      y: y + CELL / 2 + 4.5,
      'text-anchor': 'middle',
      style: single ? `fill:${ink(slots[0])}` : 'fill:var(--ink)',
    }, code),
    s('rect', { class: 'tile__edge', x: x + 1, y: y + 1, width: CELL - 2, height: CELL - 2 }));
  }

  function tileMap(markets, options) {
    const owners = marketsByState(markets);
    const highlight = options && options.highlight;
    const size = 11 * CELL + 10 * GAP;
    const height = 8 * CELL + 7 * GAP;
    const svg = s('svg', {
      class: 'tilemap',
      viewBox: `0 0 ${size} ${height}`,
      role: 'group',
      'aria-label': KB.t('view.schematic.map.of.states.by.rto'),
    }, Object.keys(TILES).map((code) => tile(code, owners.get(code) || [], highlight)));

    KB.ui.rovingGrid(svg, '.tile');
    const show = (event) => {
      const link = event.target instanceof Element ? event.target.closest('.tile') : null;
      if (!link) return;
      const code = link.getAttribute('data-code');
      const list = owners.get(code) || [];
      KB.ui.tip.show(link, [
        h('strong', null, NAMES[code]),
        h('span', null, list.length ? list.map((market) => market.name).join(', ') : KB.t('view.non.rto.region')),
      ]);
    };
    svg.addEventListener('pointerover', show);
    svg.addEventListener('focusin', show);
    svg.addEventListener('pointerout', () => KB.ui.tip.hide());
    svg.addEventListener('focusout', () => KB.ui.tip.hide());
    return svg;
  }

  function legend(markets, svg) {
    const items = markets.map((market) => h('li', null,
      h('a', {
        href: `#piyasa-${market.id}`,
        onpointerenter: () => focusMarket(svg, market),
        onpointerleave: () => focusMarket(svg, null),
        onfocus: () => focusMarket(svg, market),
        onblur: () => focusMarket(svg, null),
      },
      h('span', { class: 'swatch', style: `background:${fill(slotOf(market))}` }), market.name)));
    items.push(h('li', null, h('span', { class: 'swatch', style: `background:${fill(0)}` }), KB.t('view.non.rto.region')));
    return h('ul', { class: 'tile-legend' }, items);
  }

  function focusMarket(svg, market) {
    const owners = market ? new Set(codesOf(market)) : null;
    for (const link of svg.querySelectorAll('.tile')) {
      link.classList.toggle('is-dim', Boolean(owners) && !owners.has(link.getAttribute('data-code')));
    }
  }

  function marketTable(markets) {
    return h('div', { class: 'table-wrap' },
      h('table', { class: 'data-table market-table' },
        h('caption', null, KB.t('view.map.as.a.table')),
        h('thead', null, h('tr', null,
          h('th', { scope: 'col' }, KB.t('view.market')),
          h('th', { scope: 'col' }, KB.t('view.states')),
          h('th', { scope: 'col' }, KB.t('view.summary')))),
        h('tbody', null, markets.map((market) => h('tr', null,
          h('th', { scope: 'row' }, h('a', { href: `#piyasa-${market.id}` }, market.name)),
          h('td', null, codesOf(market).join(', ')),
          h('td', { lang: 'tr' }, market.summary || ''))))));
  }

  const SCHEMATIC = () => KB.t('view.market.schematic');

  function factContent(fact) {
    const text = String(fact.value || '');
    const source = text.match(/^(.*?)\s+(https?:\/\/\S+)$/);
    return source && KB.safeUrl(source[2])
      ? KB.extLink(source[2], source[1].replace(/:\s*$/, ''))
      : text;
  }

  KB.route('piyasalar', {
    nav: 'piyasalar',
    title: () => KB.t('view.markets'),
    render(main) {
      const markets = KB.data.markets.filter((market) => market && market.id);
      const sheet = h('div', { class: 'sheet' },
        KB.ui.sourceNotice('tr'),
        KB.ui.pageHead(KB.t('view.markets'), KB.t('view.the.us.has.seven.iso.rto.market.operators.and.large.regions.outside.an')));
      main.append(sheet);
      if (!markets.length) {
        sheet.append(KB.ui.empty({
          title: KB.t('view.no.market.profiles.yet'),
          text: KB.t('view.the.map.uses.the.markets.state.lists.these.lists.are.not.available.yet'),
          how: KB.t('view.add.profiles.to.dashboard.content.markets.yaml.to.populate.the.map.and'),
        }));
        return;
      }
      const svg = tileMap(markets);
      sheet.append(
        h('figure', { class: 'tile-figure' },
          svg,
          h('figcaption', null, SCHEMATIC())),
        legend(markets, svg),
        marketTable(markets),
      );
    },
  });

  KB.routePrefix('piyasa-', {
    nav: 'piyasalar',
    title: () => KB.t('view.market'),
    render(main, id) {
      const market = KB.idx.market.get(id);
      if (!market) {
        main.append(h('div', { class: 'sheet' }, KB.ui.empty({
          title: KB.t('view.market.not.found'),
          page: true,
          text: KB.t('view.no.market.with.this.name.was.found'),
          action: h('a', { class: 'btn', href: '#piyasalar' }, KB.t('view.back.to.markets')),
        })));
        return;
      }
      KB.setTitle(market.name);
      const facts = Array.isArray(market.facts) ? market.facts : [];
      const guide = market.guide ? KB.idx.guide.get(market.guide) : null;
      const codes = codesOf(market);
      main.append(h('div', { class: 'sheet' },
        KB.ui.sourceNotice('tr'),
        h('div', { lang: 'tr' }, KB.ui.pageHead(market.name, market.summary || '')),
        h('div', { class: 'market-grid' },
          h('div', { class: 'market-facts' },
            facts.length ? h('dl', { class: 'fact-table', lang: 'tr' }, facts.map((fact) => h('div', null,
              h('dt', null, fact.label), h('dd', null, factContent(fact))))) : h('p', { class: 'muted' }, KB.t('view.no.numeric.summary.is.available.for.this.market.yet')),
            guide ? h('p', null, KB.t('view.guide'), h('a', { href: `#rehber-${guide.id}` }, guide.title)) : null,
            h('p', null, h('a', { href: '#piyasalar' }, KB.t('view.all.markets')))),
          h('figure', { class: 'tile-figure tile-figure--small' },
            tileMap(KB.data.markets, { highlight: id }),
            h('figcaption', null, codes.length
              ? KB.t('view.market.states', { market: market.name, states: codes.map((code) => NAMES[code]).join(', ') })
              : KB.t('view.no.state.list.is.available.for.this.market'))))));
    },
  });
})();
