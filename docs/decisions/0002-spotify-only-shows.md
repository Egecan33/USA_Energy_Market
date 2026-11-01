# ADR 0002: Shows with no open audio

Date: 2026-11-01. Status: proposed. The recommendation is to leave Spotify off; the owner decides.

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

## What the registry shows

As of 2026-11-01 the registry holds 223 shows, and 217 of them have a working open feed with
44,354 episodes between them. Spotify covers almost nothing the feeds miss:

| Show | Tier | Why there is no feed |
|---|---|---|
| `critical-mass` | watch | Spotify only; Apple searches found no match |
| `in-a-nutshell-ngw` | watch | Spotify only; Apple searches found no match |
| `lng-wrap` | watch | Spotify only; Apple searches found no match |
| `new-nuclear-now` | watch | Spotify only; Apple searches found no match |
| `grid-talk` | watch | Apple lists a feed, but it returns 404 |
| `energy-economics-podcast` | watch | Episodes sit on iaee.org with no feed |

"Spotify only" means no open feed was found, not that the publisher confirmed exclusivity.

## Recommendation

Leave Spotify off. Four watch-tier shows do not justify the account risk, and all 21 core
shows and all 82 extended shows have feeds. `grid-talk` and `energy-economics-podcast` are not
Spotify problems: they need a working feed or their publisher's site.

If the owner wants those four shows anyway, they can allow the install and supply a cookie
through an untracked `.env`. A cookie is never read from the browser automatically.
