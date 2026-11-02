# Merchant mining and registry fix: clean-environment verification

Verified 2026-11-02 for the combined #29 mining/lesson and #30 registry batch. **All nine verification commands exited 0.** This receipt was written after verification and is documentation outside the tested functional snapshot. No source/content/test changes, commits, pushes or main mutations were made by this verification task.

## Isolation and single snapshot

- Source worktree: `/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market`.
- Clean clone: `/private/tmp/usa-merchant-clean-aeyl4gh2/repo`.
- Dedicated initially empty `UV_CACHE_DIR`: `/private/tmp/usa-merchant-clean-aeyl4gh2/uv-cache`.
- Logs: `/private/tmp/usa-merchant-clean-aeyl4gh2/logs/`.
- Runtime: CPython **3.12.11**, fresh `.venv`; no development-worktree environment was copied. Inherited `VIRTUAL_ENV` was removed from command environments. `PYTHONDONTWRITEBYTECODE=1` was set for checks.
- Base commit and source HEAD when captured: `22abe203f2159a1fa519cd957a79c5961a19bd86`.

Preparation used `git clone --no-local --no-checkout <source-worktree> <clean-clone>`, `git checkout --detach 22abe20`, then `uv sync --frozen --python 3.12.11`; each exited 0. A separate `uv run --no-project --python 3.12.11 --with playwright==1.64.1 python -c 'import playwright; print("Playwright import ready in isolated uv environment")'` also exited 0. These steps preceded copying pending changes.

The lead explicitly declared functional bytes frozen after the revised registry fix/review and render/stubs/link/search/stats pipeline. Exactly one binary diff against the base and one untracked-file copy were then taken. The snapshot contains **9,078 files**, including **125 untracked files**, generated notes and mined data. No second patch/copy was taken.

The first manifest comparison caught 148 filesystem permission differences: source files written as 0600 versus ordinary clone 0644. They had identical content. The comparison was corrected to Git executable-bit semantics; every content SHA and executable bit then matched. This was a manifest-harness issue, not a changed candidate or failing software check.

## Candidate fingerprints and exact command record

- Binary patch SHA-256: `d6b2a3fc0cd4cc2f9371366132c897dedd2947692c4c79f6d6d8e06f0d0c8749`.
- Canonical file-manifest SHA-256 **before** checks: `8f0f09f40cda48f684ae75d0488bfe1152fe3f090eca66724653100a5c973ba7`.
- Canonical file-manifest SHA-256 **after** checks: `8f0f09f40cda48f684ae75d0488bfe1152fe3f090eca66724653100a5c973ba7`.
- Complete snapshot record: `/private/tmp/usa-merchant-clean-aeyl4gh2/snapshot.json`; that JSON file's own SHA-256 is `61098255e8c2a2fcdcda5935df0156185b613e8542f95135352d4b312f3e6708`.
- Complete command/exit/time/log record: `/private/tmp/usa-merchant-clean-aeyl4gh2/results.json`; its SHA-256 is `46b5f4f98f11e73713be3db9f11f1526be398b7d8ac7b1ff77814f5c7ab31674`.

The candidate fingerprint hashes the canonical ordered per-file SHA/mode records, not a Git commit or the serialized snapshot JSON. Every recorded candidate file was unchanged by verification. A final comparison also found no recorded source-worktree file changed since capture, before this post-check receipt was written. Later documentation-only edits must be disclosed separately; this receipt does not certify unrecorded later functional changes.

Commands below ran in the clean clone with the dedicated cache. The exact argument arrays, including every expanded Node test filename, are in `results.json`.

| Check / command | Exit | Result |
|---|---:|---|
| `uv run --frozen ruff check .` | 0 | All checks passed |
| `uv run --frozen pytest` | 0 | **3,682 passed**, pytest reports 111.63 seconds |
| `node --test dashboard/tests/*.test.mjs` (sorted filenames expanded) | 0 | **575 passed**, 0 failed/skipped |
| `uv run --frozen kb mined validate --all` | 0 | **122 checked**, 0 failed/errors |
| `uv run --frozen kb lint run` | 0 | **7,038 notes**, 0 errors, **2,887 existing warnings** |
| `uv run --frozen kb dashboard build` | 0 | **5,806,477 bytes**, below 16,000,000-byte cap |
| `uv run --frozen python docs/handoff/english-lessons/check_installed.py` | 0 | Four paired lessons; **680 KaTeX expressions**; no loader/quiz warnings |
| `uv run --frozen python /private/tmp/usa-merchant-clean-aeyl4gh2/payload.py` | 0 | Full payload counts and budget assertions below |
| `uv run --no-project --python 3.12.11 --with playwright==1.64.1 python dashboard/tests/browser-english-lessons.py` | 0 | **3 actual offline Chrome cases**, unittest reports 25.528 seconds |

## Payload and browser evidence

Decoded the actual built `kb-data` envelope rather than relying on console build labels. It contains **6,539 evidence items**: the prior 6,524 plus all **15** `joskow2005merchant` findings. `shown` equals `totals`: 3,579 claims, 2,455 numbers and 505 predictions. No evidence was trimmed. There are **four English** and **71 Turkish** lesson variants; **67 English lessons remain**.

The installed-four checker verifies parsed math/source/quiz structure, frozen lesson hashes and the single approved nodal human-label exception. The offline Chrome suite checks 48 combinations across four lessons, three widths, two themes and two languages, plus quiz persistence through language switches/reload and explicit Turkish fallback for an untranslated lesson. It completed without page errors or unexpected horizontal overflow. The lead owns the separate SFT-refresh-specific browser check; no extra browser test was introduced by this task.

## Limits and handoff

These checks establish reproducibility and the tested candidate's behavior, not a new primary-source audit. The mining uses February 2003 NBER Working Paper 9534 despite its 2005 registry ID; historical/model/OCR limits remain in the extraction and lesson scope. The known catalog/bibliography mismatch is tracked separately in #31 and was not fixed through a source edit in this batch. Existing lint warnings remain reported rather than suppressed.

Raw logs and the full snapshot manifest remain in the isolated temporary verification directory. The lead owns final documentation reconciliation, CI, issue updates, commits and publishing. Latest live weekly usage observed before writing this receipt: **78%**, 2026-11-02 00:22:55 UTC, below the delegated 80% guard. No further batch was started.

## Released documentation reconciliation

The lead compared every frozen source-file SHA after final status updates. Only AGENTS.md
changed among recorded files; the delivery summary and this receipt are additional documentation.
Production code, tests, registry/mined data, generated notes and lesson bytes still match the
tested snapshot. The separate SFT browser check passes all 12 combinations with no errors.
