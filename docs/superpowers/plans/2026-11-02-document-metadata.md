# Curated document bibliography repair

Repair #31 without changing default catalogue precedence or replacing the 2003 working-paper text.
The source/mining and alias batch is on main at6e2adf7; its new remote CI is separate.

## Design and ownership

One code worker owns registry/paper models, resolver/CLI, registry merge carry-through and their
focused tests. Add opt-in `prefer_registry_metadata` to papers, default false. For an opted-in
entry, its nonempty title/authors/year/venue/DOI are authoritative; provider abstract, OA/PDF URL,
OpenAlex ID, citations, resolved state and OCR state stay under existing rules. Keep the default
catalogue citation spelling contract intact. Preserve the flag through shard merge without adding
false/default fields to every unrelated registry entry.

Add exact optional `kb papers resolve --id <id>` filtering before report or paper mutations.
Unknown IDs fail before writes/requests. Defaults keep existing batch behavior. Already resolved
selected entries can apply explicit curation without another lookup; forced refresh and failed
lookups cannot undo it or erase acquisition/OCR metadata. Make a curation change visible in logs.

Start with failing regressions: bad upstream metadata, opted/unopted controls, targeted second-paper
and report isolation, unknown-ID no mutation, repeat/forced/failed lookup durability, unchanged OA/
OCR fields, shard-flag retention and rendered bibliography. Run focused checks before freeze.

Root owns the authoritative transmission shard opt-in, kb-written targeted correction/render,
original text/mining SHA preservation, docs/README/issues and publication. A separate reviewer
checks reproduced behavior and default compatibility. Fresh CPython3.12 environment runs all
required gates/build/browser checks before main push. No subagent commits/pushes or hand edits to
catalogue/text/generated notes. Preserve explicit February2003 WP9534 versus final2005 identity.

Weekly usage78%; this is the last bounded repair. Workers stop/report80%, lead ceiling82%; no
new mining/translation batch starts before the owner's reserve is protected.

## Verification ledger

Implementation/review pass: 563 focused tests. Root's kb-written curation changes only merchant
title/authors/year; 1,094 other rows and all recorded source/acquisition hashes are preserved.
Fresh clone: 3,695 Python, 575 Node, 122 gates, lint 0 errors, full build/payload and actual Chrome
checks pass. Three lesson cases and eight source-card combinations retain the working-paper
caveat. All functional bytes match the frozen snapshot. Publication/remote CI follow.
