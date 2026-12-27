# usgrid snapshots: keep the versions publishers throw away

Status: 2026-12-28. Code: `src/usgrid/snapshot.py`. Roadmap: phase 2 of `docs/usgrid.md`, issue #33.

Some feeds lose their earlier versions: MISO deletes preliminary prices when the final file
appears, and ISO-NE overwrites its load forecast. A version that was not saved in time cannot be
fetched later. `usgrid snapshot run` saves them as dated vintages in the ledger under
`data/cache/usgrid/`. That folder is git-ignored, so back it up: it cannot be downloaded again.

```bash
uv run usgrid snapshot list                  # what is stored and why
uv run usgrid snapshot run                   # fetch everything in the plan
uv run usgrid snapshot run --only isone-load-forecast
uv run usgrid snapshot compare               # MISO preliminary against final, per day
```

A run ends with one row per feed and market day:

| Status | Meaning |
|---|---|
| `ok` | A new vintage was stored |
| `skipped` | Nothing to store: same content as the last vintage, not published yet, or already replaced by the final |
| `failed` | The version should have been there and was not stored |

The exit code is 1 if any row failed. A failed or hung feed (180 seconds) does not stop the
others. Running again is safe: unchanged content is not stored twice.

## What is stored

"Checked" means requested from the operator's own site on 2026-12-27.

| Key | Market days | Does the publisher lose versions? |
|---|---|---|
| `miso-rt-lmp-hourly-prelim` | last 5 | **Yes, deleted.** Checked: preliminary files existed for 23 to 26 December only, finals up to the 22nd, and no day had both |
| `miso-rt-lmp-hourly-final` | days with a stored preliminary and no final | No. It is the other half of the pair |
| `isone-load-forecast` | today, tomorrow | **Yes, overwritten.** Checked: each hour carries one creation time, the latest |
| `eia-daily-spots-futures` | current page | **Yes, overwritten.** The page shows the latest close only |
| `isone-rt-lmp-hourly` | last 3 | Not known to. Rewritten during the operating day; the file for 2025-06-01 still answers |
| `miso-wind-forecast` | last 3 | Not known to. The file for 2025-06-01 still answers |

The last two are cheap guards against a later change. MISO's solar and load forecast files and
ISO-NE's wind and solar forecasts have no catalog key; their dated files were also still up
(MISO back to 2025-06-01, ISO-NE to 2026-06-01).

Left out:

- `miso-rt-lmp-5min`: MISO serves at most yesterday, so this one does lose its preliminary
  version. One day is more than 34 MB of JSON and did not finish in 50 seconds from the test
  machine.
- `eia-930-grid-monitor`: each call downloads the full history of every area.
- `pjm-load-forecast`: PJM issues no keys to non-members (`docs/usgrid.md`).

## Run it daily

Nothing is scheduled by default. MISO posts the previous day's file at about 11:20 UTC, and the
ISO-NE forecast was seen updated at 15:18 and 16:12 Eastern, so run at 13:00 and 22:00 UTC. A
missed day is recovered for MISO while the preliminary file is still up (four days when checked).
A missed ISO-NE forecast is lost.

Run it once by hand first. That creates the folder the log is written to.

**Windows.** In PowerShell, with your own path. The times are local; these are for UTC+3:

```powershell
$action = New-ScheduledTaskAction -Execute "cmd.exe" -Argument '/c uv run --extra usgrid usgrid snapshot run >> data\cache\usgrid\snapshot.log 2>&1' -WorkingDirectory "C:\path\to\USA_Energy_Market"
$triggers = (New-ScheduledTaskTrigger -Daily -At 16:00), (New-ScheduledTaskTrigger -Daily -At 01:00)
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 1)
Register-ScheduledTask -TaskName "usgrid snapshot" -Action $action -Trigger $triggers -Settings $settings
```

`-StartWhenAvailable` runs a missed start when the machine wakes. The task runs only while you are
logged in. Check it with `Get-ScheduledTaskInfo -TaskName "usgrid snapshot"`, where
`LastTaskResult` 1 means a feed failed, and remove it with
`Unregister-ScheduledTask -TaskName "usgrid snapshot"`.

**Linux or macOS.** Add with `crontab -e`, on a machine whose clock is UTC:

```cron
0 13,22 * * * cd /path/to/USA_Energy_Market && uv run --extra usgrid usgrid snapshot run >> data/cache/usgrid/snapshot.log 2>&1
```

If `uv` is not found, use its full path.

## Preliminary against final

`usgrid snapshot compare` matches the two versions on interval and node, and reports how many
prices moved by more than half a cent and by how much. "Unpaired" counts prices found in one
version only. MISO publishes finals by the fifth business day, so a week of pairs takes about two
weeks of daily runs.

ISO-NE serves both files for old days, so it could be compared at once, outside usgrid because
gridstatus reads only the preliminary file. Over 12 days (2026-10-15, 12-11, 12-12 and 12-15 to
12-23) the values matched, apart from 2 prices on 11 December that moved by at most $0.15. The
difference was missing data: on 4 of the 12 days the preliminary file lacked one hour at all
1,207 locations.

## EIA key

`eia-henry-hub` and `eia-930-grid-monitor` need `EIA_API_KEY`. Register for one at
<https://www.eia.gov/opendata/register.php>, then set the variable or put this line in `.env` in
the repo folder, which is git-ignored:

```
EIA_API_KEY=your-key
```

The environment wins over the file. Only the variables a dataset asks for are read from it. Without
the key the call stops before any request and names the variable. The snapshot plan itself needs no
key.
