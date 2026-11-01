# Clean environment verification

Final reviewed candidate passes all required checks in the fresh CPython 3.12.11 environment.

## Candidate and isolation

- Exact committed base: `77a7b6a8ca44e576dc9a4155227e92e34b00b2af`.
- Full frozen patch: 1,032,043 bytes. All 73 manifest SHA-256 hashes matched before checks and again after all checks.
- New local clone: `/var/folders/qv/512m6v5s1dq3mzkd2tg7gmr80000gn/T/energy-language-clean312-botuf6kh/repo`. Created with `git clone --no-hardlinks`, then checked out the exact base.
- The initial patch was reversed using its preserved copy, and the final full patch applied cleanly.
- No inherited `.venv` or cache directories. `uv sync --locked --python 3.12` created a fresh environment with a dedicated fresh `UV_CACHE_DIR`; no `--active` flag.
- Python: Python 3.12.11. Node: v22.22.3.

## Required checks

| Command | Exit | Result |
|---|---:|---|
| `uv sync --locked --python 3.12` | 0 | 52 packages installed |
| `uv run ruff check .` | 0 | All checks passed |
| `uv run pytest` | 0 | 3,667 passed |
| `node --test dashboard/tests/*.test.mjs` | 0 | 571 passed; 0 failed/skipped/cancelled |
| `uv run kb mined validate --all` | 0 | 121 checked; 0 failed; 0 errors |
| `uv run kb lint run` | 0 | 6,918 notes; 0 errors; 2,887 warnings |
| `uv run kb dashboard build` | 0 | 5,713,806-byte dashboard HTML |

## Built data contract

- Dashboard HTML: **5,713,806 bytes**, below the 16,000,000-byte budget.
- SHA-256: `83b298430e99dd5dcb2049b3112d35368fb8b6d902083aa0b05c5856e66eebe1`.
- Decoded the actual embedded `deflate-base64` data envelope: 71 lessons and all 6,524 evidence entries retained.
- Evidence shown equals total: 3,564 claims, 2,455 numbers, 505 predictions. No evidence was truncated.
- Full command logs, exact initial/final frozen patches and manifests, status JSON, and decoded build-contract summary: `/var/folders/qv/512m6v5s1dq3mzkd2tg7gmr80000gn/T/energy-language-clean312-botuf6kh/logs`.

The production code was unchanged throughout verification. No source checkout production files, commits, pushes, or unrelated fixes were made by this verifier. Only this report was written in the plan workspace.

## Released browser assertion adjustment

After the required checks finished, the lead changed only `dashboard/tests/browser-language-integration.py`: its focus assertion now uses Playwright's retrying `expect(locator).to_be_focused()`. The released manifest still has 73 entries; comparing the old and released manifests confirmed this is the only changed file. Its released SHA-256 is `f650cd36eb90411acbad4ba4ca425f8455c4a54379503954dc909743ea627607`.

Synced only that file into the owned clone and verified all 73 released hashes match. Ran the actual browser integration gate using a fresh isolated Playwright install and CPython 3.12:

`uv run --no-project --python 3.12 --with playwright==1.64.1 python dashboard/tests/browser-language-integration.py`

Exit status **0**: **9 browser tests passed**, including embedded calculator language, blank-draft/reset behavior, chart focus and disclosure through language/resize updates, and map state/resource preservation. Each case asserts no page errors. Full log: `/var/folders/qv/512m6v5s1dq3mzkd2tg7gmr80000gn/T/energy-language-clean312-botuf6kh/logs/browser-integration.log`.

Production code and dashboard bytes are unchanged from the required checks. Final built HTML remains 5,713,806 bytes with SHA-256 `83b298430e99dd5dcb2049b3112d35368fb8b6d902083aa0b05c5856e66eebe1`. No full gate repeat was needed for the manual browser assertion helper.

## Supplementary initial candidate

- Exact committed base: `77a7b6a8ca44e576dc9a4155227e92e34b00b2af`.
- New local clone used `git clone --no-hardlinks`; the frozen patch applied cleanly and all 70 manifest hashes matched before checks.
- No inherited `.venv` or cache directories. `uv sync --locked` created a new environment using a dedicated new `UV_CACHE_DIR`.
- Interpreter: CPython 3.15.0; Node v22.22.3. This is supplementary evidence; final verification will explicitly match CI's CPython 3.12.
- All command exit statuses: 0 (dependency sync, Ruff, full pytest, all dashboard Node tests, all mined gates, vault lint, real dashboard build).
- Python: 3,667 passed. Node: 568 passed, no failures/skips/cancellations.
- Mined gate: 121 checked, 0 failed, 0 errors.
- Vault lint: 6,918 notes, 0 errors, 2,887 warnings.
- Dashboard HTML: 5,712,110 bytes; 71 lessons. Decoded embedded data retains all 6,524 evidence entries: 3,564 claims, 2,455 numbers, 505 predictions. `shown` equals `totals` for every kind.
- Build SHA-256: `25c170a27c6b6cf2fd7fb29e2845999abf0ca144835c8340f490617fee77bc98`.
- Full logs and machine-readable status/build records: `/var/folders/qv/512m6v5s1dq3mzkd2tg7gmr80000gn/T/energy-language-clean-fdmvfupp/logs`.

The supplementary run predates the final review's embedded-calculator language finding, so it does not establish that the reviewed fix passes.
