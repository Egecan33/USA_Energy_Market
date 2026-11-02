> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Independent English review: nodal-tek-fiyat

Verdict: **passes translation fidelity and natural-writing review; no substantive translation blockers found.** Status remains `taslak`. The optional wording and inherited scope cautions below do not justify changing formulas, figures, quiz answers or source claims during translation.

Reviewed draft SHA-256: `27ddf4d1ab8a967c6bf0dd0e8d628ca8785a970b835e762450f02c2dc78380ae`.

## Scope and evidence

Read the complete paired Turkish lesson and English draft, the author's report, and the relevant English research material: wholesale-design's LMP and worked-example sections; grid-fundamentals' power-flow section; Note 10 Calculations 3, 5 and 19; audit A's LMP/sign confirmations, C3's SPP version restriction and unread-document limits; audit B's FTR sign convention; and the relevant endpoint/source limits in verification 07. Used the humanizer and verification-before-completion skills. This review made no lesson or repository edits.

Independent checks passed:

- Actual dashboard parser extracts **92 identical math tokens**, in the same sequence.
- **18 source records and the literal source block are identical**; structural metadata, numeric lexeme multiset, inline-code identifiers and quiz answer indices `[0, 1, 1, 2, 3]` agree.
- **58 numerical assertions passed** in a fresh `uv run --with scipy python` execution, using a formulation independent of the author's aggregate-balance implementation. Variables are generation at A, generation at B and explicit line flow; constraints are `gA − f = dA`, `gB + f = dB`, with `f ≤ F`. Its two balance duals directly yield the two LMPs. The soft-limit extension adds a nonnegative violation variable and its penalty.
- Reproduced base, unconstrained, split-load, expanded-line and cheap-unit-capacity dispatches; the separate quiz case; marginal-cost finite differences; reference changes; load sweep; both penalty levels; redispatch cash flows at both down-offers; and displayed MISO component arithmetic. At the 500 MW kink, independently verified the left/right slopes and the feasible dual family, rather than relying on a solver's arbitrary selection.

This was a draft review, not a new operator-document audit. No fresh market data retrieval, browser rendering or broad application suite was run. The supplied primary/secondary evidence distinctions and dates are preserved; inherited claims were not promoted to verified facts.

## Fidelity and mathematical meaning

The English preserves who acts and who pays. G1 is reduced at A, G2 increases at B, G1 repays its down-offer, load bears the counterfactual redispatch charge, and the nodal net-cost equality depends explicitly on load holding the FTR. The $20 down-offer creates the same $1,500 extra margin and $32,000 load cost as the Turkish source.

With B as reference, injection at A increases A-to-B flow: `S_A = 1`, `S_B = 0`. Therefore the stated Lagrangian correctly gives `LMP_A = lambda − mu`, `LMP_B = lambda`, and a positive shadow price of 35. Reference shifts change energy/MCC decomposition without changing nodal prices or their spread. The explicit-flow model independently recovered these signs.

The text correctly distinguishes congestion rent from increased production cost and cheap-unit inframarginal margin. The 600 MW line case raises rent to $21,000 while lowering production cost to $27,000. The 450 MW G1 cap leaves the line slack and both LMPs at $60. The penalty examples require a deliberately softened line constraint; they preserve that violation rather than presenting the resulting dispatch as feasible within the original hard limit.

Terminology is natural and consistent: bus/node, binding constraint, marginal unit/resource, shadow price, redispatch and up-offer/down-offer. Dates, disputed monitor estimates, secondary gridstatus fields, pending SPP source status and unread reference definitions remain visible. The English does not import the research note's foreign-market comparison.

## One formula label

At draft line 212, changing only `\text{Redispatch maliyeti}` to `\text{Redispatch cost}` **preserves mathematical identity** and improves the English. It changes a human-readable label, not a variable, operator, sign, unit, subscript or numerical value. I recommend the English label if the lead permits this narrow localization exception.

It is **not byte-identical formula preservation**. If the literal-formula requirement is absolute, retain the current label and record the exception already disclosed in the author's report. If approved, update the receipt/hash and make the comparison normalize only this one exact label; do not relax all math-token comparisons or rename `O^{up}`, `O^{dn}`, `S`, or any other mathematical notation.

## Optional wording

- Line 209: “A transfer from bus a to bus b” can sound like a scheduled electricity transfer. “Shifting x MW of generation from bus a to bus b” makes the redispatch actor explicit and preserves the stated meaning.
- Line 309: “At exactly 500 MW, the dual is not unique” could specify “the price at B is not unique.” A's price remains 25; B's valid prices run from 25 to 60. The current paragraph is faithful, but a newcomer may read “the dual” too broadly.
- Line 319: “A correction outside the price gives the generator a margin absent from the price itself” is the most translation-like sentence. “This extra margin comes from the separate redispatch settlement” is plainer.

The lesson otherwise reads as direct technical English. Step headings, table repetition and precise technical terms support the calculation rather than sounding promotional or mechanically embellished.

## Inherited model limits, not translation blockers

- The model's objective and rent have units of $/h, while payment tables show dollars for a “single interval” without explicitly setting its duration. The displayed amounts are correct for one hour. A later paired-source clarification could state that the worked interval is one hour; a five-minute example would require multiplying cash amounts by 1/12. No figures should be silently altered during this translation.
- The introductory clearing steps and “generation receives the price at the cheap node” are simplified. Local G2 actually receives B's higher price, as the worked table correctly shows. The broad claim about a price spread equaling one constraint's shadow price applies to this single-line lossless topology. In a meshed network the shift factors matter.
- `N + 1` is the source's marginal-resource counting rule; dependence between constraints and degeneracy limit its use as a universal theorem. The reference-change and rent equations here are taught in a lossless linear model. They do not make a complete production SCUC/SCED specification with losses, reserves, ramping, nonconvex commitment or multiple contingencies.
- The penalty extension demonstrates optimization with a violated constraint; it does not establish that an actual physical line may safely carry the modeled overload. The text's operating-limit paragraph and its named source limits should stay intact.

These cautions were already latent in the Turkish teaching model. None is a new English factual claim or a reason to silently revise inherited facts.

Live weekly usage records checked before the review batch and before this receipt: 69–70% initially; latest observed 70% at 2026-11-01 23:33:18 UTC, below the 80% stop threshold. No subagents, commits or pushes.
