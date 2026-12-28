# GitHub work tracking

GitHub issues are the work queue. AGENTS.md keeps the current handoff and standalone task prompts.

Before starting work, check the existing issue and update it rather than creating a duplicate.
Each issue records the concrete problem or deliverable, source paths and testable acceptance criteria.
Use commit references for progress; close an issue only after its criteria and main verification are met.
Track discoveries as separate issues when they require an independent fix or audit.

## Issue index — 2026-11-02

| Issue | Work |
|---|---|
| [#1](https://github.com/Tideseed/USA_Energy_Market/issues/1) | Dashboard: finish the English/Turkish language foundation |
| [#2](https://github.com/Tideseed/USA_Energy_Market/issues/2) | Translate the 71 lessons into source-checked English |
| [#3](https://github.com/Tideseed/USA_Energy_Market/issues/3) | Complete primary-source audits and mechanics passes for guides and lessons |
| [#4](https://github.com/Tideseed/USA_Energy_Market/issues/4) | Adversarially review remaining transcript and registry subsystems |
| [#5](https://github.com/Tideseed/USA_Energy_Market/issues/5) | Repair or explicitly invalidate publisher-compressed Columbia timestamps |
| [#6](https://github.com/Tideseed/USA_Energy_Market/issues/6) | Track incomplete transcript previews separately from complete episodes |
| [#7](https://github.com/Tideseed/USA_Energy_Market/issues/7) | Continue validated mining and refresh lessons from new evidence |
| [#8](https://github.com/Tideseed/USA_Energy_Market/issues/8) | Synthesize seed concepts and reduce vault orphan warnings |
| [#9](https://github.com/Tideseed/USA_Energy_Market/issues/9) | Create an English field guide from the recovered EPTR systems report |
| [#10](https://github.com/Tideseed/USA_Energy_Market/issues/10) | Finish live ASR, then acquire the refreshed selection safely |
| [#11](https://github.com/Tideseed/USA_Energy_Market/issues/11) | Resolve the four document OCR gaps and resume lawful full-text ingestion |
| [#12](https://github.com/Tideseed/USA_Energy_Market/issues/12) | Reconcile interim podcast hosts with registry metadata |
| [#13](https://github.com/Tideseed/USA_Energy_Market/issues/13) | Reject bilingual quizzes whose normalized question indices diverge |
| [#14](https://github.com/Tideseed/USA_Energy_Market/issues/14) | Treat malformed translation frontmatter as absent and keep usable fallback |
| [#15](https://github.com/Tideseed/USA_Energy_Market/issues/15) | Localize registered calculator metadata when YAML entry is absent |
| [#16](https://github.com/Tideseed/USA_Energy_Market/issues/16) | Keep citation and atlas language tags faithful to actual source text |
| [#17](https://github.com/Tideseed/USA_Energy_Market/issues/17) | Clear search active descendant when results disappear |
| [#18](https://github.com/Tideseed/USA_Energy_Market/issues/18) | Preserve lesson focus and search-origin focus across language changes |
| [#19](https://github.com/Tideseed/USA_Energy_Market/issues/19) | Correct the disabled coincident-peak option to Do not apply |
| [#20](https://github.com/Tideseed/USA_Energy_Market/issues/20) | Set embedded calculator language independently of lesson prose |
| [#21](https://github.com/Tideseed/USA_Energy_Market/issues/21) | Preserve focused chart and table controls across language remounts |
| [#22](https://github.com/Tideseed/USA_Energy_Market/issues/22) | Hide stale calculator outputs and expose reset for invalid drafts |
| [#23](https://github.com/Tideseed/USA_Energy_Market/issues/23) | Retain expanded course-map sections when switching language |

| [#24](https://github.com/Tideseed/USA_Energy_Market/issues/24) | Keep bibliography annotation language faithful in translated lessons |
| [#25](https://github.com/Tideseed/USA_Energy_Market/issues/25) | Correct paired money-flow payment direction, scope and units |
| [#26](https://github.com/Tideseed/USA_Energy_Market/issues/26) | Correct paired market-map interval and dated-model qualifications |
| [#27](https://github.com/Tideseed/USA_Energy_Market/issues/27) | Clarify institutions' annual decimal refund-rate notation |
| [#28](https://github.com/Tideseed/USA_Energy_Market/issues/28) | Label global transcript inventory independently of selected coverage |
| [#29](https://github.com/Tideseed/USA_Energy_Market/issues/29) | Mine merchant transmission working paper and integrate bounded lesson evidence |
| [#30](https://github.com/Tideseed/USA_Energy_Market/issues/30) | Preserve case-sensitive short aliases in no_autolink propagation |
| [#31](https://github.com/Tideseed/USA_Energy_Market/issues/31) | Keep document bibliography and supplied text version provenance consistent |
| [#32](https://github.com/Tideseed/USA_Energy_Market/issues/32) | Audit podcast audio/video editions and avoid redundant video ASR |
| [#33](https://github.com/Tideseed/USA_Energy_Market/issues/33) | Build usgrid: an eptr2-style US market data system over gridstatus |
| [#34](https://github.com/Tideseed/USA_Energy_Market/issues/34) | Recover from a stale ASR lock with a reused PID; pin shard ownership |

2026-11-04 batch: ASR finished (`2f182f2`). Selection now drops a video edition when the same
show publishes the same title, date and length as audio (#32: 28 Transmission duplicates out,
35 episodes in). Free previews of paid episodes are flagged in packets and notes and mined last
(#6). Placeholder publisher timelines are cited `untimed` (#5: all 27 Columbia candidates).
Registry hosts mean usual show hosts; the mining guide covers interim hosts (#12). OCR and the
text-layer check closed #11. The #4 review fixed a fetch/ASR overwrite race and torn manifest
appends (receipt: docs/handoff/asr-subsystem-review.md); two low-severity limits moved to #34.

2026-12-28 batch: PUDL backend, dated PJM settlement rules, daily snapshots and `.env` keys (#33);
all 71 lessons audited, 70 of them verified, and PJM's 2029/30 auction added (#3); five episodes
mined (#7); Day-Ahead Market and Spark Spread written in full (#8). All four stay open for the
rest of their scope. #32 was fixed in `49c0f1f` and can be closed.

The language foundation is on main at `83949de`, main CI `41362881890` green. Issues #1 and
#13–#23 closed on integration. English lesson prose (#2) remains separate: the first four
versions and paired fixes (#24–#28) are published at `22abe20`; 67 versions remain.
Issues #29 and #30 are published at `6e2adf7`, main CI green. Its available text is the 2003
working paper, not the final 2005 article. Bibliography repair #31 has passed full clean-environment
checks and is being published separately.
Current issue states are on GitHub; do not close the 71-lesson parent for a four-lesson batch.

Initial inbox check: no prior issues and no issue templates or CONTRIBUTING.md were present.
Use the repository rules and acceptance criteria above; external GSD contribution approval labels
are not repository requirements. Existing labels `bug`, `enhancement` and `documentation` classify
the queue. There are no auto-close actions for incomplete reports.
