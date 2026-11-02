# Registry shard merge review

Audit date: 2026-11-02. Branch `feat/merchant-transmission-mining`; audited base
`22abe203f2159a1fa519cd957a79c5961a19bd86`. Scope: `src/kb/registry_merge.py`,
its CLI wrapper and all `tests/test_registry_merge.py`; registry models and the alias consumer
were read for context. No selection, correction, ASR or other subsystem approval is implied.

## Reproduced defect (issue #30; P2)

**Case folding the global `no_autolink` set blocks a distinct case-sensitive short alias.**
At `src/kb/registry_merge.py:589` and `:595`, `_key` normalizes every block and candidate,
turning both `VAR` and `VaR` into `var`. This contradicts the existing `_claim` rule at
`:485` and the existing short-alias case tests. A block on one entry therefore disables an
unrelated entry's otherwise valid alias, without an error or decision note.

Minimal taxonomy shard:

```yaml
concepts:
  - name: Reactive Power
    aliases: [VAR]
  - name: Value at Risk
    aliases: [VaR]
    no_autolink: [VaR]
```

Before merging, `autolink_text("VAR and VaR.", build_alias_index(taxonomy), "Other")`
returns `("[[Reactive Power|VAR]] and VaR.", 1)`. After merging these same entries in a
temporary root, it returns `("VAR and VaR.", 0)`; Reactive Power gains `no_autolink: [VAR]`.
The reverse fixture (blocking `VAR` only) also blocks `VaR` incorrectly.

This affects current real shards: `registry/shards/taxonomy/trading-risk.yaml` explicitly
blocks Value at Risk's `VaR`; `registry/shards/taxonomy/grid-fundamentals.yaml:28` declares
Reactive Power aliases `[VAR, MVAR, Mvar, reactive support]` without a block. Copying all
20 real taxonomy shards into a temporary registry and merging there reproduces the added
`VAR` block, with no merge errors. The current generated `registry/taxonomy.yaml` already
contains that unintended block. Actual repository registry output was not written.

## Evidence and limits

- Baseline `uv run pytest tests/test_registry_merge.py -q`: 38 cases passed, exit 0.
- Standalone consumer regression: one test fails on the exact lost-link assertion, pytest
  exit 1. Fixture, log and actual exit record are retained under
  `/var/folders/qv/512m6v5s1dq3mzkd2tg7gmr80000gn/T/usa-registry-merge-audit-3xkwy_7u/`.
  Reproduce with `uv run pytest <that-directory>/test_no_autolink_case.py -q`.
- Full library/taxonomy merge implementation and existing tests were read. Existing tests
  cover shard ordering, edition priority, same-edition gap filling, older-edition URL exclusion,
  duplicate IDs and partial malformed-shard behavior. No other defect was reproduced in this
  bounded audit. Source-priority behavior passing its scoped tests is not a wider data audit.
- Tests and fixture merges wrote only temporary roots. No real `kb registry merge` was run;
  no source/content changes, commits or pushes occurred during the audit.

## Fix follow-up

The root authorized a separate bounded issue #30 fix after this finding. Implementation and
red/green evidence will be recorded here; actual generated-registry refresh remains root-owned.


## First issue #30 implementation (superseded after independent review)

Production change is restricted to two substitutions in `_merge_taxonomy`: use existing
`_claim(term)` instead of `_key(term)` when constructing the global block set and when testing
an output term against it. This reuses the same exact-short/normalized-long semantics used
for alias ownership; there are no new casing heuristics. Ambiguity handling and source/edition
priority are unchanged.

Added four consumer-level regression cases to `tests/test_registry_merge.py`:

1. Explicit `VaR` block leaves `VAR` linkable.
2. Explicit `VAR` block leaves `VaR` linkable.
3. A block on the identical short alias survives duplicate-entry merging across shards.
4. A long alias block propagates through case/punctuation normalization to the alias's owner.

Red phase ran against unchanged production code: 40 cases passed and the two cross-case
consumer assertions failed, actual pytest exit 1. Green phase:
`uv run pytest tests/test_registry_merge.py -o addopts=` collected 42 cases and passed all 42
in 0.90 s, exit 0. Focused Ruff on the production/test files and `git diff --check` pass.
The standalone original consumer regression was retained as audit evidence; the repository
regressions are the maintained tests.

The copied real taxonomy shards were merged again only in their temporary root after the fix.
Exactly one merged concept/entity record changed: Reactive Power's `no_autolink` became empty
instead of `[VAR]`. Value at Risk retains `[VaR]`. The consumer now renders
`VAR and VaR.` as `[[Reactive Power|VAR]] and VaR.` with one link; merge errors remain empty.
No actual generated registry, library source, vault note or other subsystem was modified.
Root owns actual registry regeneration, independent review, broad integration checks and publishing.

Frozen implementation SHA-256:

- `src/kb/registry_merge.py`:
  `ed13e9b6e99a11ddc6925ff2d818d4d5d4bafe9202d91e1deeb146edbf2d904a`
- `tests/test_registry_merge.py`:
  `7c96b54ca9fc711cb305821b1a8735ee1a195f148e1dcae67c625bc7162f73af`

Raw `issue30-red.log`, `issue30-green.log`, their actual exit JSON records, and the copied-real-shard
before/after record `issue30-real-shards-green.json` are in the temporary audit directory above.
No full-suite, remote-CI or independent-review claim is made by this bounded fix receipt.


## Independent-review correction: owner-local blocks (current frozen revision)

The first two-line fix was **not ready for integration**: independent review reproduced a lost
owner-local block, `Concept(name="Basis", no_autolink=["BASIS"])`. The existing autolinker
and baseline merger suppress `Basis`; the first fix discarded that suppression. The independent
finding is retained in [registry-merge-fix-review.md](registry-merge-fix-review.md).

Added four merge-through regression cases before changing production again:

1. Canonical `Basis` preserves the owner-local block spelling `BASIS`.
2. An owner-local `var` block suppresses its declared `VAR`, leaving another owner's `VaR` linkable.
3. An owner-local `VAR` block suppresses its declared `VaR`, leaving another owner's `VAR` linkable.
4. One owner declaring both `VAR` and `VaR` retains its case-insensitive block on both variants.

On the first fix these four cases failed and the previous 42 passed (pytest exit 1). The revised
implementation now resolves each row's case-insensitive block strings against its own declared
name and aliases before exporting `_claim` identifiers. This preserves the consumer's local
case-insensitive rule while allowing only the owner's actual short spellings to propagate.
Normalized-long block matching remains supported, as do same-alias ownership transfer and
ambiguous-alias suppression. Output matching still uses `_claim`.

Fresh verification on the current frozen revision:

- `uv run pytest tests/test_registry_merge.py tests/test_autolink.py -o addopts=`:
  **242 passed in 1.50 s**, exit 0 (46 registry-merge + 196 autolink cases).
- `uv run ruff check src/kb/registry_merge.py tests/test_registry_merge.py`: pass, exit 0.
- `git diff --check`: pass, exit 0.
- Merging the copied 20 real taxonomy shards again in the temporary root still changes exactly
  one concept/entity record compared with the actual generated taxonomy: Reactive Power's
  unintended `[VAR]` block disappears. Value at Risk retains `[VaR]`; `VAR and VaR.` yields
  `[[Reactive Power|VAR]] and VaR.` (one link), and merge errors remain empty.

Current frozen SHA-256 values supersede the earlier ones:

- `src/kb/registry_merge.py`:
  `7076245a5c94a9905d29b19b96d380926527dc0d9b26ac4504a1119e3597fb87`
- `tests/test_registry_merge.py`:
  `58d5f0594f7e5480561be19d2fdaa188b55cffc761601f844088f57da4d33229`

New raw evidence under the same temporary audit directory: `issue30-owner-local-red.log`,
`issue30-owner-local-green.log`, their exit records, and
`issue30-owner-local-real-shards-green.json`. The separate independent reviewer was notified
of the frozen revision; this receipt does not pre-claim that review's disposition. Actual registry
regeneration and broad fresh-environment validation remain root-owned; no actual registry merge,
commits or pushes have been performed by this task.
