# Columbia Energy Exchange timestamp audit

As of 2026-11-02. This investigation concerns publisher transcript timing, not the accuracy of
the interviews' claims. No parser or stored transcript was changed during the investigation.

## Finding

Three independently fetched publisher files contain placeholder-like timing: each paragraph
occupies a one-second cue, although it contains much more speech than one second can hold.
The current parser preserves the times supplied by these files. The earlier diagnosis that
the parser stored numeric cue identifiers as seconds was not reproduced.

Re-fetching the same publisher files cannot recover real audio positions. Do not interpolate
positions and present them as publisher timestamps.

## Independently verified publisher files

These public files were fetched on 2026-11-02. The source URLs and episode IDs are the durable
references; the temporary downloads below are only working copies.

| Episode ID | Publisher file | Observed timing |
|---|---|---|
| `columbia-energy-exchange-2026-10-20-doe-s-julie-kozeracki-on-the` | [Julie Kozeracki VTT](https://static.libsyn.com/p/assets/8/d/1/8/8d18f491237113865f2e77a3093c12a1/2026-10-20_CEE_Julie_Kozeracki_transcription.vtt) | 8,739 parsed words; last cue ends at 152 seconds. The file starts with a speaker-only cue at 0–1 seconds, then a long spoken paragraph at 1–2 seconds. |
| `columbia-energy-exchange-2026-06-23-michael-cembalest-does-the-math-on` | [Michael Cembalest VTT](https://static.libsyn.com/p/assets/8/4/f/5/84f56371013877e8d959afa2a1bf1c87/2026-06-23_CEE_Michael_Cembalest_transcript.vtt) | 127 parsed segments; last cue ends at 195 seconds. The opening speaker label and spoken paragraph occupy consecutive one-second cues. |
| `columbia-energy-exchange-2025-07-15-climate-shocks-are-redefining-energy-security` | [Kate Guy SRT](https://static.libsyn.com/p/assets/0/a/7/d/0a7dc0c3ce4157a9d959afa2a1bf1c87/Copy_of_2025-07-15_Kate_Guy_transcript.srt.srt) | 54 parsed segments; last cue ends at 54 seconds. Cue 1 is a title at 0–1 seconds; cue 2 is a long spoken paragraph at 1–2 seconds. Numeric cue IDs are present and correctly skipped. |

For Kozeracki, the complete array of parsed `(start, end)` pairs equals the stored transcript's
array. Thus the short timeline is present before storage; it was not introduced by the current
parser. The VTT has no numeric cue-ID lines that could explain the alleged identifier mix-up.

Temporary copies used:

```text
/private/tmp/columbia-kozeracki-original.vtt
/private/tmp/columbia-cembalest-original.txt
/private/tmp/columbia-kate-guy-original.txt
```

As a comparison, the [Daniel Palken VTT](https://static.libsyn.com/p/assets/6/c/9/e/6c9ee4afe664866fa04421dee9605cbd/2026-10-13_CEE_Daniel_Palken_transcript.vtt)
was also fetched. Its 85 parsed segments end at 3,793 seconds and include minute-scale cue
ranges and embedded speaker timestamps. This comparison does not certify every time in that
file, but shows why a show-wide assumption that all Columbia files have placeholder timing
would be unsafe.

## Candidate inventory

A read-only scan of `data/transcripts/columbia-energy-exchange/*.json` found 32 stored
transcripts. Of those, 27 have a maximum stored end/start value below 300 seconds. This is a
screening criterion, not proof that all 27 have the same defect. Only the three files above
were independently verified to contain the placeholder-like source timing.

The 27 candidates, as of this audit:

```text
columbia-energy-exchange-2025-07-15-climate-shocks-are-redefining-energy-security
columbia-energy-exchange-2025-09-02-what-s-shaping-gop-energy-policy
columbia-energy-exchange-2025-09-16-is-gold-standard-for-energy-data
columbia-energy-exchange-2025-09-23-us-energy-policy-in-a-partisan
columbia-energy-exchange-2025-09-30-is-permitting-reform-about-to-break
columbia-energy-exchange-2025-10-21-the-return-of-the-energy-weapon
columbia-energy-exchange-2025-10-28-unpacking-recent-sanctions-on-russian-oil
columbia-energy-exchange-2025-11-18-world-energy-outlook-2025-navigating-divergent
columbia-energy-exchange-2025-11-25-in-a-charged-environment-ferc-faces
columbia-energy-exchange-2025-12-30-editor-s-pick-sean-casten-on
columbia-energy-exchange-2026-01-20-reporters-roundtable-what-s-driving-us
columbia-energy-exchange-2026-02-17-alex-fitzsimmons-on-the-doe-s
columbia-energy-exchange-2026-03-27-javier-blas-on-ceraweek-and-the
columbia-energy-exchange-2026-04-07-dan-steingart-on-battery-innovation-and
columbia-energy-exchange-2026-05-19-speed-to-power-christian-bruch-on
columbia-energy-exchange-2026-06-23-michael-cembalest-does-the-math-on
columbia-energy-exchange-2026-06-30-doug-arent-and-robin-millican-on
columbia-energy-exchange-2026-07-07-alice-yake-on-planning-for-a
columbia-energy-exchange-2026-07-28-senator-alan-armstrong-on-building-american
columbia-energy-exchange-2026-08-04-javier-blas-on-lessons-from-closing
columbia-energy-exchange-2026-08-11-luisa-palacios-on-rebuilding-venezuela-s
columbia-energy-exchange-2026-09-01-doe-s-audrey-robertson-on-growing
columbia-energy-exchange-2026-09-08-luisa-palacios-and-bob-mcnally-on
columbia-energy-exchange-2026-09-25-iran-conflict-brief-jan-stuart-on
columbia-energy-exchange-2026-09-29-global-gas-markets-on-edge-as
columbia-energy-exchange-2026-10-20-doe-s-julie-kozeracki-on-the
columbia-energy-exchange-2026-10-27-senate-permitting-reform-bill-if-it
```

Eleven candidates already have matching JSON extractions in `data/mined/episodes/`:

```text
columbia-energy-exchange-2026-06-23-michael-cembalest-does-the-math-on
columbia-energy-exchange-2026-06-30-doug-arent-and-robin-millican-on
columbia-energy-exchange-2026-07-07-alice-yake-on-planning-for-a
columbia-energy-exchange-2026-07-28-senator-alan-armstrong-on-building-american
columbia-energy-exchange-2026-08-04-javier-blas-on-lessons-from-closing
columbia-energy-exchange-2026-08-11-luisa-palacios-on-rebuilding-venezuela-s
columbia-energy-exchange-2026-09-01-doe-s-audrey-robertson-on-growing
columbia-energy-exchange-2026-09-25-iran-conflict-brief-jan-stuart-on
columbia-energy-exchange-2026-09-29-global-gas-markets-on-edge-as
columbia-energy-exchange-2026-10-20-doe-s-julie-kozeracki-on-the
columbia-energy-exchange-2026-10-27-senate-permitting-reform-bill-if-it
```

## Checks performed

- Read `src/kb/transcripts/parsers.py`, the acquisition/store path, paragraph grouping, and
  transcript quote validation. `_read_cues` reads timing lines and skips content outside cues;
  `_parse_cues` takes segment times from those parsed cues.
- Ran controlled two-cue VTT and SRT examples with numeric identifiers `1` and `2`, and explicit
  starts of `00:05:00` and `00:05:12`. Both returned starts of 300 and 312 seconds, with two
  segments and the correct speech and speakers. Identifiers were not treated as seconds.
- Ran genuine plain text with `[05:00]` and `[05:12]` speaker turns. It returned starts of 300
  and 312 seconds.
- Compared the complete parsed/stored Kozeracki time arrays: equal.
- Ran `uv run pytest tests/test_transcripts.py -q`: exit 0. The environment printed a warning
  that an unrelated `VIRTUAL_ENV` was ignored in favor of this repository's `.venv`.

No failing parser regression was found, so no parser change or speculative regression test
was added. This audit did not run the full repository check suite or re-fetch stored
transcripts through `kb`.

## Safe follow-up and citation migration

1. Correct the known-problem description in `AGENTS.md`: the three verified files have invalid
   publisher timing; numeric cue identifiers were not the reproduced cause. Keep the other
   24 candidates explicitly unverified until their source files are checked.
2. Verify remaining candidates against their publisher files and episode durations. Record
   source provenance and the evidence supporting each timing-quality decision. A future
   explicit timing-quality field could distinguish publisher placeholder times from usable
   audio timing; this requires a deliberate schema and downstream behavior change.
3. Choose an honest representation for each confirmed file: untimed text with paragraph
   citations, or timing obtained from trustworthy captions/alignment. Preserve source text
   and provenance. Follow the existing acquisition rules; do not fabricate times or hand-edit
   `data/transcripts/`.
4. Before replacing a stored transcript, preserve its current version and inventory dependent
   extractions and rendered links. `src/kb/paragraphs.py` derives `t...` block IDs and grouping
   from timing. Untimed text uses `p0001`-style IDs and different grouping. Even unchanged
   words can therefore acquire different citation locations.
5. For each affected mined extraction, relocate every cited quote in the repaired transcript,
   migrate its `at` value, and validate the extraction. The eleven IDs above need this review
   if their transcript timing changes. Full re-mining is an alternative when reliable
   relocation is not possible; it is not established that all substantive claims need
   rewriting solely because their timestamps were false.
6. Regenerate the source notes through `kb render run`, then check dependent vault links and
   run the required quote, schema and lint gates. Keep migration and rendering coordinated so
   existing citations are not silently stranded.

`src/kb/mined.py` validates quotes against stored transcript text and positions. A passing
quote gate establishes agreement with that stored representation, not agreement with the
audio clock. `src/kb/transcripts/gate.py` checks whether content resembles a sufficiently long
transcript, but does not establish that each publisher cue has trustworthy timing. Neither
existing gate can by itself certify the audio positions in these files.

## Resolution, 2026-11-04: times marked unusable

Option chosen: keep the stored text and block IDs, and stop presenting the placeholder times.
No transcript, block ID or mined `at` changed, so the eleven extractions still validate and
existing vault links still land on the right paragraph.

- `kb.citations.is_placeholder_timeline` flags a timed publisher transcript whose last time is
  under 25% of a catalogued episode length of at least ten minutes. ASR timing and untimed text
  are never flagged.
- Across all stored transcripts it flags exactly the 27 Columbia candidates above (timelines
  2.1–6.8% of the episode). The next-closest publisher timeline covers about 70% of its episode.
- Citations into a flagged transcript read `Columbia Energy Exchange untimed` in the vault,
  `kb evidence` and the dashboard. Transcript notes carry `timing: placeholder`, an "Untimed"
  callout, and no per-paragraph times.

Still open: real alignment for these episodes, for example from ASR of the public audio, would
restore usable times. That would change block IDs and needs the citation migration in steps
4–6 above.
