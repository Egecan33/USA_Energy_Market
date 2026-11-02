# Document bibliography repair: clean-environment verification

Verified 2026-11-02 for bounded #31 on `fix/document-bibliography`. **All ten verification commands exited 0.** This receipt was written after verification, outside the tested functional snapshot. This task made no source/code/content/test changes, commits or pushes.

## Isolation and frozen candidate

- Source: `/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market`.
- Disposable clone: `/private/tmp/document-metadata-clean-7ddfj0k4/repo`.
- Base and captured source HEAD: `6e2adf7287475899b5aeaea5790e9cd57b21d519`.
- Fresh `.venv`, CPython **3.12.11**, dedicated initially empty `UV_CACHE_DIR=/tmp/document-metadata-clean-7ddfj0k4/uv-cache`.
- Preparation: `git clone --no-hardlinks`, detached checkout of the exact base, then `uv sync --frozen --python /opt/homebrew/bin/python3.12`; all exited 0. No development environment was copied. `VIRTUAL_ENV` was removed for every environment/check command; checks also set `PYTHONDONTWRITEBYTECODE=1`.
- Playwright **1.64.1** was separately prepared with `uv run --no-project --python /opt/homebrew/bin/python3.12 --with playwright==1.64.1`; actual installed Chrome was used offline.

After the lead declared functional bytes frozen following independent review, targeted catalogue repair and render/stubs/link/search/stats, exactly **one binary patch** and **one untracked-file copy** captured **9,085 nonignored files**, including **five untracked files**. Every content SHA-256 and Git-style executable bit matched source before/after capture and the clone. No second snapshot was taken.

- Capture timestamp: **2026-11-02 00:32:44 UTC**.
- Binary patch SHA-256: `0828c906e3902e6d8c48f9556dec062a1768bb8437b01b9d9eabf14ae54ba692`.
- Canonical file-manifest fingerprint before checks: `4ac5c4f65d9e0e473f55db89450b0ec51b481d2178f3ad80eb19f1adef83fe7b`.
- Clone fingerprint after checks: **identical**; zero recorded files changed.
- Source fingerprint after checks and before this receipt: **identical**; zero recorded files changed.
- Full snapshot `/tmp/document-metadata-clean-7ddfj0k4/snapshot.json`, SHA-256 `f46f6cb06034da8be08aeee8ee0484b55a251ab40c7679d9699bb6e181a5a371`.
- Exact argument arrays, exits, elapsed times and log paths: `/tmp/document-metadata-clean-7ddfj0k4/all-results.json`, SHA-256 `94d8e3ce7f8080b31a63b0351905f0efa187a806269fd80d5e6dfc23e3471f2a`.

The manifest fingerprint hashes canonical ordered per-file content/executable-bit records. It is not a Git commit or the serialized snapshot JSON hash. Ignored build output is checked separately below. Later status-only documentation changes require separate disclosure; later functional changes require new verification.

## Checks

All commands ran in the disposable clone with the dedicated cache. The full Node filenames and browser interpreter arguments are recorded in `all-results.json`.

| Check | Exit | Result |
|---|---:|---|
| `uv run --frozen ruff check .` | 0 | All checks passed |
| `uv run --frozen pytest` | 0 | **3,695 passed**, pytest reports 127.24 seconds |
| `node --test dashboard/tests/*.test.mjs` | 0 | **575 passed**, zero failed/skipped |
| `uv run --frozen kb mined validate --all` | 0 | **122 checked**, zero failed/errors |
| `uv run --frozen kb lint run` | 0 | **7,038 notes**, zero errors, **2,887 existing warnings** |
| `uv run --frozen kb dashboard build` | 0 | **5,806,477 bytes**, below 16,000,000-byte cap |
| `uv run --frozen python docs/handoff/english-lessons/check_installed.py` | 0 | Four paired lessons; **680 KaTeX expressions**; no loader/quiz warnings |
| `uv run --frozen python /tmp/document-metadata-clean-7ddfj0k4/payload.py` | 0 | Full actual payload and merchant citation assertions pass |
| Isolated Playwright run of `dashboard/tests/browser-english-lessons.py` | 0 | **Three actual offline Chrome cases**, unittest reports 29.183 seconds |
| Isolated Playwright run of `/tmp/document-metadata-clean-7ddfj0k4/source-card.py` | 0 | **Eight source-card combinations**, no page errors/overflow |

Logs remain under `/tmp/document-metadata-clean-7ddfj0k4/logs/`. Required checks completed without a retry or candidate change.

## Bibliography and preservation

Independent raw-line comparison against the base catalogue confirms only `joskow2005merchant` changed: **title, authors and year**. All **1,094 unselected catalogue rows remain byte-identical**, with the same ID set. The corrected row and generated source note show `Merchant Transmission Investment`, **Paul Joskow / Jean Tirole**, **2005**, *Journal of Industrial Economics*, DOI `10.1111/j.0022-1821.2005.00253.x`. Stable generated-note path/title remain unchanged.

The generated note and actual dashboard payload retain the explicit statement that extraction covers **February 2003 NBER Working Paper 9534, not the final 2005 article**. The generated note remains `status: draft`. This repairs publication identity without treating the supplied working paper as the final article.

These clone files match the lead's pre-repair preservation hashes exactly:

| File | SHA-256 |
|---|---|
| `data/text/papers/joskow2005merchant.md` | `dde6a58429d6ef90281562cd306dafb13cafabf682ea7b2aafa3f0d140055524` |
| `data/mined/papers/joskow2005merchant.json` | `79985d06b4d001caaf5f9f58b2b6eb60f077e01ef924647e4e5d1ae43c59a3f7` |
| `data/manifests/papers.jsonl` | `c6c3010b394fb4562538dbe05b29e7011d52a97493f1b65d2a25f20e642a384a` |

Replay result: `/tmp/document-metadata-clean-7ddfj0k4/preservation-check.json`, SHA-256 `781d6a6900ff78bdf4086d4a380459112080eace51924fd8c729feca7dec0432`; permanent lead record: [document-metadata-preservation.json](document-metadata-preservation.json).

## Dashboard evidence and browser review

Decoded the actual built `kb-data` transport. It contains **6,539 evidence records**, including all **15 merchant findings**; `shown` equals `totals`: **3,579 claims, 2,455 numbers, 505 predictions**. No evidence was trimmed. Lesson variants remain **four English / 71 Turkish**.

Source and clean-clone built HTML are byte-identical: **5,806,477 bytes**, SHA-256 `b9d64b74e9b09f3016ffc71419f9bf96b79f83e0bbc88ac2ac621b3819a2c5e8`.

The installed-English checker verifies frozen lesson hashes, parsed math/source/quiz structure and the approved nodal label exception. The existing offline Chrome suite covers 48 lesson/width/theme/language combinations, saved quizzes across language/reload and Turkish fallback. The added disposable source-card check covers **360/1440 px × light/dark × English/Turkish UI**, checks the corrected authors/year/venue, working-paper caveat, exact DOI link, English default, and absence of page errors/horizontal overflow. Desktop and mobile viewport captures were visually inspected; citation and caveat are readable. Captures and temporary check scripts remain in the isolated directory.

These checks establish the frozen repair's behavior and reproducibility. They do not add a final-article content audit or resolve unrelated historical source limitations. Latest live weekly usage supplied by the lead: **79% at 2026-11-02 00:34:08 UTC**, below the delegated 80% guard. No new task or batch was started.

## Released status documentation

The lead compared all recorded hashes after final updates. Only AGENTS.md, GitHub tracking and
the publication plan changed among frozen files. This receipt and the delivery summary are
additional documentation. Code, tests, registry/catalogue/mining data, source notes and lesson
bytes still match the tested snapshot; no later functional delta was introduced.
