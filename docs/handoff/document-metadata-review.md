# Document bibliography review — 2026-11-02

Independent bounded review of #31 on `fix/document-bibliography`, against base
`6e2adf7`. **No reproduced blocking finding.** The reviewed implementation remains
frozen: all seven Python file SHA-256 values matched the table in
`document-metadata-implementation.md` before and after independent probes.

## Scope and result

Read the plan, diagnosis, baseline resolver/models/CLI/renderer and library-merge
path, then the complete seven-file implementation/test diff after worker freeze.
No production code, registries, catalogue, extracted text, mining records or
generated notes were edited during this review. All behavioral writes used
temporary roots. No real resolve/merge/render command, commit or push was run.

| Dimension | Result |
|---|---|
| Correctness | No reproduced defect in explicit curation, default precedence, target isolation or retention behavior. |
| Security | No new endpoint or source-text instruction path; unknown IDs fail before requests or catalogue writes. |
| Performance | No material concern in the bounded diff; selection uses the existing in-memory registry/catalogue batch model. |
| Maintainability | The opt-in is confined to paper identity fields, and false/default serialization is explicitly omitted. |

Positive compatibility checks:

- Unopted provider citation precedence and the existing renderer spelling
  contract remain intact; renderer production code is unchanged.
- Opted-in nonempty title, authors, year, venue and normalized DOI are applied
  without replacing provider acquisition fields. A successful forced lookup may
  update acquisition metadata under the existing rules; a failed lookup retains
  the previous resolved row. OCR state survives successful and failed refreshes.
- Already-resolved rows can accept explicit curation without a request. Repeated
  application leaves the catalogue bytes and curation log unchanged.
- Exact filtering happens before report updates and catalogue writes. A second
  paper and report retain their row values, including during repeated forced
  success/404/503 cases. Targeting a report requires no paper request.
- Shard serialization retains an opted-in flag without adding false/default
  fields to unrelated rows. Existing edition and source precedence are unchanged.
- The resolver-to-renderer regression checks stable note identity, corrected
  bibliography, retained working-paper caveat and unchanged mined JSON bytes.

## Fresh verification

Reviewer independently ran:

```bash
uv run pytest tests/test_papers.py tests/test_registry_merge.py tests/test_render.py -q
uv run ruff check src/kb/registry.py src/kb/papers.py src/kb/commands/papers.py src/kb/registry_merge.py tests/test_papers.py tests/test_registry_merge.py tests/test_render.py
```

The complete focused run passed with exit 0: 234 paper tests, 47 registry-merge
tests and 282 renderer tests, **563 total**. Scoped Ruff returned `All checks
passed!`, exit 0. `uv` ignored an unrelated inherited `VIRTUAL_ENV` and selected
this project's environment; this review does not claim a fresh-environment run.

An additional independent Python probe used `TemporaryDirectory`, `KB_ROOT` and
`httpx.MockTransport`, with no real HTTP requests. It confirmed:

1. Case-changed and prefix-only IDs (`PAPER`, `pape` for `paper`) fail without
   catalogue changes or requests.
2. A forced lookup returning HTTP 429 with `Retry-After: 3600` defers once, applies
   curated identity to the retained resolved row, and preserves OA/PDF URL,
   abstract, OpenAlex ID, citation count and OCR state. A similarly named second
   paper and a report are unchanged; the next offline rerun is byte-idempotent.
3. Two same-edition duplicate shards, one opted in and one unopted, retain the
   flag through the existing merge rules. An unrelated default entry receives no
   flag, and a repeated merge is byte-idempotent.

## Limits and handoff

This is a code and temporary-fixture review, not a primary-source bibliography
audit or a check of the owner's real targeted repair. It does not establish that
the February 2003 NBER WP9534 text equals the final 2005 article. The supplied-text
version, extraction claims and page citations must remain explicit after the
real catalogue correction and render.

Lead owns the authoritative shard opt-in, kb-written catalogue repair, actual
source-note inspection, source/mining hash preservation, full required gates,
fresh-environment validation, dashboard/browser checks, issue updates and any
publication. No broader resolver, ingestion or registry audit is claimed.
