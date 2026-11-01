# Dashboard browser checks — 2026-11-02

Built with `uv run kb dashboard build`: the populated build respects the 16,000,000-byte limit in
`docs/dashboard.md`. This check covers the existing Turkish dashboard; the language switch
and English lessons remain open tasks.

## Browser evidence

The built `dashboard/dist/index.html` was opened through `file://` with the browser context
offline. No external server was used.

- Checked the nine main routes, all 13 calculators, 12 market profiles and 24 data-system
  cards at 360, 768 and 1440 CSS pixels in both light and dark themes: 348 route/layout
  combinations, no page overflow, no render
  fallback, no JavaScript or console errors.
- Opened all 71 written lesson routes at 360 px in dark mode: no page overflow, missing main
  heading, render fallback, JavaScript errors or console errors.
- Repeated all nine main routes with `localStorage` access throwing `SecurityError`, once
  with real embedded data and once with an empty embedded JSON object before boot. Both
  cases rendered without errors or overflow.
- The first keyboard Tab reached the visible “İçeriğe geç” control with a solid focus outline.
- Reduced-motion emulation was enabled and `KB.reducedMotion()` returned true.
- Selected the $120 million answer to the first institutions-lesson quiz; the page displayed
  the correct 15-month-window explanation. Marked the lesson complete, reloaded, and verified
  both the answer and completion persisted. Restored the browser test state afterwards.
- Opened search with Command-K, searched PJM (25 results), and closed it with Escape.
- Changed the first generator's offer in the three-bus LMP calculator from 20 to 25; its
  displayed calculation changed through the normal input control.
- Used ArrowRight on the market map to move focus from Washington to Idaho, then Enter to
  open the Northwest profile. Source references render as safe external links with human
  titles; the Alaska source-link check preserved the full URL and `noopener noreferrer`.
- After refreshing the capacity-adequacy lesson from the newly mined paper, checked it at all
  three widths in both themes: the source-version qualification is visible, five quiz
  questions remain, and there are no page-overflow or KaTeX errors.
- Visually inspected the desktop course map screenshot. Its control-room layout, lesson
  breakers, legend and reading order match the design document.

This is a functional/browser check, not a complete screen-reader or WCAG conformance audit.
The Python suite covers the builder's handling of untrusted source content; this browser pass
did not independently inject every possible malicious source fragment through the pipeline.

## Other checks and open content

`node --test dashboard/tests/*.test.mjs`: 507 passed, 0 failed.

The previously reported Türkiye-market copy and undefined FX reference were not reproduced:
no corresponding references remain in `dashboard/app/`. No frontend changes were needed for
these initial checks. Added `dashboard/content/markets.yaml` (12 profiles) and `atlas.yaml`
(24 cards, 33 crosswalk topics). Real source URLs exposed overflow in market facts; wrapping
long values and stacking mobile labels/values fixed it. The full populated route/layout pass
above was rerun after the CSS fix. All 71 lessons remain drafts (`taslak`), pending their
promised primary-source audits.

Adding the new content reached the page-size cap. The builder explicitly reports the evidence
subset retained in the offline page (6,366 of 6,524 at the post-mining build); the underlying evidence stays
in the repository and the UI shows the total and displayed counts. This is the cap specified
in the design, not a deletion from the knowledge base.

Regenerate the dashboard after refreshing statistics and ingesting sources; the screenshot
used the previous statistics snapshot and is not evidence of current pipeline counts.
