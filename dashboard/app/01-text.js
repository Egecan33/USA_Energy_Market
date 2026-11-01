// Locale-aware text helpers and the prefix index. Pure code, covered by dashboard/tests/text.test.mjs.
(function () {
  'use strict';

  const KB = window.KB;

  const FOLD = {
    'İ': 'i', I: 'i', 'ı': 'i', 'Ş': 's', 'ş': 's', 'Ğ': 'g', 'ğ': 'g', 'Ü': 'u', 'ü': 'u',
    'Ö': 'o', 'ö': 'o', 'Ç': 'c', 'ç': 'c', 'Â': 'a', 'â': 'a', 'Î': 'i', 'î': 'i', 'Û': 'u', 'û': 'u',
  };

  // İstanbul, ISTANBUL, istanbul and ıstanbul all fold to the same string.
  KB.fold = function fold(text) {
    if (text === null || text === undefined) return '';
    return String(text)
      .replace(/[İIıŞşĞğÜüÖöÇçÂâÎîÛû]/g, (letter) => FOLD[letter])
      .toLowerCase()
      .normalize('NFD')
      .replace(/[̀-ͯ]/g, '');
  };

  KB.tokens = function tokens(text) {
    return KB.fold(text).split(/[^a-z0-9]+/).filter(Boolean);
  };

  const EN_MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const MONTHS = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık'];

  function number(value, decimals) {
    const digits = decimals === undefined ? 0 : decimals;
    const numeric = Number(value);
    if (!Number.isFinite(numeric)) return '';
    const rounded = Number(numeric.toFixed(digits));
    const text = new Intl.NumberFormat(KB.language === 'tr' ? 'tr-TR' : 'en-US', {
      minimumFractionDigits: digits,
      maximumFractionDigits: digits,
    }).format(rounded === 0 ? 0 : rounded);
    return text.replace('-', '−');
  }

  KB.fmt = {
    num: number,
    int: (value) => number(value, 0),
    money: (value) => number(value, 0),

    // Axis ticks: in full under 10.000, then compact.
    compact(value) {
      const size = Math.abs(value);
      if (size >= 1e6) return `${number(value / 1e6, size % 1e6 === 0 ? 0 : 1)}${KB.language === 'tr' ? ' mn' : 'm'}`;
      if (size >= 1e4) return `${number(value / 1e3, size % 1e3 === 0 ? 0 : 1)}${KB.language === 'tr' ? ' bin' : 'k'}`;
      return number(value, 0);
    },

    // ISO dates, whole or partial, without going through the time zone.
    date(value) {
      const match = /^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?/.exec(String(value === null || value === undefined ? '' : value));
      if (!match) return value ? String(value) : '';
      const [, year, month, day] = match;
      const monthName = month ? (KB.language === 'tr' ? MONTHS : EN_MONTHS)[Number(month) - 1] : '';
      if (month && !monthName) return String(value);
      if (day) return KB.language === 'tr' ? `${Number(day)} ${monthName} ${year}` : `${monthName} ${Number(day)}, ${year}`;
      return month ? `${monthName} ${year}` : year;
    },
  };

  const collators = Object.fromEntries(['en', 'tr'].map((lang) => [lang, new Intl.Collator(lang, { sensitivity: 'base', numeric: true })]));
  KB.compare = (a, b) => collators[KB.language === 'tr' ? 'tr' : 'en'].compare(String(a === null || a === undefined ? '' : a), String(b === null || b === undefined ? '' : b));

  const STOP = new Set([
    'bir', 'bu', 'de', 'da', 've', 'ile', 'icin', 'olan', 'gibi', 'daha',
    'the', 'of', 'and', 'to', 'in', 'a', 'an', 'for', 'on', 'is', 'are', 'that', 'it', 'as', 'by', 'with',
  ]);

  const MAX_POSTINGS = 30000;
  const TITLE = 2;
  const BODY = 1;

  // Tokens sit in one sorted array, so a prefix is a range found by binary search.
  // Each posting packs a document number and its best weight.
  class PrefixIndex {
    constructor() {
      this.building = new Map();
      this.keys = [];
      this.postings = [];
    }

    add(docId, title, body) {
      this.addText(docId, title, TITLE, false);
      if (body) this.addText(docId, body, BODY, true);
    }

    addText(docId, text, weight, skipStop) {
      for (const token of new Set(KB.tokens(text))) {
        if (skipStop && (token.length < 2 || STOP.has(token))) continue;
        let list = this.building.get(token);
        if (!list) {
          list = [];
          this.building.set(token, list);
        }
        const last = list.length ? list[list.length - 1] : -1;
        if (last >> 2 === docId) {
          if ((last & 3) < weight) list[list.length - 1] = (docId << 2) | weight;
        } else {
          list.push((docId << 2) | weight);
        }
      }
    }

    freeze() {
      this.keys = [...this.building.keys()].sort();
      this.postings = this.keys.map((key) => this.building.get(key));
      this.building = new Map();
      return this;
    }

    lowerBound(prefix) {
      let low = 0;
      let high = this.keys.length;
      while (low < high) {
        const middle = (low + high) >> 1;
        if (this.keys[middle] < prefix) low = middle + 1;
        else high = middle;
      }
      return low;
    }

    matchToken(token) {
      const hits = new Map();
      let scanned = 0;
      for (let i = this.lowerBound(token); i < this.keys.length; i += 1) {
        const key = this.keys[i];
        if (!key.startsWith(token)) break;
        const exact = key.length === token.length;
        for (const posting of this.postings[i]) {
          const docId = posting >> 2;
          const score = (posting & 3) * (exact ? 3 : 1) + token.length / key.length;
          if (!hits.has(docId) || hits.get(docId) < score) hits.set(docId, score);
        }
        scanned += this.postings[i].length;
        if (scanned > MAX_POSTINGS) break;
      }
      return hits;
    }

    // Every query word must match. Returns document numbers, best first.
    search(query, limit) {
      const words = KB.tokens(query);
      if (!words.length) return [];
      let scores = null;
      for (const word of words) {
        const hits = this.matchToken(word);
        if (scores === null) {
          scores = hits;
        } else {
          const merged = new Map();
          for (const [docId, score] of scores) {
            if (hits.has(docId)) merged.set(docId, score + hits.get(docId));
          }
          scores = merged;
        }
        if (!scores.size) return [];
      }
      return [...scores.entries()]
        .sort((a, b) => b[1] - a[1] || a[0] - b[0])
        .slice(0, limit || 50)
        .map((entry) => entry[0]);
    }
  }

  KB.PrefixIndex = PrefixIndex;
})();
