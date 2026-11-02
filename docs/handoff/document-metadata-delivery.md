# Document bibliography delivery

The supported curated identity flag and exact-ID resolver repair #31 while keeping default
catalogue behavior. Independent review passes 563 focused tests, including temporary-root
retention, isolation and unknown-ID probes. See the implementation, review, diagnosis and
clean-environment receipts beside this file.

Root opted in only the authoritative merchant shard, merged through kb, then ran
`uv run kb papers resolve --id joskow2005merchant`. The existing resolved row was curated
without another lookup. Only its title, authors and year changed; the other 1,094 raw rows
remain byte-identical. Preserved hashes cover actual 2003 text, mining JSON and acquisition
manifest. No catalogue, text or generated note was hand-edited.

Render updated one source note; stubs added none; link restored 32 links in that note. Stats,
search, README and dashboard were refreshed. The canonical 2005 bibliography and explicit
February 2003 NBER WP9534 caveat coexist in the generated note and browser card. This does not
claim equivalence with the final article.

Fresh CPython 3.12.11: Ruff, 3,695 Python tests, 575 Node tests, all 122 mined sources, lint
0 errors / 2,887 warnings, 5,806,477-byte full-evidence build, three actual lesson-browser cases
and eight source-card combinations pass. All functional file hashes match the frozen candidate.
The lead's post-check edits are status/receipt documentation only. Remote CI is checked after push.
