# ADR 0001: Transcript acquisition and ASR engine

Date: 2026-11-01. Status: accepted.

## Context

Many target shows are consumed on Spotify. Spotify offers no public transcript API, and
its hosted audio is DRM-protected. Only a few feeds publish `<podcast:transcript>` tags.

## Decision

Acquire transcripts in tiers: feed transcript, publisher web page, YouTube captions, then
local speech-to-text on the audio from the show's public RSS feed. Spotify is used only as
a convenience link. Paywalls and DRM are never bypassed.

Use `mlx-community/parakeet-tdt-0.6b-v3` through `parakeet-mlx` as the default engine.

## Evidence

Bake-off on one 21-minute Status Check episode, on an M2 Max with 32 GB. Similarity is
word-sequence similarity to the publisher transcript, over the first 10 minutes.

| Engine | Speed | Similarity | MISO recognized |
|---|---|---|---|
| Parakeet 0.6b v3 | 52x realtime | 0.955 | 2 of 2 |
| Parakeet 0.6b v2 | 61x realtime | 0.957 | 1 of 2 |
| Whisper large-v3-turbo with a domain prompt | 11x realtime | 0.953 | 2 of 2 |

Accuracy was effectively tied. Parakeet v3 is about five times faster than Whisper, which
is what makes a large archive practical.

## Limits of this evidence

The sample is one short episode, and the reference is itself machine-generated, so the
similarity scores compare engines and do not measure absolute accuracy. Few domain terms
appeared in the window. Parakeet has no vocabulary prompt, so `registry/asr_corrections.yaml`
repairs known mishearings after transcription. Publisher transcripts turned out to carry the
same mishearings, so the rules now run on every tier as a transcript is saved.
