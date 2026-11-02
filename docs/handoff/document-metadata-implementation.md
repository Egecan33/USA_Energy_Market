# Document bibliography implementation receipt — 2026-11-02

Scope: bounded #31 on `fix/document-bibliography`. No registry, catalogue, text,
mining, or generated source-note changes were made by this worker. No commit/push.

## Cause and repair

`_work_doc` deliberately preferred provider identity, and ordinary `resolve_all`
skipped resolved rows. The renderer correctly overlaid catalogue citation fields while
keeping registry titles for stable note names. Neither default is reversed globally.

- `PaperEntry.prefer_registry_metadata` defaults false. Opted-in nonempty registry
  title/authors/year/venue/normalized DOI override provider identity. Whitespace-only
  scalar fields do not override. Provider acquisition fields remain under existing
  rules; successful refresh can update them, failed lookup retains the known row,
  and OCR state survives refresh. Curated strings use catalogue validation.
- Already-resolved entries apply curation without network requests. Forced and failed
  lookups cannot restore bad identity. Only changed identity fields are logged as
  `curated <id>: ...`; an unchanged ordinary rerun produces no curation log.
- `resolve_all(..., source_id=...)` and `kb papers resolve --id <id>` select exact
  paper/report IDs before any report update or catalogue write. Unknown IDs fail
  before catalogue creation/change or HTTP requests. Omitting the filter retains
  the original batch behavior and summary accounting.
- The merge loader retains an opted-in flag using existing edition precedence.
  Serialization omits false/default flags so unrelated rows gain no new field.
- Renderer implementation is unchanged. A temporary-root integration regression
  confirms corrected citation identity, stable note path/title, and unchanged mined
  working-paper caveat. Bibliographic correction does not certify the final article.

## RED → GREEN evidence

Tests preceded production edits. `/private/tmp/document-metadata-red.log` records
10 failures from missing source selection/CLI support, lost shard flag, and renderer
integration. `/private/tmp/document-metadata-red-identity.log` records 2 further failures:
the wrong upstream identity won, and no-request targeted curation was unsupported.
The empty-curated-field preservation control passed on baseline, as intended.

One first-green renderer assertion was corrected: fixture registry citation spelling
contains `Markets: Evidence`, while its stable note title omits the colon. This was
an expectation correction, not a production behavior change.

The final focused run is `/private/tmp/document-metadata-focused-final.log`: **563 passed
in 22.99 seconds**, exit 0; scoped Ruff returned **All checks passed**, exit 0.
The worker ran Ruff over all seven owned Python files and the complete three focused
test files. Lead owns complete required gates and fresh-environment validation before
integration/publication; this receipt does not claim them.

Coverage includes bad upstream versus unopted controls; empty fields; offline curation;
repeat idempotence/logging; successful/404/503 forced refresh repeated twice; preserved
acquisition and OCR; second-paper and report isolation; targeting a report; absent/existing
catalogue unknown-ID rejection; CLI behavior; shard carry-through/default omission; actual
resolver-to-rendered-note integration. All writes in regressions use temporary roots.

Latest worker live quota observation: 78% weekly at 2026-11-02 00:27:42 UTC.

## Frozen implementation SHA-256

| Path | SHA-256 |
|---|---|
| `src/kb/registry.py` | `07aa432fb649a0d0de13568351702c1aad6111cd07b23690a09101d28dfa1bc0` |
| `src/kb/papers.py` | `aa6945ed1e520405f09ba43c31638a6a5b8a745d1c52c7c85405041122737f2b` |
| `src/kb/commands/papers.py` | `5e9a849d5a02f4f08a07a3e55283fe05e5fb129ad4e2231d5d0dda0f1cf04b1d` |
| `src/kb/registry_merge.py` | `2c2f9d1ccf17df300e6786069cc9bebaebf616ecdc0ec4aed47ffc74e234d3d7` |
| `tests/test_papers.py` | `ed97147a0ab157516d4984922b0030d854c886111ecc4433e0443d77be2d7b07` |
| `tests/test_registry_merge.py` | `2e1d357ddb22e6f6153c3cc8920d2a5e826972f00eb36db22aac6c4e36dee737` |
| `tests/test_render.py` | `05a40cc2f9a4727019e1e5bcd59cb228de8def8781734bb4a1190ce9594204b9` |
