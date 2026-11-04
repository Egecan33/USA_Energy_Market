# Bounded ASR failure triage

Observed 2026-11-02 06:23:58 UTC in the original checkout. Read-only inspection; no network requests, downloads, process actions, lock changes, repository edits, commits or pushes. Only this temporary receipt was written. Latest locally observed quota record: 80% weekly used at 06:23:41.999 UTC; worker guard 81% was not reached.

`queue_status(get_paths())`: selected 1,005; 737 transcript files present; 264 pending; four failed. Presence does not certify content completeness. Watcher state is `running_refreshed_queue`, entered at 03:42:46.879 UTC. Lock file names PID 40682; the inflight marker named `epri-current-2025-10-22-62-whats-next-for-advanced-reactors`. I did not independently validate the process identity; lead owns that check.

| Selected failed ID | Latest manifest failure UTC | Error / classification | Retried in refreshed run? |
| --- | --- | --- | --- |
| `politico-energy-2026-02-11-trump-to-tech-companies-your-data` | 00:21:13 | `download: ReadTimeout: The read operation timed out`; potentially transient read/network stall | No: single manifest attempt predates refreshed run. Scheduled last by startup failure ordering, assuming run reaches its tail. |
| `transmission-modo-2026-03-03-is-geothermal-the-next-evolution-in-2` | 05:45:30 | `download: ValueError: audio exceeds 1000000000 bytes`; enforced size cap on catalogued MP4 delivery | One attempt during refreshed run; no second attempt within that run. |
| `transmission-modo-2025-11-11-whats-driving-americas-uneven-battery-energy` | 06:02:04 | `download: ReadTimeout: The read operation timed out`; potentially transient read/network stall on MP4 delivery | One attempt during refreshed run; no second attempt within that run. |
| `transmission-modo-2025-11-06-building-britains-biggest-battery-energy-storage` | 06:04:08 | `download: ReadTimeout: The read operation timed out`; potentially transient read/network stall on MP4 delivery | One attempt during refreshed run; no second attempt within that run. |

All four have exactly one manifest entry as of inspection; none has a transcript at its actual show-qualified path. None records decode/engine/crash failure, access denial or paywall. Timeout transience and remote resource size are not established without a network retry. The size-cap event itself is conclusive: streamed response bytes crossed 1 GB. Raising or disabling that cap is unwarranted.

The three Transmission failures have same-title/date catalogued MP3 counterparts already completed with transcript files:

- Geothermal ID without `-2`: done 05:45:30, 2,590.56 audio seconds.
- Uneven-battery ID with `-2`: done 06:03:13, 2,767.04 audio seconds.
- Britain-battery ID with `-2`: done 06:04:56, 1,916.40 audio seconds.

This is catalogue/transcript-file evidence of duplicate delivery variants, not a source-content equivalence audit; do not silently rename/copy one transcript over the failed ID.

## Safe post-run behavior

Let the current queue finish. Confirm watcher exit/state and actual process identities before launching anything; never remove a live lock or run a second overlapping queue. Re-read status/manifest, because Politico should receive its retry at the current run's tail and additional outcomes may arrive.

`run_queue` takes a startup snapshot, sorts pre-existing failures last, and makes one attempt per unfinished selected episode. Newly failed episodes are not reinserted. Existing transcript files are skipped. Only episodes with two recorded engine-crash events are skipped as repeat killers; none of these four meets that condition. Streaming HTTP is explicitly not retried; its normal read-gap timeout is 30 seconds. Failure cleanup removes audio/part files, so a later attempt downloads afresh.

One ordinary post-run `caffeinate -i uv run kb asr run --prefetch 1` is lock-protected and makes at most one further queue attempt per remaining eligible episode; it retains the existing 1 GB / 30-minute safeguards and skips completed transcripts. It will also reattempt the known oversized MP4 if that remains selected, so it is not a timeout-only pass. Avoid repeated unbounded automatic restarts. To avoid its redundant download, the lead can choose a narrowly filtered run of remaining transient IDs through the existing queue API; the CLI has show filters but no episode-ID filter. Do not edit the generated catalogue or manifest merely to hide a failure.

Sources inspected: `AGENTS.md`; `data/manifests/asr.jsonl`; `data/catalog/selection.jsonl`; catalog episode rows for Politico/Transmission; `data/cache/asr-continuation/{state.json,watch.log,refreshed-asr.log}`; actual transcript existence via `has_transcript`; narrow retry/download paths in `src/kb/asr.py`, `src/kb/commands/asr.py`, `src/kb/http.py` and `src/kb/transcripts/store.py`. No subsystem-wide audit, content validation or corrective change was performed.

## Outcome, 2026-11-04

A filtered retry of the 27 transient failures was stopped after two episodes once the selection
fix for #32 was ready. After `kb select run`, one ordinary `kb asr run --prefetch 1` completed
the selection: 1,012 done, 0 pending, 0 failed. The two size-cap failures were video editions
with audio twins, and the selection no longer includes them. No limit was raised, and no
transcript was copied between IDs.
