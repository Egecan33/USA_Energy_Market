# ADR 0002: Shows with no open audio

Date: 2026-11-01. Status: proposed, awaiting the owner's decision.

## Context

Almost every show on Spotify also has a public RSS feed, which the pipeline uses. A few
shows may exist only on Spotify. Their audio is DRM-protected and will not be downloaded.

## Options reviewed

`AliAkhtari78/SpotifyScraper` (MIT, 323 stars, active as of 2026-10-31) reads public show
and episode metadata with no login. With the owner's own `sp_dc` session cookie it also reads
Spotify's time-synced text transcripts. It handles text only, so no DRM is involved. Its
use of Spotify's internal endpoints is against Spotify's terms, which puts the owner's account
at some risk. This assessment comes from its README; the code has not been run.

`jonathanmoore/tldl` only maps a Spotify title to a YouTube search, which the YouTube tier
already covers. `willparkhouse/podcontext` is a browser extension that intercepts session
tokens, which adds nothing over the option above.

## Current state

Installing SpotifyScraper was blocked by this environment's permission policy, so it is
not a dependency. Spotify-only shows get registry entries and no transcripts.

## Decision needed

If the registry shows that Spotify-only shows matter, the owner can allow the install
and supply a cookie through an untracked `.env`. A cookie is never read from the browser
automatically.
