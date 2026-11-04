# Dashboard Design

A single HTML file that teaches how the US energy market works, down to the calculations, and
keeps the whole knowledge base one click away. `kb dashboard build` regenerates it from the repo,
so it grows with the knowledge base.

## Intent

The reader is the owner, who knows electricity markets and wants full command of the US one. The
job of the page is to get them to "I can compute any US market number, say which tariff section
defines it and find it in published data."

Three things define success:

1. Every lesson is about the US market and stands on its own. Lessons do not compare with Turkey
   or any other market. EPTR appears in one place, the data atlas, because the owner asked what
   the US has in its place.
2. Every calculation is shown in full and can be run by hand: formula, terms, units, source,
   worked example, where it appears in published data.
3. Nothing is frozen. New transcripts, papers and mined evidence appear on the next build.

Non-goals: accounts, a server, live market data and editing content from the page.

## Decisions

| Topic | Decision |
|---|---|
| Language | English by default, with a Turkish option. Sources stay in their own language, marked as such. See Languages |
| Form | One self-contained HTML file. Opens by double-click, works offline, no CDN at runtime |
| Location | Sources in `dashboard/`, output in `dashboard/dist/index.html` (git-ignored) |
| Build | `kb dashboard build`, `make dashboard` |
| Stack | Vanilla JS and CSS, no framework, no bundler. KaTeX and fonts are vendored |
| Publishing | Local only. The owner decides whether it goes anywhere else |

## Languages

The interface defaults to English, with a persistent Turkish option. All 71 lessons have Turkish
versions; twenty-eight also have English versions. Until the remaining English versions are written,
English mode shows the available Turkish lesson with a visible language notice. A translated interface is not a completed lesson
translation. Market and data-atlas editorial content likewise retains its actual language.

- A switch in the top bar changes language in place. The choice is stored under `kb-lang`, in
  try/catch, and defaults to `en`. Routes are the same in both languages. `<html lang>` follows.
- Lessons live in `dashboard/content/lessons/en/<id>.md` and `dashboard/content/lessons/tr/<id>.md`.
- `tracks.yaml` and `labs.yaml` hold English in `title`, `summary` and hold Turkish in `title_tr`,
  `summary_tr`.
- In the page data, `lessons[id]` carries `en` and `tr` objects, each with `title`, `html`,
  `headings` and `quiz`. A lesson missing a language shows the other one with a visible note.
- UI copy comes from one table with `en` and `tr` entries. Views hold no hard-coded copy.
- Each calculator registers its own `strings` with `en` and `tr` entries.
- Field guides, the library and evidence stay in English in both modes.
- The two versions of a lesson carry the same formulas, numbers and sources.
- Optional `source_metadata_lang: en|tr` records the language of preserved bibliography
  annotations independently of lesson prose. The loader validates it; citation headings and dates
  follow the UI while the annotated records retain their declared language.

## Views

Hash routes use ASCII letters, digits and hyphens only.

| Route | View | Holds |
|---|---|---|
| `#pano` (start) | Pano | The course map, the next lesson, knowledge base status |
| `#ders-<id>` | Ders | One lesson |
| `#laboratuvar`, `#lab-<id>` | Laboratuvar | Interactive calculators |
| `#piyasalar`, `#piyasa-<id>` | Piyasalar | Schematic RTO map, one profile per market |
| `#veri`, `#veri-<id>` | Veri atlası | EPTR-to-US crosswalk and one card per data system |
| `#rehberler`, `#rehber-<id>` | Rehberler | The 20 field guides, in English |
| `#sozluk`, `#terim-<id>` | Sözlük | Taxonomy terms with definitions and Turkish equivalents |
| `#kutuphane`, `#kaynak-<id>` | Kütüphane | Shows, episodes, papers, reports, books, datasets |
| `#kanit` | Kanıt | Mined claims, numbers, predictions, filterable, with citations |
| `#nasil` | Nasıl kullanılır | How to use the page, the vault and the `kb` commands |

`Cmd/Ctrl+K` opens search across lessons, labs, terms, guides, sources and evidence.

## Lesson Shape

Every lesson has the same order, because the reader will use lessons as reference later:

1. **Giriş**: an opening paragraph with no heading: what the thing is and why it matters in the
   US market.
2. **Nasıl çalışır**: the mechanism in plain language.
3. **Hesap**: the exact formula in LaTeX, every term with units, the tariff or manual section.
4. **Örnek**: a worked example whose arithmetic was run in code.
5. **Laboratuvar**: an embedded calculator, where one exists.
6. **Veride nerede görürsün**: which system, report and field holds the result.
7. **Kendini sına**: three to five questions, each with an explanation of the right answer.
8. **Kaynaklar**: primary documents with section numbers, each dated.

A lesson's `status` is `taslak` or `dogrulandi`. `dogrulandi` means its formulas and examples
were checked against primary documents. The page shows the status.

## Files

```text
dashboard/
  app/            front-end source: *.css and *.js, concatenated in name order
  labs/           one <id>.js per calculator
  content/
    tracks.yaml   the curriculum: tracks and lessons in order
    labs.yaml     the calculators
    atlas.yaml    data systems and the EPTR crosswalk
    markets.yaml  RTO profiles
    howto.md      the "Nasıl kullanılır" text
    lessons/en/   English <id>.md variants, when written
    lessons/tr/   Turkish <id>.md variants
  vendor/         KaTeX, fonts and the offline inflater, pinned and licensed
  tests/          node --test files for pure calculator code
  dist/           build output, git-ignored
src/kb/dashboard.py          collect, render and assemble
src/kb/commands/dashboard.py the CLI
tests/test_dashboard.py
```

### Lesson files

```markdown
---
id: lmp-bilesenleri
track: fiyat
title: "LMP'nin üç bileşeni"
minutes: 20
status: taslak
as_of: 2026-11-01
labs: [lmp-3bara]
sources:
  - title: "PJM Manual 28: Operating Agreement Accounting"
    url: "https://..."
    section: "5.1"
quiz:
  - q: "..."
    choices: ["...", "...", "..."]
    answer: 1
    why: "..."
---

LMP, bir baradan alınacak bir sonraki megavatın maliyetidir. ...

## Nasıl çalışır

::: formul
$$LMP_i = \lambda + MCC_i + MLC_i$$
:::

{{lab:lmp-3bara}}
```

Containers: `formul`, `ornek`, `veri`, `dikkat`. Math uses `$...$` and `$$...$$` with
the Pandoc rule, so `$269.92/MW-day and $300` stays text. `{{lab:<id>}}` embeds a calculator.

### Calculators

Each file is a classic script that registers itself, so it can be concatenated and also loaded
in a test:

```js
KB.registerLab({
  id: 'lmp-3bara',
  title: '3 baralı LMP',
  defaults: { /* a realistic starting state */ },
  compute(inputs) { /* pure: returns numbers, no DOM */ },
  mount(el, api) { /* builds inputs, calls compute, draws the result */ },
})
```

`compute` must be pure and covered by a `node --test` file in `dashboard/tests/`, whose expected
values come from the Python-checked worked examples in the research notes. A calculator opens
already filled in with a realistic example, marked as an example.

## Data Contract

`kb dashboard build` embeds one transport object in the page as
`<script type="application/json" id="kb-data">`. The transport is
`{"encoding":"deflate-base64","data":"..."}`: deterministic zlib-compressed UTF-8 JSON,
base64 encoded. `KB.decodeData` restores the object below before booting the interface;
legacy uncompressed objects are also accepted. The browser uses native decompression when
available, with the pinned, licensed offline inflater as a fallback. Nothing is fetched at
runtime. The 16,000,000-byte limit applies to the assembled HTML including transport/assets;
mandatory lessons and guides are never silently removed. Any evidence limit keeps explicit
total and displayed counts. Sections with no data yet are empty, never missing, and the page
shows a designed empty state.

```jsonc
{
  "as_of": "2026-11-01",
  "stats": {
    "shows": 0, "shows_with_feed": 0, "episodes": 0, "selected": 0, "selected_hours": 0,
    "transcripts": 0, "mined_episodes": 0,
    "papers": 0, "reports": 0, "books": 0, "datasets": 0,
    "documents_with_text": 0, "mined_documents": 0,
    "terms": 0, "guides": 0, "lessons_written": 0, "lessons_planned": 0, "labs": 0
  },
  "pillars": [{ "id": "", "name": "" }],
  "tracks": [{
    "id": "", "title": "", "title_tr": "", "summary": "", "summary_tr": "", "hue": 1,
    "lessons": [{ "id": "", "title": "", "title_tr": "", "minutes": 0, "status": "plan|taslak|dogrulandi", "labs": [""] }]
  }],
  "lessons": { "<id>": {
    "id": "",
    "en": null,
    "tr": {
      "id": "", "track": "", "title": "", "minutes": 0, "status": "", "as_of": "", "updated": "",
      "html": "", "headings": [{ "id": "", "text": "", "level": 2 }],
      "labs": [""], "sources": [{ "title": "", "url": "", "section": "" }],
      "quiz": [{ "q": "", "choices": [""], "answer": 0, "why": "" }]
    }
  }},
  "labs": [{ "id": "", "title": "", "title_tr": "", "summary": "", "summary_tr": "", "track": "", "lesson": "" }],
  "markets": [{ "id": "", "name": "", "states": [""], "summary": "", "facts": [{ "label": "", "value": "" }], "guide": "" }],
  "atlas": {
    "systems": [{ "id": "", "name": "", "owner": "", "kind": "", "url": "", "access": "", "auth": "", "summary": "", "html": "" }],
    "crosswalk": [{ "topic": "", "eptr": "", "us": [{ "system": "", "name": "", "name_lang": "en|tr", "note": "" }] }]
  },
  "guides": [{ "id": "", "title": "", "pillars": [""], "status": "", "as_of": "", "html": "", "headings": [] }],
  "terms": [{ "id": "", "name": "", "aliases": [""], "definition": "", "tr": "", "pillars": [""] }],
  "shows": [{ "id": "", "name": "", "hosts": [""], "tier": "", "access": "", "pillars": [""], "focus": "", "perspective": "", "episodes": 0, "last_episode": "", "url": "" }],
  "episodes": [{ "id": "", "show": "", "title": "", "date": "", "minutes": 0, "transcript": "", "mined": false, "signal": 0, "one_liner": "", "summary": "", "url": "" }],
  "documents": [{ "id": "", "kind": "paper|report|book", "title": "", "authors": [""], "year": 0, "venue": "", "url": "", "pillars": [""], "why": "", "importance": 0, "has_text": false, "mined": false, "signal": 0, "summary": "" }],
  "datasets": [{ "id": "", "name": "", "publisher": "", "what": "", "access": "", "url": "", "pillars": [""] }],
  "evidence": {
    "totals": { "claims": 0, "numbers": 0, "predictions": 0 },
    "shown": { "claims": 0, "numbers": 0, "predictions": 0 },
    "items": [{ "kind": "claim|number|prediction", "text": "", "pillars": [""], "source": "", "source_title": "", "citation": "", "as_of": "", "confidence": "" }]
  }
}
```

Rules for the generator:

- `registry/taxonomy.yaml`, `papers.yaml`, `reports.yaml`, `books.yaml` and `data_sources.yaml`
  may not exist yet. Fall back to `registry/shards/taxonomy/` and `registry/shards/library/`,
  deduplicated by ID, first entry winning.
- `episodes` holds selected or mined episodes only, never the whole catalog. `stats.episodes`
  still counts the whole catalog.
- Lessons in `tracks.yaml` with no file get `status: plan` and no entry in `lessons`.
- If the file would pass 16 MB, cap `evidence.items` by signal and record the real counts in
  `totals` and `shown`, which the page displays. No silent caps.
- Render Markdown with markdown-it, HTML off. Obsidian links become in-app links when the
  target is known and plain text when not. Block references and `^t001234` anchors are dropped.
- Everything from the registry, catalog, transcripts and mined files is untrusted. The page
  renders such strings as text, never as HTML. Embedded JSON escapes `<`, `>`, `&`, U+2028 and
  U+2029. Links accept `http` and `https` only.
- The build is deterministic: same inputs, same bytes. Print the size of each section.

## Visual Direction

**Idea.** A control-room mimic board. The course is drawn as a one-line diagram, the single-line
schematic every grid engineer reads, and it is the first thing on the page.

**The course map.** A source symbol labelled Başlangıç feeds a main busbar. Each
track is a feeder dropping from that busbar. Each lesson is a breaker on its feeder. Finishing a
lesson closes its breaker and energises the section behind it. Breakers follow the North American
control-room convention, red closed and green open, and the legend says so. On load, the current
energisation runs once from the source to the reader's position; with reduced motion it is
simply drawn. On a phone the feeders stack as vertical strips. The map is SVG generated from the
curriculum, has a text equivalent, and works with the keyboard.

This is the one bold element. Everything else stays quiet and disciplined.

**Colour.** Cool panel greys taken from switchgear paint, not warm paper. Both themes are designed,
through tokens, following the Artifact theme pattern (`:root`, the `prefers-color-scheme` block,
`[data-theme]`).

| Token | Light | Dark | Role |
|---|---|---|---|
| `--panel` | `#DFE5E3` | `#1E282C` | Board behind everything |
| `--sheet` | `#F7F9F8` | `#263237` | Reading surface |
| `--ink` | `#17272C` | `#E7EDEB` | Text |
| `--ink-2` | `#4B5E64` | `#A9B8B7` | Secondary text |
| `--rule` | `#B7C3C1` | `#3C4B50` | Hairlines, dead lines |
| `--accent` | `#0E5C8A` | `#6CB4E0` | Links and controls |
| `--closed` | `#C2281D` | `#F0705F` | Breaker closed |
| `--open` | `#1C7A4D` | `#5CC795` | Breaker open |

Track hues are nine colours run through the `dataviz` skill's validator for both themes. They
identify tracks; they never carry good or bad.

**Type.** Barlow (Semi Condensed for headings and labels), the plain sign-painter's face, for
UI. Source Serif 4 for lesson text. KaTeX for math. A system monospace only for real code.
Both faces must carry Turkish letters, so vendor the `latin-ext` subsets as well. Numbers in tables
use tabular figures.

**Layout.** Left-aligned. On wide screens a narrow left rail carries navigation and a compact view
of the current track; lesson text sits at about 68 characters; a right rail appears above
1200 px with the lesson's headings. Phones get one column, a top bar and a menu sheet.

**Avoid.** Cards around everything, one radius on everything, tracked-out capitals above headings,
middle-dot metadata strings, monospace labels, arrows appended to links, emoji markers, big-number
tiles as the page opener, cream paper, a lone neon accent.

## Writing

Plain Turkish, short sentences, active voice, no filler. Name things as the reader knows them.
Keep US terms in English the first time and explain them. An example is marked as an example.
Errors and empty states say what is missing and how it gets filled. No AI attribution anywhere.

## Quality Bar

- Opens from `file://` with no network, console clean.
- Works at 360 px, 768 px and 1440 px, light and dark, with no sideways page scroll.
- Keyboard reachable, visible focus, reduced motion respected.
- Survives empty data and blocked `localStorage`.
- No element from downloaded text can run script.
- Progress lives in `localStorage` under `kb-progress-v1`, wrapped in try/catch.
- File stays at or under 16 MB.
