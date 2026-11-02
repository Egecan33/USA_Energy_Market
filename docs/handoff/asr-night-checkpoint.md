# Final ASR snapshot and quota handoff

Captured at 2026-11-02 00:38:43 UTC, based on d94f9ad (main CI 41368139309 green).
The original ASR kept running. This isolated worktree received 32 complete kb transcript
outputs verbatim, selected from a complete manifest prefix. Later outputs remain in main.
Each copied byte hash and the prefix length/hash are in the adjacent JSON. No transcript
was edited, moved or deleted.

Snapshot status: 424 files present, 580 pending and one failure among 1,005 selected episodes.
The failure is a Politico 2026-02-11 download ReadTimeout. Estimated pending audio is 316.14
hours. File presence does not certify completeness or measure the old process's queue progress.
The watcher remains armed for that process identity under normal ASR locking; inspect the
fresh run's actual outcomes, including known failures attempted last.

Pipeline: 74 rendered, zero new stubs, 147 links in 36 notes, 7,070 notes / 46,318 search rows.
Required local checks pass: Ruff, 3,695 Python tests, 575 Node tests, 122 mined sources, lint
zero errors / 2,887 existing warnings. Full HTML is 5,806,497 bytes. Functional code was also
checked in a fresh environment and on main CI; this release adds frozen data and status.
The two post-cutoff files and later original outputs await the next snapshot.

Publishing adopts a proven descendant. A mixed index/ref update leaves live working files
intact; only nonlive generated/status paths are restored from the committed snapshot. The
live manifest is never checked out, truncated or stashed. Assertions preserve its entire
current prefix and all 32 transcript hashes. Existing memory context is retained separately.
The checked dashboard is copied verbatim for local use.

Stop model work after publication/status verification to leave at least 16% weekly reserve;
last measured usage is 80%. Local ASR continues without model quota. Resume through the
AGENTS.md handoff prompt and preserve every live output and lock.
