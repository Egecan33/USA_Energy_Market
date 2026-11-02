> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Institutions paired notation clarification — issue #27

Only temporary TR/EN copies changed. Added explicit annual decimal r=r_q/100 definition and
the interest formula T duration in years, distinct from the earlier decision-delay T in months.
The original two display formulas, all worked values,33 source records, as_of2026-11-01, draft
status and quiz choices/answers remain. updated2026-11-02 records this editing.

The timing convention is internally consistent: collections at quarter ends1–5 paid at the end
of quarter8 accrue7,6,5,4,3 quarters respectively (1.75,1.5,1.25,1,.75 years). The constant annual
decimal rate0.0675 yields quarterly0.016875, unchanged balances33.728/33.169/32.618/32.077/31.545M,
sum163.136M and interest13.136M. This does not claim an actual full FERC daily refund calculation.

`uv run python /private/tmp/usa-english-drafts/check-institution-correction.py` passes paired
actual parser math, metadata/source/quiz equality and Decimal interest replay. The added notation
is a lesson convention, not a claim that CFR uses these variable names. Original source/date/
access limits remain. No repository content changed by this preparation.

kurumlar.corrected.tr.md: 0191308a728a5ad9e2122f0bd3389c4c1e82ec4dec8ab573631311a61c68024b

kurumlar.corrected.en.md: 9f4370c169aa4c2fd904a1bd129ad9bc5a7c27101d2e143060258a4e562b9acd
