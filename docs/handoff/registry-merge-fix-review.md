# Independent review of registry no-autolink fix — issue #30

Reviewed 2026-11-02 against `22abe20` in the isolated worktree. Production SHA-256 `ed13e9b6e99a11ddc6925ff2d818d4d5d4bafe9202d91e1deeb146edbf2d904a`; tests SHA-256 `7c96b54ca9fc711cb305821b1a8735ee1a195f148e1dcae67c625bc7162f73af`.

**Verdict: one Important regression reproduced; not ready to integrate this frozen revision.** Root and implementer were notified before this receipt.

## Reproduced finding

**Important — an owner's explicit block is lost when the short spelling differs only in case.** `src/kb/registry_merge.py:589` and `:595` now use `_claim`, which preserves exact spelling for terms of five characters or fewer. The change prevents `VaR` on one entry from blocking `VAR` on a different entry, but also removes case-insensitive block matching within the owning entry.

Minimal source shard:

```yaml
concepts:
  - name: Basis
    no_autolink: [BASIS]
```

Actual independently reproduced results:

| Path | Merged `no_autolink` | `autolink_text("Basis", ..., "Other")` |
|---|---|---|
| Direct source concept, existing autolinker | Not merged | `("Basis", 0)` |
| Exact `22abe20` merge implementation | `[Basis]` | `("Basis", 0)` |
| Frozen proposed fix | `[]` | `("[[Basis]]", 1)` |

This is an existing documented/tested contract, not a hypothetical preference: `tests/test_autolink.py:87` specifically requires `Concept(name="Basis", no_autolink=["BASIS"])` to suppress `Basis`. `build_alias_index.allowed` casefolds an entry's local blocks. A merge must not silently remove that explicit suppression.

Reproduction used a temporary one-shard registry only. Loaded the exact baseline module from `git show 22abe20:src/kb/registry_merge.py` into memory for comparison; neither implementation's source was modified and no real registry merge occurred. The baseline and proposed merge received the same fixture.

Preserve owner-local case-insensitive suppression while keeping distinct short aliases on different owners separate. Add a merge-through regression for the fixture above alongside the new two-direction VAR/VaR tests. No particular implementation is prescribed by this review.

## Checks and positive observations

- Read the complete diff, surrounding grouping/alias ownership/block propagation code, downstream autolink matching/blocking logic, new tests and relevant existing alias/block tests.
- `uv run pytest tests/test_registry_merge.py -q`: **42 passed** on the frozen revision.
- Both new separate-owner VAR/VaR directions are covered by end-to-end `autolink_text` assertions. Exact same short-block propagation and normalized long-spelling propagation are also covered; existing ownership/claim, short-case distinction, collision and rerun tests pass.
- Production scope is exactly two `_key` → `_claim` substitutions. No alias grouping or first-owner assignment code changed. This review did not reproduce another issue in those paths and does not claim a broad registry audit.
- The implementer's copied-real-shard differential is supporting evidence reported by that task; this review did not rerun it. It does not cover the missing owner-local fixture above.

Only this receipt was written by the reviewer. No production/test edits, real registry merge, commits, pushes or subagents. Full fresh-environment gates remain with root after correction. Last supplied weekly usage was 76%; no new measurement is claimed.

## Revised frozen fix: disposition

**Current verdict: PASS for the revised fix. The Important finding above is ADDRESSED.** The earlier finding and hashes remain as the review history, not an objection to this revision.

Re-reviewed production SHA-256 `7076245a5c94a9905d29b19b96d380926527dc0d9b26ac4504a1119e3597fb87` and test SHA-256 `58d5f0594f7e5480561be19d2fdaa188b55cffc761601f844088f57da4d33229` on 2026-11-02.

The revised production change resolves each input row's case-insensitive blocks against that row's actual declared name/alias spellings before exporting `_claim` identifiers. Consequently, a block spelled `VAR` on the `VaR` owner exports the `VaR` claim, rather than suppressing another owner's distinct `VAR`. Canonical `Basis` with `BASIS` suppression resolves to `Basis` and remains blocked. Long normalized spellings still propagate through the existing long-term claim identity. First-owner alias assignment and grouping code are unchanged.

Four added regression cases directly cover the review finding and its boundaries: canonical Basis/BASIS; lowercase `var` blocking the owning `VAR` without blocking another owner's `VaR`; uppercase `VAR` blocking the owning `VaR` without blocking another owner's `VAR`; and both spellings declared on one owner. Existing new tests still cover both exact separate-owner blocking directions, the same short alias across duplicate entries, and long normalized spelling propagation.

Fresh independent execution: `uv run pytest tests/test_registry_merge.py tests/test_autolink.py -q` completed successfully with **242 passing cases** (46 registry merge, 196 autolink). Reviewed the full production delta and the added regression tests; no further important bug was reproduced in the bounded alias/block scope. This does not claim a broad review of library merge, taxonomy generation or every possible spelling policy.

Root received the ready-to-integrate verdict before completion. The implementer's updated copied-shard differential remains separately documented; no real registry was regenerated by this reviewer. Only this receipt was updated; no code/test edits, commits or pushes. Last supplied weekly usage remains 76%; no fresh measurement is claimed.
