# ASR, corrections and recorrect review

2026-11-04. Read-only adversarial review of the remaining #4 scope: correction rules on each
acquisition tier, ASR shards, locks and manifests, and transcript recorrection. Replays used
temporary `Paths` roots or read real data in memory. No pipeline command wrote to `data/`.

## Fixed, with regressions

1. **Fetch could overwrite a transcript written after planning.** `plan_fetch` checks
   `has_transcript` once. `_save` then overwrote whatever was there, although ASR runs beside
   fetch. Fetch now saves with `save_new_transcript` (create-only, as ASR does). An existing
   file is kept and logged `skipped: a transcript arrived first`.
   Test: `tests/test_transcripts.py::test_a_transcript_written_after_planning_is_kept`.
2. **A torn last manifest line swallowed the next record.** `append_jsonl` appended straight
   after a line a killed writer left without a newline. Both lines then parsed as one bad line.
   It now starts a fresh line first. The live `data/manifests/asr.jsonl` was intact.
   Tests: `tests/test_asr.py::test_an_append_after_a_torn_last_line_starts_on_its_own_line`
   and its empty-file companion.

## Known limits, tracked separately

3. **A reused live PID in a stale `asr.lock` blocks every claim.** It also prevents crash
   recovery of the in-flight marker. Trigger: kill -9 or power loss, then a reboot that reuses
   the PID. Recovery is deleting the lock by hand after confirming no `kb asr` process runs.
   The ordinary dead-PID case is reclaimed correctly.
4. **Shard ownership depends on selection position.** Shards started on either side of a
   `kb select run` can own the same episodes, and `clashes_with` only compares N. Create-only
   writes prevent a double transcript; the cost is duplicate work and possibly a spurious
   failure. Do not change the selection while shards run.

## Checked and clean

- Corrections are idempotent. Over 1,473 stored transcripts and the 291 current rules, two
  passes give the same segments as one. The 582 transcripts carrying the current fingerprint
  change by zero segments.
- Recorrect protects mined sources. Replaying current corrections would change 135 segments in
  46 mined episodes and break one quote (`catalyst-2026-10-29-the-new-landscape-for-gas-turbines`
  claim 1). `recorrect.py` skips any episode with an extraction, so keep "stop mining before
  recorrect".
- The quote gate reads the stored corrected text, so word-count-changing corrections cannot
  misalign quotes against their own transcript. Corrections apply per segment, so 68 multi-word
  matches split across segments stay uncorrected. That is a missed fix, not an inconsistency.
- `_latest_outcomes` is last-record-wins and is used only for retry order and status. The live
  manifest's only multi-record pattern is failed→done.
- Same-shard claims serialize on the directory flock. Part files match by exact suffix. A crash
  is recorded once. Downloads rename atomically and transcript writes are create-only.
