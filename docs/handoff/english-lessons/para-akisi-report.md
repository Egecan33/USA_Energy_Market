> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# English draft review receipt: para-akisi

Prepared 2026-11-02 for issue #2. Draft only; no repository writes, commits, pushes or subagents. Source workspace: `/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market`.

Draft: [para-akisi English](../../../dashboard/content/lessons/en/para-akisi.md).

## Scope and reading

Read AGENTS.md; Languages, Lesson Shape and Lesson files in docs/dashboard.md; the complete Turkish lesson; all six research-note sections named in tracks.yaml. Read relevant verification material: 07 API/access limits and PJM field evidence, 17 settlement/flat-load/loss and congestion assumptions, 18 AEP riders, 1CP definition, FPR and related corrections. No new external facts or source-status upgrades. Existing `status: taslak` and `as_of: 2026-11-01` retained.

No primary browsing was needed to resolve a translation choice. Claims remain dated to the inherited sources; tariff/history values have not been recertified for publication. Mon Power's allegation remains attributed to its interested party and a secondary summary; the monitor's data-center attribution remains the monitor's attribution. RTO incentive language remains explicitly an inference. Unread primary texts, unverified RENA/CAISO rules, member-only statements, anonymous API 403, source-code-derived fields and geographic coverage gaps remain visible.

## Humanizer pass

Applied the complete humanizer skill to the draft. Initial draft hash: `bf90411aa4226fd2831c6b9ebd3fc8d49c925e2c4e913c1abaae8f1e28733bce`.

Prompt: "What makes the below so obviously AI generated?"

Remaining tells: a few formula-introduction sentences were generic; repeated "the following" style signposts and some stock contrasts made the prose feel assembled. The five-step and five-trap structures are inherited technical organization and were retained. No invented personal voice, anecdote, opinion or fact was added.

Prompt: "Now make it not obviously AI generated."

Revised the few transitions into concrete statements about ledgers and payments. Kept familiar US market terms, direct verbs, sentence-case headings and varied sentence lengths. The artifact contains the final rewrite. Final review found no promotional claims, fake quotations, chat artifacts, unnecessary emojis or em dashes. Bold labels identify the inherited example types and warnings rather than decorating ordinary prose.

## Deliberate formatting differences

Translated lesson title, quiz prose, headings, prose and table labels into English. Percent signs follow values in English. Units use day/month/year rather than gün/ay/yıl. Proper market names, code identifiers, lesson routes and literal `formul/ornek/veri/dikkat` markers stay unchanged. All 36 source records remain byte-for-byte identical, including their Turkish section descriptions; their translation is intentionally outside this draft's fidelity constraint. No Turkish math labels occur inside the actual parser's math tokens; the table labels and units surrounding them were translated. Formulas, literal math tokens, source URLs, source dates, quiz question/choice order and answer indices were preserved.

## Inherited issues for paired review

1. Quiz 5 prints `7,500 × 0.8571 = $6,428.57`. Multiplying the displayed rounded intermediate gives `$6,428.25`; using the exact ratio `9,000 / 10,500` gives the intended `$6,428.57`. Both languages retain the source text. This requires a paired wording/precision fix if changed.
2. The warning box's `$325/MW-day` to `$12.73/MWh` and `$21.22/MWh` conversion requires the `0.9401` FPR used by quiz 2 and the formula. That factor is absent from the warning's sentence itself; the amounts reproduce when included. Preserved in English.
3. Example 6's energy rate is exactly `4.725` cents/kWh before rounding. The inherited `4.72` follows half-even rounding; half-up gives `4.73`. This is a rounding convention, not a changed input. The replay uses Decimal and explicitly records the tie. The underlying note15 table prints 4.73, so this differs from that note as well as depending on the rounding convention.
4. Example 3's capacity-plus-NITS amount `$52,787.61` uses unrounded charges; summing the displayed rounded lines gives `$52,787.62`. The net ledger and its displayed lines still reconcile. No change made.
5. The RTO-balance/FTR/make-whole formulas are teaching summaries. The congestion dual equality assumes the lossless one-hour dispatch setting confirmed by verification 17, while full PJM make-whole credits can have offsets/revenues beyond the displayed offer-minus-energy expression. The hourly FTR equation does not reproduce the complete funding waterfall confirmed by verification 18. A future scope clarification belongs in both languages; this translation does not expand or certify them.
6. Example 2 lacks full offers/load for its four-hour commitment narrative, so the replay verifies its stated C-unit cost, credit and allocation given the stated dispatch/LMP. It cannot independently reconstruct that commitment or prove B sets the price. Example 5 retail bills are tariff calculations, not a downloaded customer statement; the English wording makes this distinction explicit while retaining the actual-input label.
7. Example6 also mixes Pennsylvania RPS with AEP-zone transmission as a teaching method, which note15 says explicitly. The lesson says it illustrates the method rather than an actual bill, but does not state that geographic mixture. Preserve/fix only as a paired change.
8. Source metadata inherited dates and some market transition descriptions rely on secondary/unread primary evidence. No source status was upgraded. The draft does not fill the missing residual billing breakdown or the non-RTO West/Southeast coverage gap.

## Verification command and results

Ran from the source workspace with `PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python -` and the Python program below. This prevents import bytecode writes and uses the frozen workspace's existing environment. `uv` warned that the inherited VIRTUAL_ENV points at another project, then selected this workspace's .venv as intended. No dependency installation, full-repository test suite or dashboard build was performed: this task owns two temporary artifacts and no integrated repository change. The root integration pass must run the applicable build/checks after publication placement.

The arithmetic checker initially used an incorrect FPL fixed charge of $11.99 and failed its pretax-bill assertion. Reading note15 Calculation10 supplied $10.52; the checker was corrected and rerun. This was a checker input error, not a lesson error.

The first parity attempt used an overly broad frontmatter split that matched a triple hyphen inside a source URL; it failed before checking content. The replay below uses newline-delimited frontmatter. No lesson correction was needed for that checker error.

Results:

```text
Math tokens: 98 identical (all 18 display blocks and 80 inline tokens)
Fidelity: metadata, 36 raw source records, quiz shape/choice positions, numbers, dates, containers, code identifiers and labs pass
Example 1: exact LP dispatch 60/240 MW; finite-difference LMPs 20/45/70; shadow price 75; rent and FTR credits pass
Example 2: $2200 offer, $700 revenue, $1500 credit; $50/MWh and $4.19/MWh allocations pass
Example 3: net $172125.12 / $79.26 per MWh; all lines, shares, credits and $112378.34 annual ticket saving pass
Example 4: both cost tables, increases/shares, 404.8 TWh, $46.35 billion, 1.288 ratio and $13.36 billion gap pass
Example 5: ISO-NE shares and $14.94 billion sum; AEP $60.14/$58.34/$155.14 and 38.8% wires; FPL $133.50/$28.93 pass
Example 6: all dollar/cent lines, $70.97 supply, $80.98 total and 28.9% capacity pass; energy exact tie rounds half-even
Quiz/warnings: all answer amounts and numeric distractor explanations pass using full precision; quiz5 printed rounded-intermediate multiplication differs by $0.32
TOTAL 204 checks passed
Math types: Counter({'math_inline': 80, 'math_block': 18})
source sha256 924b209a6607acd11a23abaedb9194ab63b885abc7c32fb10c16a15d0c684661
draft sha256 3b92c37c5428d1be95d827179bf232d1c6c32b7ad334f365419f46c1458ee0a6
sources block sha256 97ce81f68359d205761f64c5633928f88b67ccbc2984fee19a351f80214e0366
```

Replayable verification program:

```python
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from decimal import Decimal as D, ROUND_HALF_EVEN
import re, yaml, hashlib, math
from kb.dashboard import _parser

root = Path("/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market")
tr = (root / "dashboard/content/lessons/tr/para-akisi.md").read_text()
en = Path("/private/tmp/usa-english-drafts/para-akisi.md").read_text()


def split(s):
    h, b = s[4:].split("\n---\n", 1)
    return yaml.safe_load(h), b


mt, bt = split(tr)
me, be = split(en)
checks = 0


def ok(label, condition):
    global checks
    assert condition, label
    checks += 1


def close(label, a, b, tol=1e-7):
    ok(label, abs(a - b) <= tol)


def rounded(label, a, expected, places=2):
    actual = D(str(a)).quantize(D(1).scaleb(-places), rounding=ROUND_HALF_EVEN)
    ok(label, actual == D(str(expected)))


def mats(s):
    out = []

    def walk(ts):
        for t in ts:
            if t.type in ("math_inline", "math_block"):
                out.append((t.type, t.content))
            if t.children:
                walk(t.children)

    walk(_parser().parse(s))
    return out


ok("actual parser math tokens", mats(bt) == mats(be))
print("Math tokens:", len(mats(bt)), "identical (all 18 display blocks and 80 inline tokens)")
for k in ("id", "track", "minutes", "labs", "status", "as_of"):
    ok(k, mt[k] == me[k])
rawt = tr.split("sources:\n")[1].split("quiz:\n")[0]
rawe = en.split("sources:\n")[1].split("quiz:\n")[0]
ok("raw source bytes", rawt.encode() == rawe.encode())
ok("parsed source records", mt["sources"] == me["sources"])
ok("quiz count", len(mt["quiz"]) == len(me["quiz"]) == 5)
num = lambda s: Counter(re.findall(r"\d+(?:[,.]\d+)*", str(s)))
for i, (a, b) in enumerate(zip(mt["quiz"], me["quiz"]), 1):
    ok(f"quiz{i} shape", len(a["choices"]) == len(b["choices"]) and a["answer"] == b["answer"])
    for k in ("q", "choices", "why"):
        ok(f"quiz{i} {k} numeric multiset", num(a[k]) == num(b[k]))
    for j, (x, y) in enumerate(zip(a["choices"], b["choices"])):
        ok(f"quiz{i} choice{j} numeric position", num(x) == num(y))
ok("body numbers", num(bt) == num(be))
ok(
    "whole lesson dates",
    Counter(re.findall(r"\b\d{4}-\d\d-\d\d\b", tr))
    == Counter(re.findall(r"\b\d{4}-\d\d-\d\d\b", en)),
)
ok("container sequence", re.findall(r"^:::.*$", bt, re.M) == re.findall(r"^:::.*$", be, re.M))
ok("route/code identifiers", re.findall(r"`([^`]+)`", bt) == re.findall(r"`([^`]+)`", be))
ok("lab markers", re.findall(r"{{lab:[^}]+}}", bt) == re.findall(r"{{lab:[^}]+}}", be))
for i, (a, b) in enumerate(
    zip(
        re.findall(r"^::: ornek\n(.*?)^:::", bt, re.S | re.M),
        re.findall(r"^::: ornek\n(.*?)^:::", be, re.S | re.M),
    ),
    1,
):
    ok(f"example{i} numbers", num(a) == num(b))
print(
    "Fidelity: metadata, 36 raw source records, quiz shape/choice positions, numbers, dates, containers, code identifiers and labs pass"
)


# Example 1: enumerate all vertices of the two-generator LP using exact rationals.
def lp(load1=F(0), load2=F(0), load3=F(300), limit=F(120)):
    total = load1 + load2 + load3
    candidates = [F(0), F(400), total, total - 300, 3 * limit - total + 2 * load1 + load2]
    feasible = []
    for g1 in candidates:
        g2 = total - g1
        if (
            0 <= g1 <= 400
            and 0 <= g2 <= 300
            and F(2, 3) * (g1 - load1) + F(1, 3) * (g2 - load2) <= limit
        ):
            feasible.append((20 * g1 + 45 * g2, g1, g2))
    return min(feasible)


cost, g1, g2 = lp()
ok("LP dispatch", (g1, g2) == (60, 240))
ok("LP cost", cost == 12000)
for label, kwargs, expected in [
    ("bus1", {"load1": F(1, 1000)}, 20),
    ("bus2", {"load2": F(1, 1000)}, 45),
    ("bus3", {"load3": F(300001, 1000)}, 70),
]:
    ok(label + " finite-difference LMP", (lp(**kwargs)[0] - cost) / F(1, 1000) == expected)
ok("constraint shadow price", (cost - lp(limit=F(120001, 1000))[0]) / F(1, 1000) == 75)
for label, a, b in [
    ("load", 300 * 70, 21000),
    ("rent", 21000 - 12000, 9000),
    ("dual rent", 75 * 120, 9000),
    ("FTR1", 100 * 50, 5000),
    ("FTR2", 80 * 25, 2000),
    ("excess", 9000 - 7000, 2000),
    ("one FTR net", 21000 - 5000, 16000),
    ("both FTR net", 21000 - 7000, 14000),
]:
    close("Ex1 " + label, a, b)
print(
    "Example 1: exact LP dispatch 60/240 MW; finite-difference LMPs 20/45/70; shadow price 75; rent and FTR credits pass"
)
# Example 2: commitment/price are inputs; replay cost, credit and allocations.
for label, a, b in [
    ("offer", 1000 + 200 + 20 * 50, 2200),
    ("revenue", 20 * 35, 700),
    ("credit", max(2200 - 700, 0), 1500),
    ("deviations", 14 + 6 + 6 + 4, 30),
    ("rate", 1500 / 30, 50),
    ("LSE1", 14 * 50, 700),
    ("LSE2", 6 * 50, 300),
    ("INC", 6 * 50, 300),
    ("generator", 4 * 50, 200),
    ("allocated", 700 + 300 + 300 + 200, 1500),
]:
    close("Ex2 " + label, a, b)
rounded("Ex2 reliability rate", 1500 / 358, 4.19)
print("Example 2: $2200 offer, $700 revenue, $1500 credit; $50/MWh and $4.19/MWh allocations pass")
# Example 3: retain unrounded amounts until display.
q = 16 * 101.92 + 8 * 67.62
for label, a, b in [
    ("on RT load", 104 * 0.98, 101.92),
    ("off RT load", 69 * 0.98, 67.62),
    ("on deviation", 101.92 - 100, 1.92),
    ("off deviation", 67.62 - 70, -2.38),
    ("on DA", 16 * 100 * 60, 96000),
    ("off DA", 8 * 70 * 35, 19600),
    ("on balancing", 16 * 1.92 * 70, 2150.4),
    ("off balancing", 8 * (-2.38) * 32, -609.28),
    ("load", q, 2171.68),
    ("DA total", 96000 + 19600, 115600),
    ("balancing total", 2150.4 - 609.28, 1541.12),
    ("energy", 115600 + 1541.12, 117141.12),
    ("all RT", 16 * 101.92 * 70 + 8 * 67.62 * 32, 131461.12),
    ("DA savings", 131461.12 - 117141.12, 14320),
    ("UCAP", 110 * 1.02 * 0.917, 102.8874),
    ("ancillary", 2 * q, 4343.36),
    ("abs deviation", 16 * 1.92 + 8 * 2.38, 49.76),
    ("deviation rate", 1.288 + 0.875, 2.163),
    ("FTR", 40 * 16 * 4 + 40 * 8 * 0.5, 2720),
]:
    close("Ex3 " + label, a, b)
v = [
    117141.12,
    110 * 1.02 * 0.917 * 329.17,
    115 * 60050.97 / 365,
    0.0233 * q,
    2 * q,
    1.471 * q + (1.288 + 0.875) * 49.76,
    -2720,
    -1.28 * q,
]
net = sum(v)
for label, a, b in [
    ("capacity", v[1], 33867.45),
    ("NITS", v[2], 18920.17),
    ("Schedule1A", v[3], 50.60),
    ("reliability", 1.471 * q, 3194.54),
    ("deviation", 2.163 * 49.76, 107.63),
    ("uplift", v[5], 3302.17),
    ("loss credit", -v[7], 2779.75),
    ("net", net, 172125.12),
    ("net per MWh", net / q, 79.26),
    ("cents per kWh", net / q / 10, 7.93),
    ("capacity plus NITS", v[1] + v[2], 52787.61),
    ("annual ticket saving", 1.02 * 0.917 * 329.17 * 365, 112378.34),
]:
    rounded("Ex3 " + label, a, b)
for i, (a, b, c) in enumerate(
    zip(
        v,
        [53.94, 15.60, 8.71, 0.02, 2, 1.52, -1.25, -1.28],
        [68.1, 19.7, 11, 0, 2.5, 1.9, -1.6, -1.6],
    )
):
    rounded(f"Ex3 per MWh {i}", a / q, b)
    rounded(f"Ex3 share {i}", a / net * 100, c, 1)
rounded("Ex3 capacity plus NITS share", (v[1] + v[2]) / net * 100, 30.7, 1)
print(
    "Example 3: net $172125.12 / $79.26 per MWh; all lines, shares, credits and $112378.34 annual ticket saving pass"
)
# Example 4: aggregate costs and derived ratios.
for label, a, b in [
    ("H1 2025 energy", 49.09 + 1.17 - 1.44 - 1.26 + 1.44 - 0.70 + 0.91, 49.21),
    ("H1 2026 energy", 73.65 + 2.11 - 3.13 - 2.85 + 2.80 - 1.28 + 1.38, 72.68),
    ("H1 2025 total", 49.21 + 6.39 + 18.82 + 1.74, 76.16),
    ("H1 2026 total", 72.68 + 19.61 + 19.88 + 2.33, 114.5),
    ("energy increase", 72.68 - 49.21, 23.47),
    ("capacity increase", 19.61 - 6.39, 13.22),
    ("transmission increase", 19.88 - 18.82, 1.06),
    ("total increase", 114.5 - 76.16, 38.34),
    ("returned per MWh", 3.13 + 2.85 + 1.28, 7.26),
    ("returned million", 1268 + 1153 + 517, 2938),
]:
    close("Ex4 " + label, a, b)
for a, b in zip([72.68, 19.61, 19.88, 2.33], [63.5, 17.1, 17.4, 2.0]):
    rounded("Ex4 share", a / 114.5 * 100, b, 1)
for a, b in zip([23.47, 13.22, 1.06], [61.2, 34.5, 2.8]):
    rounded("Ex4 increase share", a / 38.34 * 100, b, 1)
load = 7938 / 19.61
cost = 114.5 * load / 1000
rounded("opening increase", 38.34 / 76.16 * 100, 50.3, 1)
rounded("implied load", load, 404.8, 1)
rounded("implied cost billion", cost, 46.35)
rounded("billing ratio", 59.71 / cost, 1.288, 3)
rounded("billing gap billion", 59.71 - cost, 13.36)
rounded("misleading billing per MWh", 59.71 / load * 1000, 147.51)
print(
    "Example 4: both cost tables, increases/shares, 404.8 TWh, $46.35 billion, 1.288 ratio and $13.36 billion gap pass"
)
# Example 5: cost shares and tariff arithmetic.
for amount, share in zip([9.9, 3.6, 1.2, 0.2, 0.04], [66.0, 24.0, 8.0, 1.3, 0.3]):
    rounded("Ex5 share", amount / 15 * 100, share, 1)
close("Ex5 rounded components", 9.9 + 3.6 + 1.2 + 0.2 + 0.04, 14.94)
delivery = 3.24 + 1000 * 0.056898
rounded("Ex5 delivery", delivery, 60.14)
rounded("Ex5 refund", delivery - 1000 * 0.001801, 58.34)
rounded("Ex5 retail total", delivery + 1000 * 0.095, 155.14)
rounded("Ex5 wires share", delivery / (delivery + 95) * 100, 38.8, 1)
# FPL fixed charge/rates read from verification note18 and underlying note15.
fpl = 10.52 + 1000 * (0.07865 + 0.02893 + 0.00148 + 0.00052 + 0.00345 + 0.00995)
rounded("Ex5 FPL pretax", fpl, 133.50)
rounded("Ex5 FPL fuel", 1000 * 0.02893, 28.93)
print(
    "Example 5: ISO-NE shares and $14.94 billion sum; AEP $60.14/$58.34/$155.14 and 38.8% wires; FPL $133.50/$28.93 pass"
)
# Example 6: use Decimal so the 4.725-cent energy tie is explicit, half-even ->4.72.
v = [
    D(".874") * 45 * D("1.05"),
    D("2.5") * D("1.02") * D(".917") * D("329.17") * 365 / 12 / 1000,
    D(".874") * 2,
    D(".874") * D(".0233"),
    D(".874") * D("5.14"),
]
supply = sum(v)
tx = D("2") * D("60050.97") / 12 / 1000
total = supply + tx
for i, (a, b, c) in enumerate(
    zip(v, [41.30, 23.41, 1.75, 0.02, 4.49], [4.72, 2.68, 0.20, 0.00, 0.51])
):
    rounded(f"Ex6 charge {i}", a, b)
    rounded(f"Ex6 cents {i}", a / D(".874") / 10, c)
for label, a, b in [
    ("supply", supply, 70.97),
    ("supply cents", supply / D(".874") / 10, 8.12),
    ("NITS", tx, 10.01),
    ("NITS cents", tx / D(".874") / 10, 1.15),
    ("total", total, 80.98),
    ("total cents", total / D(".874") / 10, 9.27),
]:
    rounded("Ex6 " + label, a, b)
rounded("Ex6 capacity share", v[1] / total * 100, 28.9, 1)
print(
    "Example 6: all dollar/cent lines, $70.97 supply, $80.98 total and 28.9% capacity pass; energy exact tie rounds half-even"
)
# Warning box, unit conversion and quiz calculations (including distractors).
rounded("credits / congestion", 2421 / 3539.7 * 100, 68.4, 1)
rounded("Fern share", 805 / 1132.5 * 100, 71.1, 1)
for lf, expected in [(1, 12.73), (0.6, 21.22), (0.5, 25.46)]:
    rounded("capacity LF rate", 0.9401 * 325 * 365 / (8760 * lf), expected)
close("PJM cents", 114.5 / 10, 11.45)
close("Q1 derated", 1060 * 0.98, 1038.8)
close("Q1 correct", 1000 * 52 + 38.8 * 60.25, 54337.7)
for a, b in [(1000 * 52 + 60 * 60.25, 55615), (1038.8 * 52, 54017.6), (1038.8 * 60.25, 62587.7)]:
    close("Q1 distractor", a, b)
rounded("Q2 distractor multiply LF", 0.9401 * 325 * 365 / 8760 * 0.5, 6.37)
rounded("Q3 wrong revenue allocation", 700 / 30 * 14, 326.67)
rounded("Q3 wrong cost allocation", 2200 / 30 * 14, 1026.67)
rounded("Q5 exact allocation", 7500 * 9000 / 10500, 6428.57)
rounded("Q5 other allocation", 3000 * 9000 / 10500, 2571.43)
rounded("Q5 displayed ratio", 9000 / 10500, 0.8571, 4)
close("Q5 inherited rounded intermediate literal product", 7500 * 0.8571, 6428.25)
print(
    "Quiz/warnings: all answer amounts and numeric distractor explanations pass using full precision; quiz5 printed rounded-intermediate multiplication differs by $0.32"
)
print("TOTAL", checks, "checks passed")
print("Math types:", Counter(t for t, c in mats(bt)))
for label, s in [("source", tr), ("draft", en), ("sources block", rawt)]:
    print(label, "sha256", hashlib.sha256(s.encode()).hexdigest())
```

## Final replay and input hashes

Re-executed the verification program extracted directly from this report: 204 checks passed. Rendered every actual parser math token with the repository's pinned KaTeX `renderToString(..., {throwOnError:true})`: 98 expressions passed.

- `AGENTS.md`: `98dea98aaade41b20cf4bec6d760a9cefed1a8dd1a592b509afe07dd2e9addc9`
- `docs/dashboard.md`: `924f24bcc29b573848dbe54f0bfa7a0b6b2308b81d133b216eafe948e342978f`
- `dashboard/content/tracks.yaml`: `51e36d721d77fb1f3970a540626b5a56a8c08710121135066b41489f00b4e82c`
- `data/research_notes/wholesale-design.md`: `72c348161b8b9e397dd4d368616e0c789b2b01ad38ab109979046619863a2a12`
- `data/research_notes/regional-markets.md`: `5bf843522904c738706e50a5334335d6b431e01ed308049092759686fa247236`
- `data/research_notes/grid-fundamentals.md`: `370efae22ee38eccc7cd897f4b388675959bb540de059a892348af1506278494`
- `data/research_notes/EPTR benzeri ABD veri sistemleri/07-verification.md`: `4bf1bca1c6b1ba0aeeacf1438be3229cccbe9f3b74cff7bd2586a023929dc5f7`
- `data/research_notes/EPTR benzeri ABD veri sistemleri/17-verification-calc-a.md`: `b7fe08ccd6a9debe38b81b0133410294d4b0f1158ffa1c86d468501e1b7f2435`
- `data/research_notes/EPTR benzeri ABD veri sistemleri/18-verification-calc-b.md`: `a9476327b1bf45f772eb002733249910f8049afba7ea43689c3607f2da24a18a`
- `data/research_notes/EPTR benzeri ABD veri sistemleri/15-calc-utility-retail-policy.md`: `5cbd387d5808dc77c27d8fbbdb6c36fe9519e54da74fafa4c962fdcd11b75fab`

Latest live task-session token_count rate_limits: 69.0% weekly usage, record timestamp 2026-11-01T23:29:58.952Z. This is below the assigned 80% stop threshold and leaves the requested reserve.
