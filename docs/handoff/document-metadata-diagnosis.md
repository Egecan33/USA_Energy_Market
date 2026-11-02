# Bounded document metadata diagnosis — 2026-11-02

Scope: read-only inspection of `feat/merchant-transmission-mining`; no repository edits, real resolve/merge/render, commit or push. This memo is the only intentional file written.

## Finding

There is **no existing supported per-document curated metadata override or targeted CLI refresh**. The supported refresh is `uv run kb papers resolve --force`; it re-queries every paper, refreshes reports too, and can only correct this row if upstream OpenAlex now supplies corrected values. Normal resolve skips the existing resolved row. Current upstream OpenAlex data was deliberately not fetched, so this memo does not establish whether a live forced refresh would still be wrong.

The failure is an external bibliographic record accepted by the existing precedence rules, not a renderer ignoring an existing override:

- `src/kb/registry.py:46`: `PaperEntry` offers ordinary title/authors/year/venue/DOI/URL, no override field. Unknown fields are ignored by Pydantic; a probe adding `metadata_overrides` confirms it disappears during validation.
- `src/kb/papers.py:288` (`_work_doc`): nonempty OpenAlex title, authors, publication year, venue and DOI win; registry values are fallbacks.
- `src/kb/papers.py:382` (`resolve_all`): already-resolved rows are skipped unless `force=True`. No ID filter exists. `_merge` preserves a previous resolved row on failed resolution and preserves `needs_ocr` on successful refresh.
- `src/kb/commands/papers.py:20`: `resolve` exposes only `--force`.
- `src/kb/render/library.py:205`: nonempty catalog fields overlay registry fields. The registry still supplies stable note naming (`Document.name`), deliberately separate from the citation spelling.
- `src/kb/render/documents.py:70`: citation authors/year/title come from those merged fields.
- Existing `tests/test_render.py:1041` (`test_the_citation_line_shows_the_catalog_title`) explicitly asserts current catalog citation precedence. Reversing all precedence would change promised behavior.

## Reproduction and identity

Ran an in-memory `resolve_paper` call using `httpx.MockTransport`, with the correct real registry entry and a synthetic OpenAlex response shaped from the stored bad row. It made exactly one DOI lookup to `https://api.openalex.org/works/doi:10.1111/j.0022-1821.2005.00253.x` and returned:

```json
{"title":"MERCHANT TRANSMISSION INVESTMENT*","authors":["Paul L. Joskow","Jean Tirole Z"],"year":2003,"doi":"10.1111/j.0022-1821.2005.00253.x","pdf_url":"https://doi.org/10.3386/w9534"}
```

The registry supplied year 2005 and authors Paul Joskow / Jean Tirole. This proves registry correction alone cannot override a populated response. It does not claim that the synthetic response matches the current live API.

Primary bibliographic checks:

- [Wiley article page](https://onlinelibrary.wiley.com/doi/10.1111/j.0022-1821.2005.00253.x) identifies Paul Joskow and Jean Tirole, first published 13 June 2005, *The Journal of Industrial Economics* 53(2), pp.233–264, with the registry DOI. The displayed title's star is a linked footnote marker, so title capitalization/marker are presentational; the stray author `Z` is not supported there.
- [Official NBER PDF search result](https://www.nber.org/system/files/working_papers/w9534/w9534.pdf) identifies Working Paper 9534, February 2003, Paul L. Joskow and Jean Tirole. NBER landing-page open returned403; only its official indexed PDF text was consulted remotely.
- Local `data/text/papers/joskow2005merchant.md` starts with exactly that NBER cover and has `pages:65`. The extraction summary and method explicitly identify the 2003 working-paper version. Correcting final-publication metadata must retain this version boundary and existing page citations; equivalence with the final2005 article was not audited.

## Smallest robust repair if needed now

A narrow implementation would add **one opt-in registry flag to use curated bibliographic identity**, default false, and apply it in the resolver to nonempty registry title/authors/year/venue/DOI only. Leave abstract, OA status, PDF URL, OpenAlex ID, citations count and OCR state under current behavior. This avoids changing precedence for every catalog entry, avoids hardcoding a source ID, and makes future forced refreshes reproducible. Store the opt-in in the authoritative shard as well as merged registry so a later registry merge retains it. The source appears in `registry/shards/library/transmission-interconnection.yaml` (line42; no other merchant-ID shard match was found).

For a bounded operational refresh, add an optional exact-ID filter to `resolve_all` and CLI `resolve --id <id>`; default batch behavior remains unchanged. With `--force --id joskow2005merchant`, `kb` itself writes the one corrected row. Filtering must happen before processing reports or any other entries, and unknown IDs should fail before writing. No catalog or generated-note hand edits are needed. This is a proposed extension, **not an existing command**. If implementing an ID filter is outside this task, defer the metadata repair under its own issue rather than run a global refresh casually.

Meaningful regressions: start with a resolved bad row and correct opted-in registry, mock the bad OpenAlex response, run targeted forced resolution, and assert corrected bibliography plus unchanged OA URL/abstract/OpenAlex ID/citation count/OCR state. Include a second resolved paper and a report and assert no requests or row changes for them. A second forced refresh must retain correction; failed lookup must retain the previous good row. Keep an unopted-in control proving existing catalog preference remains. Render the corrected catalog in a temporary test root and assert both corrected citation year/authors and stable registry-based note title, with working-paper caveat retained from extraction.

`fetch` already skips a source when its PDF or extracted text exists (`src/kb/papers.py:570`); `extract` skips existing text (`:711`). Do not delete or replace the 2003 text to make it resemble the 2005 bibliography. No full test suite or regression implementation was run in this read-only diagnosis.
