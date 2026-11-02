# Local ASR continuation watcher review

Reviewed 2026-11-02 around 00:00 UTC, read-only in the original main checkout.

**Verdict: no blocking issue found for letting the existing watcher wait and then attempt one normal refreshed-queue ASR invocation.** This is a bounded inspection of process gating, locking and invocation scope, not a guarantee that the whole selection will finish successfully.

## Observed state

- `ps` confirms watcher PID 30073, start `Mon Nov 2 02:57:07 2026`, executing this watch.py. Its working directory is the original repository; `lsof` shows its open descriptor for `asr-continuation/watch.lock`.
- Original ASR PID 72679 is still alive, start `Sun Nov 1 23:25:12 2026`, executing the original checkout's `kb asr run`. Its start string matches the watcher's expected identity after whitespace normalization.
- `state.json` and watch.log report `waiting_for_original`, with matching watcher and target identities. The authoritative `data/cache/asr.lock` contains 72679. No refreshed-asr.log was present when inspected. State timestamps are transition timestamps, not a heartbeat; the live `ps` check establishes current waiting state.

## Safeguards checked

- watch.py:18-24 checks PID plus normalized `ps lstart`. The loop at 43-44 continues while the original identity exists, polling every 30 seconds. A missing PID or a reused PID with a different start time ends the wait. A nonstandard `ps` failure raises instead of starting ASR.
- watch.py:36-41 acquires a separate exclusive nonblocking flock. An overlapping watcher exits before writing state or running ASR. The descriptor remains in the enclosing context through both child commands. The watcher never deletes or force-reclaims `asr.lock`.
- The continuation is exactly `/usr/bin/caffeinate -i /opt/homebrew/bin/uv run kb asr run`, with cwd fixed to the original main checkout and inherited `VIRTUAL_ENV` removed. Both executable paths exist. The watcher's own interpreter comes from another environment, but the script uses only standard-library modules and the child clears that environment hint.
- `src/kb/commands/asr.py:58` obtains the current selection through `load_queue` on the new invocation. It passes the whole-queue shard to `run_queue`; this does not reuse the original process's in-memory queue.
- `src/kb/asr.py:369-397` serializes ASR lock discovery/claim/cleanup with a directory flock. A live overlapping whole-queue or shard owner raises `AsrLocked`; the CLI returns 1. Normal ASR reclaims dead-run artifacts itself. A conflicting ASR started by someone else after the watched process exits therefore causes this one-shot attempt to fail safely rather than overlap processing. Its PID-only authoritative lock can conservatively refuse a reused live PID; that also fails closed.
- The only follow-up command is `kb asr status`. There is no recorrect, mining, render or registry/selection command in the watcher. Intended ASR processing still writes its normal new transcripts, manifest and cache; it is not a bulk recorrection of existing transcripts.

## Limits

The watcher launches once per watcher process, then logs return codes and a selection-wide status. It does not retry a lock refusal, child crash, unavailable engine or network failure. Its separate flock prevents concurrent watchers, but is not a persistent “never run again” sentinel if the script is manually restarted after completion.

Normal skip guards remain: `_unfinished` skips existing transcripts and sources with two recorded crashes; `_attempt` rechecks arriving transcripts, and the final write avoids replacing one. Failed sources are attempted last. These safeguards preserve existing work, but skipped repeat-crash sources may remain without transcripts. The CLI can exit 0 while reporting per-episode failures, so `phase: finished` or returncode 0 alone must not be described as all-queue success. Inspect refreshed-asr.log's done/failed/skipped summary and final status; `audio_h` in the final status is pending estimated audio.

No process was started, stopped or signalled as an ASR/watcher action; no locks were acquired for a contention test, deleted or modified. No repository/state file was written and no commit/push occurred. This receipt is the only file written. No broad tests were run. Last supplied weekly usage was 73%; no fresh usage measurement is claimed.
