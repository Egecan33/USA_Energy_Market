> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# nodal-tek-fiyat English draft review receipt

Draft: [nodal-tek-fiyat English](../../../dashboard/content/lessons/en/nodal-tek-fiyat.md)
Source: `/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market/dashboard/content/lessons/tr/nodal-tek-fiyat.md`
Task: GitHub #2. Draft preparation only; no repository content was changed, no integration/build/publication was performed, and no commit or push was made.

## Inputs read

- `AGENTS.md`; `docs/dashboard.md`, Languages, Lesson Shape and Lesson files.
- Complete Turkish lesson and its `tracks.yaml` entry; English title matches the existing catalogue title.
- `data/research_notes/wholesale-design.md`: What an LMP is; Worked numeric example.
- `data/research_notes/grid-fundamentals.md`: Power flow and transmission constraints.
- `data/research_notes/EPTR benzeri ABD veri sistemleri/10-calc-clearing-lmp.md`: Calculation 19, single-zone clearing with redispatch. The English lesson retains the Turkish lesson's US-only thought experiment; it does not introduce the research note's foreign-market comparison.
- Relevant findings in `07-verification.md`, `17-verification-calc-a.md` (Note 10, C3 SPP pending version, unconfirmed ERCOT/CAISO/PJM details), and `18-verification-calc-b.md` (FTR congestion sign).
- Full humanizer skill and verification-before-completion skill.

## Verification result

```text
159/159 parity, structure, solver and arithmetic checks passed
SciPy 1.18.1; scipy.optimize.linprog(method="highs")
Math tokens: 92; numeric lexemes: 713; sources: 18
Source SHA-256: 6420f3788a0da2eaa6a66c843f603e9b3e8dc6e9e207499554468df7e3e6c90f
Draft SHA-256: 27ddf4d1ab8a967c6bf0dd0e8d628ca8785a970b835e762450f02c2dc78380ae
Source block SHA-256: 8661818a4e42699858adb168936ff513dd6be40809c022c6900bebe094bfb380
```

The 18 source records, including their Turkish titles/section descriptions, are byte-for-byte identical. Structural metadata `id`, `track`, `minutes`, `status`, `as_of`, and `labs` is identical. Quiz ordering, four choices per question, and answer indices `[0, 1, 1, 2, 3]` are unchanged. Numeric checks run separately on every question, explanation and individual choice, as well as the body and whole document. Dates match. All 92 math tokens match in sequence and content using the actual `_MARKDOWN` parser from `kb.dashboard` (10 block formulas and 82 inline tokens). All inline code, including lesson IDs and data field names, matches in sequence.

The parser's block type/tag/nesting/markup sequence also matches: four headings, 13 tables, two `formul` containers, and one each of `ornek`, `dikkat`, and `veri`. No lab embeds are present. Quiz prose remains YAML data and parses successfully.

The independent HiGHS replay covers unconstrained and constrained dispatch; all finite differences; three congestion-rent identities; FTR offset; split-load dispatch/payments; four reference decompositions; single-price/redispatch settlements under both down-offers; the load sweep and nonunique price at the 500 MW kink; both penalty-factor cases with a line-violation slack; expanded-line results; the cheap-unit capacity case; all quiz calculations; and arithmetic in the four displayed MISO rows/spreads. The installed project environment lacked SciPy, so replay used `uv run --with scipy python` without adding a project dependency. HiGHS selected the source's reported $60 dual at the kink.

## Humanizer passes and formatting differences

The initial English draft used US terms such as bus, binding constraint, marginal resource, production cost, up-offer/down-offer, redispatch, and nodal pricing. It preserved the teaching assumptions and all verification limits.

“What makes the below so obviously AI generated?” The remaining risks were repetitive step introductions and overly polished contrasts around the price signal. Technical repetition is necessary where the same variable or settlement item recurs; changing its name would hurt clarity.

“Now make it not obviously AI generated.” The final pass uses direct verbs and varied sentences, keeps headings in sentence case, and avoids promotional claims, rhetorical warm-ups and new analogies. No invented first-person experience, attribution or factual material was added. The final artifact is the lesson file linked above.

Presentation title, headings, prose, table labels and quiz text are English. Turkish percentage prefixes became English percentage suffixes. Page labels became `p.` / `pp.` in prose; source records retain their original bytes. Markdown tables, row order, container markers, routes and formula bytes remain unchanged. The literal formula text `\text{Redispatch maliyeti}` remains Turkish because changing it would violate the instruction to preserve mathematical formulas exactly; its surrounding prose defines redispatch cost in English. No other Turkish prose remains outside this formula label, stable lesson IDs and the preserved source records.

## Limits and conflicts

No reproduced arithmetic or dispatch conflict was found. No inherited source claim was silently corrected. The SPP source record still marks v120a as pending and states that the cited LMP identity has no tracked change, consistent with the relevant verification note; the existing source record was preserved rather than substituted.

This is a translation-fidelity and worked-calculation check, not a fresh audit of operator documents or live files. No web retrieval was required to resolve terminology. Inherited limits remain explicit: PJM's response to its monitor is absent; the $6.0 billion control-limit estimate is one party's estimate; some gridstatus fields are secondary; PJM API access was not attempted; ERCOT/CAISO and ISO-NE reference details remain unread where the source says so; all teaching-model offers/capacities and FTR-return assumptions remain illustrative. The displayed MISO arithmetic is checked, but the statement about all 2,628 nodes is inherited from the dated source lesson, not independently re-retrieved.

No dashboard integration, browser layout/KaTeX rendering, repository-wide Ruff/pytest/mined gates/vault lint, clean clone or CI check was performed for these standalone temporary drafts. These remain lead-session integration checks after independent review and authorization.

Weekly usage: own/root live token_count records read at task start showed 68%; latest checked before the final replay showed 69%, below the instructed 80% stop threshold and preserving the owner's 16% reserve. No subagents were spawned.

## Replay

From the source worktree, run the following code with `uv run --with scipy python`. It performs no writes.

```python
from pathlib import Path
from collections import Counter
import hashlib, re, yaml, numpy as np, scipy
from scipy.optimize import linprog
from kb.dashboard import _MARKDOWN

source = Path("dashboard/content/lessons/tr/nodal-tek-fiyat.md")
draft = Path("/private/tmp/usa-english-drafts/nodal-tek-fiyat.md")
s, d = source.read_text(), draft.read_text()


def split(text):
    _, meta, body = text.split("---", 2)
    return yaml.safe_load(meta), body


sm, sb = split(s)
dm, db = split(d)
count = 0


def exact(a, b, label):
    global count
    assert a == b, (label, a, b)
    count += 1


def near(a, b, label):
    global count
    assert np.allclose(a, b, rtol=0, atol=1e-7), (label, a, b)
    count += 1


def math_tokens(body):
    return [
        (c.type, c.content)
        for t in _MARKDOWN.parse(body)
        for c in [t] + (t.children or [])
        if c.type.startswith("math")
    ]


def numbers(text):
    return Counter(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", text))


exact(math_tokens(sb), math_tokens(db), "actual dashboard math tokens")
exact(numbers(s), numbers(d), "all numeric lexemes")
exact(numbers(sb), numbers(db), "body numeric lexemes")
for i, (a, b) in enumerate(zip(sm["quiz"], dm["quiz"])):
    for field in ["q", "why"]:
        exact(numbers(a[field]), numbers(b[field]), f"quiz {i + 1} {field} numbers")
    for j, (ac, bc) in enumerate(zip(a["choices"], b["choices"])):
        exact(numbers(ac), numbers(bc), f"quiz {i + 1} choice {j + 1} numbers")
    exact(
        (len(a["choices"]), a["answer"]),
        (len(b["choices"]), b["answer"]),
        f"quiz {i + 1} structure",
    )
exact(len(sm["quiz"]), len(dm["quiz"]), "quiz length")
exact(
    Counter(re.findall(r"\d{4}-\d{2}-\d{2}|\d{4}/\d{2}|H1 \d{4}|Q2 \d{4}", s)),
    Counter(re.findall(r"\d{4}-\d{2}-\d{2}|\d{4}/\d{2}|H1 \d{4}|Q2 \d{4}", d)),
    "date lexemes",
)
for key in ["id", "track", "minutes", "status", "as_of", "labs", "sources"]:
    exact(sm[key], dm[key], key)
source_block = lambda text: text.split("sources:\n")[1].split("quiz:\n")[0]
exact(source_block(s), source_block(d), "literal source block")
exact(re.findall(r"^:::(.*)$", sb, re.M), re.findall(r"^:::(.*)$", db, re.M), "container markers")
exact(
    [(t.type, t.tag, t.nesting, t.markup) for t in _MARKDOWN.parse(sb)],
    [(t.type, t.tag, t.nesting, t.markup) for t in _MARKDOWN.parse(db)],
    "block structure sequence",
)
exact(re.findall(r"`([^`]+)`", sb), re.findall(r"`([^`]+)`", db), "inline code / routes / fields")


# Independent lossless one-line dispatch. The line runs A -> B.
# rhs of g_A <= F+d_A changes with d_A, so LMP_A = balance dual + line dual.
def solve(da=0, db=800, limit=500, caps=(1000, 1000), offers=(25, 60), penalty=None):
    soft = penalty is not None
    c = [*offers] + ([penalty] if soft else [])
    r = linprog(
        c,
        A_ub=[[1, 0] + ([-1] if soft else [])],
        b_ub=[limit + da],
        A_eq=[[1, 1] + ([0] if soft else [])],
        b_eq=[da + db],
        bounds=[(0, caps[0]), (0, caps[1])] + ([(0, None)] if soft else []),
        method="highs",
    )
    assert r.success, r.message
    energy = r.eqlin.marginals[0]
    line_dual = r.ineqlin.marginals[0]
    return r, np.array([energy + line_dual, energy]), -line_dual


base, price, mu = solve()
near(base.x, [500, 300], "base dispatch")
near(base.fun, 30500, "base production cost")
near(price, [25, 60], "base nodal prices")
near(mu, 35, "base shadow price")
unc, p, m = solve(limit=1000)
near(unc.x, [800, 0], "unconstrained dispatch")
near(p, [25, 25], "unconstrained prices")
near(unc.fun, 20000, "unconstrained cost")
near(800 - 500, 300, "initial overload")
near(800 * 25, 20000, "unconstrained load and generation payment")
near(20000 - 20000, 0, "unconstrained rent")
for args, expected in [({"db": 801}, 60), ({"da": 1}, 25), ({"limit": 501}, -35)]:
    changed, _, _ = solve(**args)
    near(changed.fun - base.fun, expected, "finite-difference dual check")
near(800 * 60, 48000, "load payment")
near(500 * 25, 12500, "G1 revenue")
near(300 * 60, 18000, "G2 revenue")
near(12500 + 18000, 30500, "generator payments")
near(48000 - 30500, 17500, "rent by payment difference")
near(mu * 500, 17500, "rent by shadow price times flow")
near(price @ (np.array([0, 800]) - base.x), 17500, "rent by nodal net load")
near(500 * (60 - 25), 17500, "FTR payout")
near(48000 - 17500, 30500, "load net with full FTR offset")
r, p, m = solve(da=200, db=600)
near(r.x, [700, 100], "split-load dispatch")
near(p, [25, 60], "split-load prices")
near(p @ [200, 600], 41000, "split-load payment")
near(p @ r.x, 23500, "split-load generator revenue")
near(p @ (np.array([200, 600]) - r.x), 17500, "split-load rent")
for weights, shifts, energy, congestion in [
    ([1, 0], [0, -1], 25, [0, 35]),
    ([0, 1], [1, 0], 60, [-35, 0]),
    ([0.5, 0.5], [0.5, -0.5], 42.5, [-17.5, 17.5]),
    ([0.25, 0.75], [0.75, -0.25], 51.25, [-26.25, 8.75]),
]:
    w = np.array(weights)
    shift = np.array([1.0, 0.0]) - w @ np.array([1.0, 0.0])
    near(shift, shifts, "reference shifts")
    near(w @ price, energy, "reference energy")
    near(-mu * shift, congestion, "reference MCC")
    near(energy - mu * shift, [25, 60], "reference-independent LMP")
    near(congestion[1] - congestion[0], 35, "reference-independent spread")
# Single-price teaching counterfactual, including its settlement assumptions.
near(300 / (1 - 0), 300, "redispatch quantity")
near(300 * (60 - 25), 10500, "redispatch cost at down-offer 25")
near(800 * 25 - 300 * 25, 12500, "single-price G1 net")
near(300 * 60, 18000, "single-price G2 net")
near(800 * 25 + 10500, 30500, "single-price load net")
near(500 * 25 + 300 * 60, 30500, "same physical cost")
near(48000 - 17500, 30500, "nodal load net with FTRs")
for load, g, prices, shadow in [
    (300, [300, 0], [25, 25], 0),
    (499, [499, 0], [25, 25], 0),
    (501, [500, 1], [25, 60], 35),
    (800, [500, 300], [25, 60], 35),
]:
    r, p, m = solve(db=load)
    near(r.x, g, "load sweep dispatch")
    near(p, prices, "load sweep prices")
    near(m, shadow, "load sweep shadow price")
r, p, m = solve(db=500)
near(p[1], 60, "solver-selected dual at kink")
near(solve(db=500)[0].fun - solve(db=499)[0].fun, 25, "kink left slope")
near(solve(db=501)[0].fun - solve(db=500)[0].fun, 60, "kink right slope")
for penalty, lb in [(2000, 2025), (30000, 30025)]:
    r, p, m = solve(caps=(1000, 200), penalty=penalty)
    near(r.x, [600, 200, 100], "soft-line dispatch and overload")
    near(p, [25, lb], "soft-line LMPs")
    near(m, penalty, "soft-line shadow price")
r, p, m = solve(limit=600)
near(r.x, [600, 200], "expanded-line dispatch")
near(p, [25, 60], "expanded-line prices")
near(r.fun, 27000, "expanded-line cost")
near(m * 600, 21000, "expanded-line rent")
near(r.fun - 20000, 7000, "expanded-line incremental physical cost")
near(base.fun - 20000, 10500, "original incremental physical cost")
near(300 * (60 - 20), 12000, "down-offer 20 redispatch cost")
near(300 * (25 - 20), 1500, "G1 margin on down-offer")
near(20000 + 12000, 32000, "load net at down-offer 20")
near(800 * 25 - 300 * 20, 14000, "G1 net at down-offer 20")
r, p, m = solve(caps=(450, 1000))
near(r.x, [450, 350], "cheap-unit-cap dispatch")
near(p, [60, 60], "cheap-unit-cap prices")
near(m, 0, "nonbinding line")
near(450 * (60 - 25), 15750, "inframarginal margin")
near(p @ r.x, 48000, "cheap-unit-cap generator revenue")
near(p @ (np.array([0, 800]) - r.x), 0, "cheap-unit-cap rent")
# Quiz 1 uses separate offers / load / limit.
r, p, m = solve(db=600, limit=400, offers=(30, 70))
near(r.x, [400, 200], "quiz 1 dispatch")
near(p, [30, 70], "quiz 1 LMP")
near(m, 40, "quiz 1 shadow price")
near(600 * 70, 42000, "quiz 1 load payment")
near(p @ r.x, 26000, "quiz 1 generator payment")
near(42000 - 26000, 16000, "quiz 1 rent")
near(40 * 200, 8000, "quiz 1 wrong-choice arithmetic")
# Quiz 2's reference and quizzes 3-5 were covered above.
near(0.25 * 25 + 0.75 * 60, 51.25, "quiz 2 energy")
near(60 - 51.25, 8.75, "quiz 2 B MCC")
near(25 - 51.25, -26.25, "quiz 2 A MCC")
# Recheck the displayed actual-data rows arithmetically; no fresh operator retrieval.
for lmp, mcc, mlc in [
    (33.41, 4.72, 1.51),
    (28.77, 1.70, -0.11),
    (19.65, -5.70, -1.83),
    (14.85, -11.53, -0.80),
]:
    near(lmp - mcc - mlc, 27.18, "MISO displayed MEC arithmetic")
near(33.41 - 14.85, 18.56, "MISO displayed LMP spread")
near(4.72 - (-11.53), 16.25, "MISO displayed congestion spread")
near(1.51 - (-0.80), 2.31, "MISO displayed loss spread")
print(f"{count}/{count} parity, structure, solver and arithmetic checks passed")
print(f'SciPy {scipy.__version__}; scipy.optimize.linprog(method="highs")')
print(
    f"Math tokens: {len(math_tokens(sb))}; numeric lexemes: {sum(numbers(s).values())}; sources: {len(sm['sources'])}"
)
print("Source SHA-256:", hashlib.sha256(s.encode()).hexdigest())
print("Draft SHA-256:", hashlib.sha256(d.encode()).hexdigest())
print("Source block SHA-256:", hashlib.sha256(source_block(s).encode()).hexdigest())
```

Post-review localization decision: only the human TeX label `\text{Redispatch maliyeti}` becomes
`\text{Redispatch cost}` in nodal-tek-fiyat.localized.en.md, as independently recommended.
This is an explicit presentation-text exception; no operator, variable, unit, value or source
changes. Reverse this exact map when comparing the original92 mathematical tokens.
