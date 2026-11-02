> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Market-map English draft review record

Issue: #2. Draft only; no repository files were written, and no commit, push or publication was performed.

- Source: `/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market/dashboard/content/lessons/tr/piyasa-haritasi.md`
- Source SHA-256: `05e1f752304ee9785a6beaf75d620578dce333ea6f1a78cc5168c2566361e90b`
- Draft: [piyasa-haritasi English](../../../dashboard/content/lessons/en/piyasa-haritasi.md)
- Draft SHA-256: `b6e44cf03047535d7f267086d9016024c0163dbd9165b12ee71a2471005ea9db`
- Retained metadata: `id: piyasa-haritasi`, `track: gecis`, `minutes: 20`, `status: taslak`, `as_of: 2026-11-01`, `labs: []`.
- Latest observed weekly usage: 68% at 2026-11-01 23:28:09 UTC, from a live session `token_count` rate-limit record. The parent's stop threshold is 80%.

## Inputs read

Read the worktree's AGENTS.md, Languages and Lesson Shape in docs/dashboard.md, the complete Turkish lesson, its tracks.yaml entry, and the full humanizer skill. English terminology was checked against these named sections:

- `data/research_notes/regional-markets.md`: The common machinery; How each market pays for reliability; Market snapshots, with generation or supply mix where available.
- `vault/70 Field Guides/US Regional Markets Field Guide.md`: Seven markets buy reliability seven ways.
- `data/research_notes/EPTR benzeri ABD veri sistemleri/03-caiso-west.md`: complete WEIM/EDAM status and non-market West sections, including their limitations.
- `data/research_notes/EPTR benzeri ABD veri sistemleri/04-nyiso-isone-southeast.md`: complete Southeast/non-RTO section, including limitations.
- Relevant corrections in `07-verification.md`: ISO-NE cookies, EQR deadlines and exclusions, ICE products, BA counts, SEEM hourly publication.
- Relevant corrections and limits in `17-verification-calc-a.md`: LMP signs, load/generator settlement intervals, Capacity Balancing Ratio definition, post-RTC ERCOT uncertainty, CAISO access and ISO-NE interval conversion.
- Relevant corrections and limits in `18-verification-calc-b.md`: ISO-NE rate/ratio; PJM FRR and load-side calculations; ERCOT PNM; California RA and SPP deficiency limitations.

This was a translation and arithmetic replay, not a new primary-source audit. No browsing was needed to resolve the English wording. Historical statements retain the source's 2026-11-01 cutoff.

## Checks and results

Ran `uv run python` from the worktree using the real `kb.dashboard._parser` and `render_markdown`, plus Node with the vendored KaTeX. Successful final result:

- Same 87 ordered parser math tokens, including block/inline types and exact LaTeX content.
- All 972 numeric-token occurrences match as a multiset, with their original precision; all 57 ISO-date occurrences match.
- All 54 source records remain byte-identical, including Turkish titles/section descriptions where inherited.
- Five questions, four choices each; answers remain `[2, 2, 1, 1, 2]`. Choice order and numeric content match; questions and explanations preserve their numeric content.
- Same sequence of 24 opening/closing container markers, using the original `formul`, `ornek`, `veri`, `dikkat` identifiers.
- Retained identity/status/date/track/minutes/labs metadata. Title matches the existing English tracks.yaml title.
- Markdown renders with 15 headings and 39,203 HTML bytes; KaTeX renders all 87 math tokens with `throwOnError: true`.
- No Turkish prose labels were found in the math tokens. Formula labels were already English or symbolic and remain exact.
- Replayed 97 displayed arithmetic results, all within the source's displayed rounding precision. Coverage includes all conversion-table cells, seasonal products and weights, PJM cap/FPR calculations, five market examples, all-in prices, SEEM prices/benefits/scale, hub ratios and quiz arithmetic. Full-precision intermediate values reproduce the ISO-NE results.

The initial frontmatter-check helper split on unanchored `---` and encountered that sequence inside a source URL. The helper was corrected to use line-anchored YAML delimiters; both lesson files parse successfully. `uv` also reported an unrelated inherited VIRTUAL_ENV mismatch and correctly selected this worktree's environment.

No full repository suite or browser matrix was run for this external draft. Integration, complete project gates and browser review remain with the lead session.

## Deliberate editorial and formatting differences

English heading/title/body/quiz prose replaces Turkish. Table headers put percentages after the number (`60%`), and dates written as Turkish month names use English month names. The numeric spellings, ISO dates and precision are unchanged. Citation records retain their exact source bytes, so their Turkish descriptive text remains visible by design.

Used ordinary US terms such as self-supply, peak demand, firm purchases, load factor, rate case and capacity shortfall. The West section distinguishes BA responsibility, RTO membership and participation in WEIM/EDAM/Markets+; an EDAM participant does not thereby become a CAISO RTO member. No route or lab IDs changed; the source has no embedded calculator or explicit route links.

A final writing pass removed literal Turkish constructions such as a shared measuring ruler and a thin hub, replacing them with a common basis and a thinly traded hub. Dense tables, enumerated worked examples and bold example labels remain because they carry the source's reference structure. No new anecdotes, personal voice, claims or invented quotations were added.

## Inherited gaps and limits retained

- Source/access qualifications remain explicit: CAISO/NYISO DNS failure; SPP timeout; PJM/ERCOT 403; untested EQR download; fields obtained from documentation or gridstatus rather than live rows.
- EDAM dates, queue and BPA timing retain their secondary-source/open-summary limitations. The March Markets+ participant list is dated, not presented as newly checked. WEIM, EDAM, Markets+, SPP RTO West and WRAP remain distinct.
- The generic energy settlement equation is a schematic. Audit A documents participant/interval differences and leaves ERCOT's post-2025-12-05 RTSPP and Load Zone details unconfirmed. The inherited lesson's ERCOT row must not be treated as a newly verified post-RTC rule.
- The generic PJM `R = L F` calculation is a regional requirement, not a complete RPM-only requirement or customer charge. Audit B specifies FRR subtraction and zonal scaling elsewhere. The old-price $1.89 example reproduces using the displayed F of 0.9401; the source does not supply the historical F for that delivery year.
- The source's timing of PJM's last two auctions differs from the English field guide's more detailed historical schedule. The translation preserves the Turkish source rather than silently reconciling them.
- MISO alternate-zone annual results reproduce if the other three seasonal prices match those displayed for Zones 1-7. The lesson does not list those zones' complete inputs. That is an arithmetic consistency check, not an independent auction-source check.
- ISO-NE's tariff/web-table conflict and unread rate filing remain explicit. The five-minute 5/60 performance conversion remains an interpretation. Replaying uses the unrounded balancing ratio; the displayed 0.7964 is only an intermediate approximation.
- California's hourly RA sketch still rests on a CPUC summary and omits storage treatment. SPP's current PRM and Attachment AA dollar formula remain unverified; 16 percent remains an assumption.
- The capacity table mixes delivery years and accreditation bases. The all-in/total-wholesale-cost distinction, ERCOT's absence of capacity, rounded ERCOT all-in gap and hypothetical/actual input labels remain explicit.
- CISO battery charging and 25 MW × 16 hour contract sizing remain inferences. Historical hub averages/medians and balance-gap statistics were preserved from the research, not recomputed from raw external files. Their ratios and the explicit worked subtractions were replayed.
- SEEM's size comes from an undated page with a 2022 footer. Hourly publication is reported by WRI; this task did not inspect the live feed. SEEM's thin volume is not equated to a regional clearing price.
- EQR exclusions and deferred XBRL-CSV deadlines remain visible. ICE's missing ERCOT North rows and peak-only/multi-day delivery limits remain visible.

## Reproduce fidelity and rendering checks

Run this block with `uv run python` from the worktree. It reads only the frozen source and draft.

```python
from pathlib import Path
from collections import Counter
import re, yaml, hashlib, json, subprocess
from kb.dashboard import _parser, render_markdown

root = Path("/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market")
a = (root / "dashboard/content/lessons/tr/piyasa-haritasi.md").read_text()
b = Path("/private/tmp/usa-english-drafts/piyasa-haritasi.md").read_text()


def read(s):
    m = re.fullmatch(r"---\n(.*?)\n---\n(.*)", s, re.S)
    return yaml.safe_load(m[1]), m[2]


def walk(ts):
    for t in ts:
        yield t
        yield from walk(t.children or [])


def maths(s):
    return [
        (t.type, t.content)
        for t in walk(_parser().parse(s, {"targets": {}}))
        if t.type.startswith("math_")
    ]


num = lambda s: Counter(re.findall(r"\d+(?:[,.]\d+)*", s))
fa, aa = read(a)
fb, bb = read(b)
assert (
    hashlib.sha256(a.encode()).hexdigest()
    == "05e1f752304ee9785a6beaf75d620578dce333ea6f1a78cc5168c2566361e90b"
)
assert (
    hashlib.sha256(b.encode()).hexdigest()
    == "b6e44cf03047535d7f267086d9016024c0163dbd9165b12ee71a2471005ea9db"
)
assert num(a) == num(b)
assert Counter(re.findall(r"\d{4}-\d{2}-\d{2}", a)) == Counter(re.findall(r"\d{4}-\d{2}-\d{2}", b))
assert maths(aa) == maths(bb)
assert a.split("sources:\n")[1].split("quiz:\n")[0] == b.split("sources:\n")[1].split("quiz:\n")[0]
assert all(fa[k] == fb[k] for k in ("id", "track", "minutes", "status", "as_of", "labs"))
assert re.findall(r"^:::(?: (\w+))?$", aa, re.M) == re.findall(r"^:::(?: (\w+))?$", bb, re.M)
assert len(fa["quiz"]) == len(fb["quiz"]) == 5
for x, y in zip(fa["quiz"], fb["quiz"]):
    assert x["answer"] == y["answer"]
    assert list(x) == list(y)
    assert len(x["choices"]) == len(y["choices"]) == 4
    for xx, yy in zip(x["choices"], y["choices"]):
        assert num(xx) == num(yy)
    for k in ("q", "why"):
        assert num(x[k]) == num(y[k])
r = render_markdown(bb, {})
assert len(r.headings) == 15 and len(r.html.encode()) == 39203
assert not any(re.search("[çğıöşüÇĞİÖŞÜ]", t) for _, t in maths(bb))
js = "const k=require(process.argv[1]);const ts=JSON.parse(require('fs').readFileSync(0,'utf8'));for(const [type,t] of ts)k.renderToString(t,{throwOnError:true,displayMode:type==='math_block'});console.log('KaTeX rendered '+ts.length+' tokens');"
p = subprocess.run(
    ["node", "-e", js, str(root / "dashboard/vendor/katex/katex.min.js")],
    input=json.dumps(maths(bb)),
    text=True,
    capture_output=True,
)
assert p.returncode == 0, p.stderr
print(p.stdout.strip())
print(
    "Fidelity PASS:",
    sum(num(a).values()),
    "numeric tokens;",
    len(maths(aa)),
    "math tokens;",
    len(fa["sources"]),
    "sources",
)
```

## Reproduce arithmetic replay

Run this block with `uv run python`. Tolerances are half a unit of the last displayed digit. Rounded source values remain unchanged.

```python
from math import ceil

results = []


def c(label, value, printed, tolerance):
    assert abs(value - printed) <= tolerance + 1e-10, (label, value, printed)
    results.append(label)


c("conversion", 12000 / 365, 32.8767, 0.00005)
rows = [
    ("PJM 2028/29", 325, False, 118.63, 22.57, 15.05),
    ("PJM 2029/30", 337.83, False, 123.31, 23.46, 15.64),
    ("MISO 1-7", 126.19, False, 46.06, 8.76, 5.84),
    ("MISO 8/10", 116.06, False, 42.36, 8.06, 5.37),
    ("NYC", 10.98, True, 131.76, 25.07, 16.71),
    ("NY other", 4.28, True, 51.36, 9.77, 6.51),
    ("ISO-NE", 3.58, True, 42.96, 8.17, 5.45),
]
for name, p, monthly, annual, lf60, lf90 in rows:
    z = p * 12000 / 365 if monthly else p
    c(name + " annual", z * 365 / 1000, annual, 0.005)
    c(name + " LF60", 365 * z / (8760 * 0.6), lf60, 0.005)
    c(name + " LF90", 365 * z / (8760 * 0.9), lf90, 0.005)
    if monthly:
        c(name + " daily", z, {"NYC": 360.99, "NY other": 140.71, "ISO-NE": 117.70}[name], 0.005)
c("PJM cap old", 256.75 / 0.79, 325, 0.005)
c("PJM cap new", 256.75 / 0.76, 337.83, 0.005)
prices, days = [424.3, 33.92, 35.97, 7.61], [92, 91, 90, 92]
prod = [p * d for p, d in zip(prices, days)]
for i, (value, shown) in enumerate(zip(prod, [39035.60, 3086.72, 3237.30, 700.12])):
    c("MISO season " + str(i), value, shown, 0.005)
c("MISO days", sum(days), 365, 0)
c("MISO dollars", sum(prod), 46059.74, 0.005)
c("MISO annual", sum(prod) / 365, 126.19, 0.005)
c("MISO summer share", prod[0] / sum(prod) * 100, 84.7, 0.05)
c("MISO simple mean", sum(prices) / 4, 125.45, 0.005)
for label, p, z in [("9", 412.1, 123.12), ("8/10", 384.1, 116.06)]:
    c("MISO conditional zone " + label, (p * 92 + sum(prod[1:])) / 365, z, 0.005)
a = 325 * 365 * 0.9401
c("PJM annual", a, 111519, 0.5)
for h, e, p in [(0.6, 5256, 21.22), (0.9, 7884, 14.15)]:
    c("PJM energy " + str(h), 8760 * h, e, 0)
    c("PJM cost " + str(h), a / e, p, 0.005)
c("PJM old price same F", 28.92 * 365 * 0.9401 / 5256, 1.89, 0.005)
c("PJM requirement", 165953.5 * 0.9401, 156013, 0.5)
p = 4.13 * (1.12 - 1.058) / 0.12
c("NY ICAP", p, 2.134, 0.0005)
c("NY UCAP", p / 0.65, 3.283, 0.0005)
c("NY ceiling crossing", (1.12 - 14.16 * 0.12 / 4.13) * 100, 70.9, 0.05)
b = 22300 / 28000
s = 300 * b
c("ISO-NE ratio", b, 0.7964, 0.00005)
c("ISO-NE share", s, 238.93, 0.005)
for w, pos, neg in [(3500, 29479, 69688), (9337, 78642, 185906)]:
    c("ISO-NE earn " + str(w), (340 - s) * 5 / 60 * w, pos, 0.5)
    c("ISO-NE outage " + str(w), s * 5 / 60 * w, neg, 0.5)
c("ISO-NE rate ratio", 9337 / 3500, 2.67, 0.005)
poc = 10 * 3.2
c("ERCOT POC", poc, 32, 0)
c("ERCOT PNM", sum(max(x - poc, 0) * 0.25 for x in [5000, 2500, 60, 25]), 1866, 0)
c("ERCOT trigger hours", 315000 / (5000 - poc), 63.4, 0.05)
c("ERCOT trigger intervals", ceil(315000 / (5000 - poc) / 0.25), 254, 0)
c("ERCOT actual percent", 79 / 315 * 100, 25.1, 0.05)
c("CAISO 18%", 973 * 1.18, 1148, 0.5)
c("CAISO 17%", 973 * 1.17, 1138, 0.5)
npd = 2000 - 100 + 40 - 60
c("SPP NPD", npd, 1880, 0)
c("SPP RAR", npd * 1.16, 2180.8, 0.0001)
c("SPP deficit", npd * 1.16 - 2110, 70.8, 0.0001)
c("All-in increment", (1e9 + 1e8 + 5e7) / 1e8, 11.5, 0.005)
c("All-in total", 40 + (1e9 + 1e8 + 5e7) / 1e8, 51.5, 0.005)
c("ERCOT all-in gap", 38 - 36.94, 1.06, 0.005)
c("SPP all-in gap", 33.85 - 32.78, 1.07, 0.005)
eep = (40 + 30) / 2 + 0.5 * (1 - 0.5)
c("SEEM price", eep, 35.25, 0)
c("SEEM energy", 4 * 0.25, 1, 0)
c("SEEM seller net", eep - 1, 34.25, 0)
c("SEEM seller gain", eep - 1 - 30, 4.25, 0)
c("SEEM buyer total", eep + 0.5, 35.75, 0)
c("SEEM buyer gain", 40 - eep - 0.5, 4.25, 0)
c("SEEM benefit", 40 - 30 - 1 - 0.5, 8.5, 0)
v = 1303000
c("SEEM average MW", v / 8760, 148.7, 0.05)
c("SEEM footprint percent", v / 8760 / 180000 * 100, 0.083, 0.0005)
c("SEEM ISO-NE percent", v / (117744 * 1000) * 100, 1.11, 0.005)
c("SEEM SPP percent", v / (300382 * 1000) * 100, 0.43, 0.005)
c("SOCO balance", 21761 - 2080, 19681, 0)
c("ICE spread", 55.2 - 27.83, 27.37, 0.005)
c("ICE volume ratio", 23731 / 4351, 5.45, 0.005)
c("ICE trade ratio", 46 / 7, 6.57, 0.005)
c("ICE block inference", 25 * 16, 400, 0)
c("Quiz NYC", 10.98 * 12000 / 365, 360.99, 0.005)
c("Quiz 30-day month", 10.98 * 1000 / 30, 366, 0)
c("Quiz month error", (366 / (10.98 * 12000 / 365) - 1) * 100, 1.4, 0.05)
c("Quiz NYC annual", 10.98 * 12, 131.76, 0.005)
c("Quiz LF50", 365 * 300 / (8760 * 0.5), 25, 0)
c("Quiz LF100", 365 * 300 / 8760, 12.5, 0)
q = (50 + 38) / 2 + 0.5 * (1.2 - 0.4)
c("Quiz SEEM price", q, 44.4, 0.0001)
c("Quiz SEEM seller net", q - 1.2, 43.2, 0.0001)
c("Quiz SEEM buyer total", q + 0.4, 44.8, 0.0001)
c("Quiz SEEM seller gain", q - 1.2 - 38, 5.2, 0.0001)
c("Quiz SEEM buyer gain", 50 - q - 0.4, 5.2, 0.0001)
c("Quiz SEEM benefit", 12 - 1.6, 10.4, 0.0001)
assert len(results) == 97
print("Arithmetic PASS:", len(results), "results")
```
