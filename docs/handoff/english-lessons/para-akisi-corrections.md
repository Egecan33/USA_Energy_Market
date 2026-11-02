> Historical preparation/review receipt, archived 2026-11-02. Hashes and statements below describe the reviewed temporary versions, before installation metadata. See the [integration receipt](README.md), [installed hashes](installed-manifest.json), and permanent replay commands there. Historical inline code snippets retain their original context and are not the installed replay entrypoints.

# Money-flow paired corrections — GitHub #25

Prepared 2026-11-02. Ownership is limited to these two corrected temporary lesson files and this receipt. No repository content, source data, metadata loader, build, commits, pushes or tracking issues were changed. Root owns integration and `source_metadata_lang`.

## Evidence and scope

Read the complete publication plan and independent [para-akisi-review.md](para-akisi-review.md), the original Turkish lesson and English draft/report, and the relevant calculation/verification sections in notes 14, 15, 17 and 18. The original input hashes match the independent review:

- TR `924b209a6607acd11a23abaedb9194ab63b885abc7c32fb10c16a15d0c684661`.
- EN `3b92c37c5428d1be95d827179bf232d1c6c32b7ad334f365419f46c1458ee0a6`.

Reopened [official PJM Manual 28](https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf) on 2026-11-02 and read §8.4.1–4 in context, printed pages 92–95 (PDF pages 93–96), plus §5.2.1's resource BOR paragraph on printed p.48 (PDF p.49). The posted cover and approval show Revision 104, effective **2026-03-01**; this is the same revision already cited by both lessons. No claim is made that unrelated tariffs were reaudited. M28's printed p.174 revision history also records the switch from FTR to ARR recipients in Revision 80, dated 2018-06-01.

The exact official funding logic checked was:

- §8.4.1: individual targets use DA congestion prices; holdings net at participant level.
- §8.4.2: DA implicit and explicit congestion charges plus the MISO/NYISO JOA DA value, less negative participant-net targets, form the available pool.
- §8.4.3: net negative targets are charged in full; positive net targets receive the initial hourly allocation. Shortfalls, surpluses and negative available funds have distinct handling.
- §8.4.4 stage 1 applies monthly excess and excess auction revenue to that month's FTR deficiencies; stage 2 applies remaining funds to prior-month deficiencies; stage 3 carries forward; stage 4 applies year-end excess to ARR deficiencies; stage 5 allocates remaining funds to positive-net ARR targets. Unpaid rights at year end invoke the separate transmission-rights uplift provision. The lesson remains a scoped teaching summary, not an implementation of this entire waterfall.

## Eight findings addressed

| Review finding | Paired correction | Evidence / arithmetic |
|---|---|---|
| 1. Wrong final recipient | PJM residual row now distinguishes FTR deficiency stages, ARR deficiencies and final surplus to ARR holders with net positive ARR targets. It says available surplus is applied, rather than guaranteeing sufficient funds. | Official M28 §8.4.4, printed pp.94–95, particularly stages 4–5; note14 lines 367–375 and note18 rights table. |
| 2. FTR expression overgeneralized | Keep the equation and restrict it explicitly to nonnegative DA rent, no JOA adjustment, no negative participant-net targets, one FTR per participant and initial hourly allocation. Define positive targets at participant-net hourly level; specify DA congestion prices. Quiz 5 carries the same assumptions. Remove the claim that the ratio establishes the cause of the gap; later allocations may change payments. | Official M28 §8.4.1–4. Counterexample from review: 9,000 minus negative target −1,500 yields 10,500 available, fully funding the positive 10,500 target; applying the simplified ratio outside scope would pay only 9,000. |
| 3. Other identities overgeneralized | Explicit lossless DA dispatch at binding limits and one-hour duration for the first three expressions; Example1 repeats the setting. BOR is labelled simplified offer-minus-energy-revenue; actual operating-segment calculation has DA/balancing values, earlier credits, reserves, MRNO and reactive adjustments. Quantity × LMP represents assumed energy revenue, with other offsets zero. Example2's commitment and price are inputs, not a solved commitment result; C produces 20 MWh in one hour. | Note17 lossless-duality and BOR checks; official M28 §5.2.1 printed p.48. Exact LP replay retains dispatch 60/240, LMP 20/45/70, shadow 75, rent 9,000. C cost 2,200, revenue 700, credit 1,500 and allocation 700 remain unchanged. |
| 4. Local LMP units absent | Add one row defining retail-expression LMP as $/kWh and the division by 1,000 from $/MWh. | Note15 Calculation9 explicitly defines local LMP in $/kWh. No change to the existing 874 kWh / 0.874 MWh example. |
| 5. Quiz 5 rounded-product false equality | Use 9,000/10,500 ≈ 0.8571 and compute 7,500×(9,000/10,500) ≈ 6,428.57, retaining full intermediate precision. Choices/order/answer stay fixed. | Exact Decimal replay gives 6,428.57; old literal 7,500×0.8571 gives 6,428.25. |
| 6. FPR missing from warning | State 2028/29 FPR 0.9401 and scaling factor 1 locally. | 0.9401×325×365/(8,760×LF) gives 12.73 at LF 1 and 21.22 at LF 0.6. Quiz 2 and formula already had these assumptions. |
| 7. Mixed geography and rounding | Explain Pennsylvania RPS plus AEP-zone transmission is a deliberate method example and establishes no actual household compliance charge. State nearest/ties-to-even display rounding and full-precision totals; retain 4.72. | Note15 explicitly discloses the mixture. Exact energy rate 4.725¢/kWh rounds half-even to 4.72 and half-up to 4.73. Monthly supply 70.97, transmission-inclusive total 80.98 and capacity share 28.9% stay unchanged. |
| 8. One-cent subtotal display | State that subtotals use unrounded amounts. | Unrounded capacity+NITS rounds to 52,787.61; displayed 33,867.45+18,920.17 sums to 52,787.62. Net 172,125.12 remains unchanged. |

Additional intentional parity clarification: Turkish Example 5 now calls the AEP Texas calculation an example using tariff inputs, matching the existing English qualification. Neither version claims to display a downloaded customer statement. No tariff input or amount changed.

## Preservation and formula/source comparison

- Both files retain `status: taslak` and `as_of: 2026-11-01`; both gain `updated: 2026-11-02`. The current primary manual confirmed an existing rule/revision and does not justify moving the whole lesson's knowledge date.
- All **18 display formulas are unchanged**. All original actual-parser math tokens remain in order. The only added math token is `$LMP$` for the local retail-unit definition: **99 identical paired tokens**, comprising 81 inline and 18 display tokens.
- The 36 source arrays match exactly across the corrected pair. The only changed source record is the existing M28 section locator: it now highlights §5.2.1 p.48 and §8.4.1–4 pp.92–95, while retaining the original broad §8.4 citation and every other section. Titles, URLs, source dates and all 35 other records are unchanged. No duplicate source was added. Turkish bibliography annotations remain intentional for root's language flag.
- Quiz question/choice order and answer indices remain `[1,3,1,2,0]`; choice values are byte-identical to their respective original versions. Quizzes 1–4 are untouched. Quiz 5's prompt/explanation receive only the documented assumptions/precision/cause/true-up changes.
- All unmodified market amounts and dated statements remain. Mon Power/monitor attributions, institutional-incentive inference, anonymous API 403, unread CAISO and RENA rules, private MSRS limits, missing residual details and geographic coverage gaps remain. No blanket primary-audit upgrade.

## Fresh focused verification

Executed the exact program below through `PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python -` in the source workspace. It replays the author's complete 204-check program once against originals and once against corrected files, then checks changes and structured metadata separately. Its inherited status strings mentioning 98 tokens/80 inline, or the inherited rounded-intermediate defect, are old generic print text; actual asserted content and the reported Counter below control. No dependencies were installed. The inherited VIRTUAL_ENV warning was ignored by uv, which used this worktree's existing environment.

```text
original: 204 original arithmetic/fidelity checks passed
corrected: 204 original arithmetic/fidelity checks passed
additional: 34 checks passed
parser tokens: Counter({'math_inline': 81, 'math_block': 18})
99 KaTeX expressions passed
tr 69bbc703deddaa56a27f169148eb6a8122cee9d386ca34289d27879bae9da2c6
en ef43c7b42998cc03e9d6679d1625b5d06e4ff8b7bdaeb1fcf4e511eeef3f0188
```

Original and changed arithmetic covers every worked example, quiz answer, distractor and load-factor warning in the saved replay. Parser comparisons use the actual `kb.dashboard._parser`, not a regex-only math extractor. KaTeX uses the repository's vendored runtime with errors enabled. No broad tests or dashboard build were run because integration is root's responsibility.

```python
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from collections import Counter
from decimal import Decimal as D, ROUND_HALF_EVEN, ROUND_HALF_UP
import re, yaml, json, subprocess, hashlib
from kb.dashboard import _parser

root = Path("/Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market")
folder = Path("/private/tmp/usa-english-drafts")
# Reuse the author's complete, saved replay of all six examples and all quizzes.
base = re.search(
    r"```python\n(.*?)\n```", (folder / "para-akisi-report.md").read_text(), re.S
).group(1)
for label in ("original", "corrected"):
    code = base
    if label == "corrected":
        code = code.replace(
            "tr=(root/'dashboard/content/lessons/tr/para-akisi.md').read_text()",
            "tr=Path('/private/tmp/usa-english-drafts/para-akisi.corrected.tr.md').read_text()",
        )
        code = code.replace(
            "en=Path('/private/tmp/usa-english-drafts/para-akisi.md').read_text()",
            "en=Path('/private/tmp/usa-english-drafts/para-akisi.corrected.en.md').read_text()",
        )
    out = StringIO()
    with redirect_stdout(out):
        exec(compile(code, label + " full replay", "exec"), {})
    result = out.getvalue()
    assert "TOTAL 204 checks passed" in result
    print(label + ": 204 original arithmetic/fidelity checks passed")
orig = [
    (root / "dashboard/content/lessons/tr/para-akisi.md").read_text(),
    (folder / "para-akisi.md").read_text(),
]
fixed = [
    (folder / "para-akisi.corrected.tr.md").read_text(),
    (folder / "para-akisi.corrected.en.md").read_text(),
]


def split(s):
    h, b = s[4:].split("\n---\n", 1)
    return yaml.safe_load(h), b


def maths(s):
    out = []

    def walk(ts):
        for t in ts:
            if t.type in ("math_inline", "math_block"):
                out.append((t.type, t.content))
            if t.children:
                walk(t.children)

    walk(_parser().parse(split(s)[1]))
    return out


checks = 0


def check(label, value):
    global checks
    assert value, label
    checks += 1


fm = [split(s)[0] for s in fixed]
check("identical paired actual-parser math", maths(fixed[0]) == maths(fixed[1]))
for i, (o, f) in enumerate(zip(orig, fixed)):
    mo, mf = split(o)[0], split(f)[0]
    check(
        f"{i} math sequence unchanged except local LMP definition",
        [m for m in maths(f) if m != ("math_inline", "LMP")]
        == [m for m in maths(o) if m != ("math_inline", "LMP")],
    )
    check(f"{i} exactly one added LMP token", len(maths(f)) == len(maths(o)) + 1)
    check(
        f"{i} stable core metadata",
        all(mo[k] == mf[k] for k in ("id", "track", "title", "minutes", "labs", "status", "as_of")),
    )
    check(f"{i} explicit editing date", str(mf["updated"]) == "2026-11-02")
    check(
        f"{i} draft and source date retained",
        mf["status"] == "taslak" and str(mf["as_of"]) == "2026-11-01",
    )
    check(f"{i}36 sources", len(mf["sources"]) == 36)
    check(
        f"{i}only M28 section locator changed",
        all(
            a == b if j != 4 else a["title"] == b["title"] and a["url"] == b["url"]
            for j, (a, b) in enumerate(zip(mo["sources"], mf["sources"]))
        ),
    )
    check(
        f"{i}quiz choices and answers stay in order",
        [(q["choices"], q["answer"]) for q in mo["quiz"]]
        == [(q["choices"], q["answer"]) for q in mf["quiz"]],
    )
    check(f"{i}quiz1-4 prose untouched", mo["quiz"][:4] == mf["quiz"][:4])
check("paired sources equal", fm[0]["sources"] == fm[1]["sources"])
check("answer sequence", [q["answer"] for q in fm[0]["quiz"]] == [1, 3, 1, 2, 0])
check("correct quiz5 amount", (D(7500) * D(9000) / D(10500)).quantize(D(".01")) == D("6428.57"))
check("old printed-product error reproduced", D(7500) * D(".8571") == D("6428.25"))
check("credits conserve pool", (D(7500) + D(3000)) * D(9000) / D(10500) == D(9000))
check("negative target adds funding", D(9000) - D(-1500) == D(10500))
check("counterexample fully funds target", D(9000) - D(-1500) - D(10500) == 0)
check("unscoped expression underpays counterexample", D(10500) * D(9000) / D(10500) == D(9000))
rate = D(".874") * 45 * D("1.05") / D(".874") / 10
check("exact energy rate", rate == D("4.725"))
check("half-even energy display", rate.quantize(D(".01"), rounding=ROUND_HALF_EVEN) == D("4.72"))
check("half-up comparison", rate.quantize(D(".01"), rounding=ROUND_HALF_UP) == D("4.73"))
cap = D(110) * D("1.02") * D(".917") * D("329.17")
nits = D(115) * D("60050.97") / 365
check("unrounded subtotal", (cap + nits).quantize(D(".01")) == D("52787.61"))
check(
    "displayed subtotal difference",
    cap.quantize(D(".01")) + nits.quantize(D(".01")) == D("52787.62"),
)
for lf, expected in [(D(1), "12.73"), (D(".6"), "21.22")]:
    check(
        "FPR warning " + str(lf),
        (D(".9401") * 325 * 365 / (8760 * lf)).quantize(D(".01")) == D(expected),
    )
print("additional:", checks, "checks passed")
math = maths(fixed[0])
print("parser tokens:", Counter(t for t, c in math))
js = "const fs=require('fs'),vm=require('vm'),c={};vm.runInNewContext(fs.readFileSync('dashboard/vendor/katex/katex.min.js','utf8'),c);const a=JSON.parse(fs.readFileSync(0,'utf8'));for(const t of a)c.katex.renderToString(t,{throwOnError:true,strict:false});console.log(a.length+' KaTeX expressions passed');"
print(
    subprocess.run(
        ["node", "-e", js],
        input=json.dumps([c for t, c in math]),
        text=True,
        capture_output=True,
        check=True,
    ).stdout.strip()
)
for lang, s in zip(("tr", "en"), fixed):
    print(lang, hashlib.sha256(s.encode()).hexdigest())
```

## Humanizer pass

Applied `humanizer` to changed prose. Final anti-AI question: what still sounds assembled? The necessary assumptions are dense, but each names a specific modelling limit. Rewrote generic ledger introductions and avoided promotional language or invented personal voice. Retained established US terms and the source's distinctions. The final changes keep a direct teaching tone in both languages.

## Paired diffs

### tr

```diff
--- /Users/egecanaktan/.codex/worktrees/4fde/USA_Energy_Market/dashboard/content/lessons/tr/para-akisi.md
+++ /private/tmp/usa-english-drafts/para-akisi.corrected.tr.md
@@ -5,6 +5,7 @@
 minutes: 15
 status: taslak
 as_of: 2026-11-01
+updated: 2026-11-02
 labs: []
 sources:
   - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 1"
@@ -21,7 +22,7 @@
     section: "s.961, 2025/26 FTR kârı, sahiplik ve %55.7 denkleşme"
   - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 104, effective 2026-03-01"
     url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
-    section: "§3.4, §3.8, §5.1-5.3, §8.2, §8.4, §9.4, §17.1"
+    section: "§3.4, §3.8, §5.1-5.3 (özellikle §5.2.1, s.48), §8.2, §8.4 (özellikle §8.4.1-8.4.4, s.92-95; beş aşamalı dağıtım), §9.4, §17.1"
   - title: "PJM Manual 27: Open Access Transmission Tariff Accounting, rev. 103, effective 2025-07-23"
     url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf"
     section: "§5.2.1-5.3"
@@ -132,10 +133,10 @@
     choices: ["Yükün maliyeti $147.51/MWh'dir, tablo eksiktir", "Faturalama ile maliyet aynı şeydir, fark yuvarlamadır", "Tablodan yaklaşık 404.8 TWh çıkar, maliyet yaklaşık $46.35 milyardır, faturalama bunun 1.288 katıdır ve yüke düşen maliyet değildir", "Faturalama yalnız enerjiyi kapsar"]
     answer: 2
     why: "7,938 / 19.61 yaklaşık 404.8 TWh verir. 114.50 × 404.8 TWh yaklaşık $46.35 milyardır. Faturalama settlement'tan geçen tüm tutardır, yüke düşen maliyetle aynı şey değildir. $147.51/MWh, faturalamayı yük MWh'sine bölmenin yanlış sonucudur."
-  - q: "Bir saatte PJM'de congestion kirası $9,000. Pozitif FTR target allocation toplamı $10,500. Senin target'ın $7,500. O saatte ne kadar credit alırsın?"
+  - q: "Bir saatte PJM'de DA congestion kirası $9,000. JOA düzeltmesi ve net negatif target yok; her sahibin tek FTR'si var. Pozitif target allocation toplamı $10,500, senin target'ın $7,500. İlk saatlik dağıtımda ne kadar credit alırsın?"
     choices: ["$6,428.57", "$7,500.00", "$9,000.00", "$2,571.43"]
     answer: 0
-    why: "Target toplamı kirayı aşınca PJM saat içinde oransal keser: 9,000 / 10,500 = 0.8571. 7,500 × 0.8571 = $6,428.57. $2,571.43 öteki sahibin payıdır. Şebekenin taşıyabileceğinden fazla FTR satmak bu eksikliği doğurur. PJM, Eylül 2026 için %88, 2026/27 yıl içi için %100 funding raporladı."
+    why: "Bu varsayımlarla ilk saatlik dağıtım oransaldır: 9,000 / 10,500 ≈ 0.8571. Ara sonucu yuvarlamadan 7,500 × (9,000 / 10,500) ≈ $6,428.57 bulunur. $2,571.43 öteki sahibin payıdır. Bu oran açığın nedenini göstermez; sonraki aylık ve planlama yılı dağıtımları ödemeyi değiştirebilir (Manual 28 §8.4.2-4). PJM, Eylül 2026 için %88, 2026/27 yıl içi için %100 funding raporladı."
 ---

 ABD toptan elektrik piyasasında faturanın neredeyse tamamını yük (load) öder. Para perakende müşteriden LSE'ye (load-serving entity, son tüketiciye elektrik sağlayan kuruluş), oradan RTO'ya (regional transmission organization, bölgesel piyasa ve şebeke işletmecisi), oradan üreticilere, kapasite satıcılarına, iletim sahiplerine ve hak sahiplerine akar. Bu dersin konusu dört büyük kalemdir: enerji, kapasite, iletim ve uplift. Önemi rakamda görünür. PJM'in bağımsız market monitor'ü 2026'nın ilk yarısında (H1 2026) toptan maliyeti $114.50/MWh olarak yazdı. Bir yıl önceki aynı dönemde bu sayı $76.16 idi. Artış %50.3'tür. Yalnız LMP'yi (locational marginal price, baraya özgü fiyat) izleyen biri, 2025-26'da hızla büyüyen kapasite ve congestion kalemlerini kaçırır.
@@ -227,7 +228,7 @@

 ### 2. RTO'nun dengesi

-RTO'da giren para çıkan paraya eşittir. Aşağıdaki hesaplar bu eşitliği kurar.
+RTO'nun defteri ödemeler ve iadelerle dengelenir. Aşağıdaki congestion eşitliği kayıpsız bir DA dispatch modeline aittir; bağlayıcı kısıtlar limitindedir. İlk üç ifade bir saat içindir: MW ile $/MWh çarpımlarında süre bir saattir. FTR credit formülü yalnız pozitif target'ı olan, her biri tek FTR tutan katılımcıların ilk saatlik dağıtımını gösterir. DA congestion kirası negatif değildir; MISO/NYISO Joint Operating Agreement (JOA) düzeltmesi ve net negatif target yoktur. Genel kural negatif target'ları tam borç yazar ve JOA düzeltmesini de havuza katar; aylık ve planlama yılı dağıtımları daha sonra gelir (Manual 28 Rev. 104, yürürlük 2026-03-01, §8.4.1-4).

 ::: formul
 $$CR_{h}=\sum_{n}\bigl(W_{n,h}-I_{n,h}\bigr)\pi^{C}_{n,h}=\sum_{k}\mu_{k,h}F^{\max}_{k}$$
@@ -245,21 +246,23 @@

 | Terim | Anlam | Birim | Kaynak |
 |---|---|---|---|
-| $CR_{h}$ | Congestion kirası | $ | Manual 28 §8.4 |
+| $CR_{h}$ | Basitleştirilmiş modelde DA congestion kirası | $ | Manual 28 §8.4 |
 | $W_{n,h}$, $I_{n,h}$ | Bara $n$'deki çekiş ve veriş | MWh | Manual 28 §8.2 |
-| $\pi^{C}_{n,h}$ | LMP'nin congestion bileşeni | $/MWh | Manual 28 §8.2 |
+| $\pi^{C}_{n,h}$ | DA LMP'nin congestion bileşeni | $/MWh | Manual 28 §8.2 |
 | $\mu_{k,h}$, $F^{\max}_{k}$ | Kısıtın gölge fiyatı ve limiti | $/MWh, MW | LP dualitesi |
 | $TA_{f,h}$ | FTR target allocation | $ | Manual 28 §8.4 |
 | $Q_{f}$ | FTR miktarı | MW | Manual 28 §8.4 |
-| $TA^{+}$ | Pozitif target allocation'lar | $ | Manual 28 §8.4 |
+| $TA^{+}$ | Katılımcıların pozitif net saatlik target allocation'ları | $ | Manual 28 §8.4 |
 | $Credit^{Loss}_{p,h}$ | Katılımcının kayıp iadesi | $ | Manual 28 §9.4 |
-| $Credit^{OR}_{u,d}$ | Operating reserve make-whole credit'i | $/gün | Manual 28 §5.1, §5.2.1 |
+| $Credit^{OR}_{u,d}$ | Basitleştirilmiş operating reserve make-whole credit'i | $/gün | Manual 28 §5.1, §5.2.1 |
 | $Offer_{u,h}$ | Start-up, no-load ve enerji teklifi | $ | Manual 28 §5.2.1 |
 | $q_{u,h}$, $\lambda_{u,h}$ | Ünitenin miktarı ve LMP'si | MWh, $/MWh | Manual 28 §5.2.1 |
 | $Load_{p,h}$, $Exports_{p,h}$ | Kayıp indirimli RT yük ve iletim ödeyen RT ihracat | MWh | Manual 28 §9.4 |
 | $TotalLossCharges_{h}$ | Saatin toplam kayıp bedeli | $ | Manual 28 §9.4 |
 | $Rate^{dev}_{r,d}$ | RTO, East ya da West için deviation uplift oranı | $/MWh | Manual 28 §5.3 |
 | $Credits^{dev}_{r,d}$, $Dev_{p,r,d}$ | Havuza giden credit'ler, katılımcının sapması | $, MWh | Manual 28 §5.3 |
+
+Make-whole ifadesi yalnız teklif maliyeti eksi enerji geliri modelidir. Gerçek PJM Balancing Operating Reserve hesabı işletim segmentlerine göre DA ve balancing değerlerini, önceki DA credit'ini, rezerv gelirlerini, Market Revenue Neutrality Offset (MRNO) ve reactive make-whole düzeltmelerini de içerir (Manual 28 §5.2.1, s.48). Burada miktar × LMP varsayılan enerji geliridir; önceki credit, rezerv geliri, MRNO ve reactive düzeltmeleri sıfırdır.

 Balancing credit'in sapmalara mı yoksa yük ve ihracata mı gideceğini PJM'in Balancing Operating Reserve Cost Analysis (BORCA) sınıflaması belirler. Uplift'in iç detayı `uplift-mantigi` ve `uplift-isolar` derslerinde, FTR ve ARR'ın içi `ftr-temelleri` ve `arr-fonlama` derslerindedir. Burada yalnız paranın yönünü izliyoruz.

@@ -300,6 +303,7 @@
 | $F_{TDU}$ | Sabit dağıtım bedelleri | $/ay | AEP Texas §6.1.1.1.1 |
 | $E$, $w_{j}$ | Aylık tüketim, her hacimsel dağıtım satırı | kWh, $/kWh | AEP Texas §6.1.1.4 |
 | $p_{supply}$ | Tedarik fiyatı | $/kWh | Notun yapısı, tarife değil |
+| $LMP$ | Bu formülde enerji fiyatı; $/MWh değerini 1,000'e böl | $/kWh | Aynı |
 | $LF_{loss}$, $A$, $S$ | Kayıp çarpanı, ancillary, Schedule 1A türü bedel | oran, $/kWh | Aynı |
 | $Cap$, $RPS$ | Aylık kapasite bedeli, uyum maliyeti | $ | Aynı |
 | $Taxes$ | Vergiler | $/ay | Eyalete göre |
@@ -321,7 +325,7 @@

 | Piyasa | Uplift adı ve 2025 tutarı | Kim karşılar | Kalan para |
 |---|---|---|---|
-| PJM | Operating reserve, $764.8 milyon | DA credit'i DA talep, decrement bid, up-to congestion çıkışı ve ihracat. Balancing credit'i sapmalar ya da RT yük artı ihracat | Genel residual satırı bulunamadı. FTR eksikliği saat içinde oransal, kalan yıl sonu FTR sahiplerine |
+| PJM | Operating reserve, $764.8 milyon | DA credit'i DA talep, decrement bid, up-to congestion çıkışı ve ihracat. Balancing credit'i sapmalar ya da RT yük artı ihracat | Genel residual satırı bulunamadı. Pozitif net FTR target'ları ilk saatlik dağıtımda eksik ödenebilir. Aylık ve planlama yılı aşamaları mevcut fazlayı önce FTR açıklarına, sonra ARR açıklarına ayırır; en son kalan ise net pozitif ARR target'ı olan ARR sahiplerine gider (Manual 28 §8.4.2-4) |
 | MISO | Revenue Sufficiency Guarantee (RSG), DA $47.8 milyon | DA RSG DA çekişleri, RT RSG üç grup | Revenue Neutrality Uplift (RNU), load ratio share |
 | NYISO | Bid Production Cost Guarantee ve Day-Ahead Margin Assurance, $81 milyon | Ayrıntı `uplift-isolar` dersinde | Rate Schedule 1 residual, Withdrawal Billing Units. Net congestion rent TO'lara |
 | ISO-NE | Net Commitment Period Compensation (NCPC), yaklaşık $0.04 milyar | Kredi kategorisine göre | FTR kirası aylık havuz |
@@ -332,7 +336,7 @@
 ## Örnek

 ::: ornek
-**Örnek 1: temsili. Congestion parası nereye gider.** Üç bara, eşit reaktans. G1 bara 1'de $20, en çok 400 MW. G2 bara 2'de $45, en çok 300 MW. Yük 300 MW bara 3'te. Hat 1-3 limiti 120 MW. Bara 3'e kaydırma faktörleri 2/3 ve 1/3. Doğrusal program kodda çözüldü.
+**Örnek 1: temsili. Congestion parası nereye gider.** Bir saatlik kayıpsız DA modeli. Üç bara, eşit reaktans. G1 bara 1'de $20, en çok 400 MW. G2 bara 2'de $45, en çok 300 MW. Yük 300 MW bara 3'te. Hat 1-3 limiti 120 MW. Bara 3'e kaydırma faktörleri 2/3 ve 1/3. Doğrusal program kodda çözüldü.

 1. Dağıtım: G1 60 MW, G2 240 MW. Kısıtın gölge fiyatı $\mu$ = $75/MWh.
 2. LMP: bara 1 $20, bara 2 $45, bara 3 $70.
@@ -350,7 +354,7 @@
 :::

 ::: ornek
-**Örnek 2: temsili. Uplift parası.** Üç ünite dört saat çalışır. RT talebi gün öncesinden yüksek gelir. RTO, C ünitesini 3. saatte minimum 20 MW ile çalıştırır. LMP $35'te kalır, çünkü marjinal ünite B'dir.
+**Örnek 2: temsili. Uplift parası.** Üç üniteli dört saatlik bir senaryo varsayalım. RT talebi gün öncesinden yüksek gelir. C ünitesinin 3. saatte minimum 20 MW ile çalıştırıldığını ve B marjinal olduğu için LMP'nin $35 kaldığını girdi olarak alıyoruz. Diğer teklifler ve saatlik yükler verilmediğinden bu çalışma kararını veya fiyatı yeniden çözemeyiz. Hesap, C'nin o bir saatlik 20 MWh üretimini, aşağıdaki toplam teklif maliyetini ve yalnız enerji gelirini kullanır; diğer make-whole düzeltmeleri sıfırdır.

 1. C'nin maliyeti: start 1,000 + no-load 200 + 20 × 50 = $2,200.
 2. C'nin piyasa geliri: 20 × 35 = $700.
@@ -402,7 +406,7 @@
 | Kayıp iadesi | −2,779.75 | −1.28 | −%1.6 | LSE'ye döner |
 | **Net** | **172,125.12** | **79.26** | **%100.0** | |

-$79.26/MWh, 7.93¢/kWh eder. Kapasite ve NITS toplamı $52,787.61, yani net defterin %30.7'si. Bu bölüm o günün tüketimiyle değişmez. Bir MW daha küçük capacity ticket yılda 1.02 × 0.917 × 329.17 × 365 = $112,378.34 kazandırır. Uplift satırı H1 2026 ortalamasını kullanır ve bu dönem Fern'i içerir.
+$79.26/MWh, 7.93¢/kWh eder. Kapasite ve NITS toplamı $52,787.61, yani net defterin %30.7'si. Toplamlar yuvarlanmamış tutarlardan hesaplanır; gösterilen iki yuvarlanmış satırın toplamı bir cent farklıdır. Bu bölüm o günün tüketimiyle değişmez. Bir MW daha küçük capacity ticket yılda 1.02 × 0.917 × 329.17 × 365 = $112,378.34 kazandırır. Uplift satırı H1 2026 ortalamasını kullanır ve bu dönem Fern'i içerir.
 :::

 ::: ornek
@@ -446,11 +450,11 @@

 Toptandan perakendeye inince oran değişir. 2016-2025 arasında ISO-NE piyasa fiyatları New England konut oranının ortalama %30'u, yatırımcı sahipli şirketlerin default service tedariki %44'üdür. Default service oranları ileri enerji ve kapasite fiyatlarının 2016-2025'te %16, 2023-2025'te %26 üstündedir. Monitör bunun muhtemelen tedarikçi risk primi ve sıkı RFP kurallarından geldiğini yazar.

-Kablo tarafında gerçek bir fatura: AEP Texas Central konut müşterisi, 1,000 kWh, yalnız teslimat. 3.24 + 1,000 × 0.056898 = $60.14. TC-3 Refund hâlâ işliyorsa $58.34. Temsili 9.5¢ enerjiyle fatura $155.14 olur, wires payı %38.8'dir. Dikey bütünleşik karşılığı FPL: 1,000 kWh'de vergiler öncesi $133.50, yakıt satırı $28.93 (2026-01-01 tarifesi).
+Kablo tarafında tarife girdileriyle hesaplanan örnek: AEP Texas Central konut müşterisi, 1,000 kWh, yalnız teslimat. 3.24 + 1,000 × 0.056898 = $60.14. TC-3 Refund hâlâ işliyorsa $58.34. Temsili 9.5¢ enerjiyle fatura $155.14 olur, wires payı %38.8'dir. Dikey bütünleşik karşılığı FPL: 1,000 kWh'de vergiler öncesi $133.50, yakıt satırı $28.93 (2026-01-01 tarifesi).
 :::

 ::: ornek
-**Örnek 6: temsili. Bir hanenin toptan yığını.** 874 kWh, AEP zone. Enerji ve ancillary temsilidir, kapasite ve NITS oranları gerçektir. Capacity ticket 2.5 kW, network payı 2.0 kW, RPS Pennsylvania'nın $5.14/MWh değeridir. Yöntemi gösterir, gerçek fatura değildir.
+**Örnek 6: temsili. Bir hanenin toptan yığını.** 874 kWh, AEP zone. Enerji ve ancillary temsilidir, kapasite ve NITS oranları gerçektir. Capacity ticket 2.5 kW, network payı 2.0 kW, RPS Pennsylvania'nın $5.14/MWh değeridir. Bu örnek yöntemi göstermek için Pennsylvania RPS maliyetini AEP zone iletim oranıyla birleştirir; bir AEP zone hanesine uygulanacak uyum bedelini veya gerçek bir faturayı göstermez. Tutarlar ve toplamlar tam hassasiyetle hesaplanır, gösterimde en yakın değere ve eşit uzaklıkta çift haneye yuvarlanır (half-even). Bu yüzden tam 4.725¢/kWh olan enerji oranı 4.72 gösterilir.

 | Satır | Hesap | $/ay | ¢/kWh |
 |---|---:|---:|---:|
@@ -472,7 +476,7 @@
 - **Faturalama maliyet değildir.** $59.71 milyar RTO'dan geçen toplam tutardır. Yük MWh'sine bölersen $147.51/MWh gibi yanlış bir sayı bulursun.
 - **BRA değeri yükün faturası değildir.** $16.4 milyar temizlenen MW × fiyattır. PJM'in kendi ifadesiyle bu tutar "does not equate to a total cost to load", çünkü self-supply ve bilateral hedge bu fiyata maruz değildir. Aynı sebeple Örnek 3 gibi bir defter, hedge'li bir LSE'nin gerçek ekonomisini vermez.
 - **Brüt congestion net yük maliyeti değildir, ama tamamı da geri dönmez.** PJM H1 2026'da ARR ve FTR credit'leri $2,421 milyon, congestion $3,539.7 milyondur. Bu oran %68.4 eder, ama iki farklı satırın kaba bölümüdür. Monitörün ölçüsü planlama yılı bazında 2025/26 için %55.7'dir ve monitör bunu yetersiz bulur.
-- **Sistem $/MWh ortalaması senin sayın değildir.** Kapasite MW ile işler. $325/MW-gün, %100 yük faktöründe $12.73/MWh, %60'ta $21.22/MWh eder.
+- **Sistem $/MWh ortalaması senin sayın değildir.** Kapasite MW ile işler. 2028/29 FPR 0.9401 ve scaling factor 1 varsayımıyla $325/MW-gün, %100 yük faktöründe $12.73/MWh, %60'ta $21.22/MWh eder.
 - **Küçük uplift satırı sakin demek değildir.** PJM'de Fern on günde $805 milyon uplift yazdı. Bu, H1 2026 toplamının %71.1'idir ve $247 milyonu 51 ComEd ünitesine gitti. Ortalama oran bu sıçramayı gizler.
 :::

```

### en

```diff
--- /private/tmp/usa-english-drafts/para-akisi.md
+++ /private/tmp/usa-english-drafts/para-akisi.corrected.en.md
@@ -5,6 +5,7 @@
 minutes: 15
 status: taslak
 as_of: 2026-11-01
+updated: 2026-11-02
 labs: []
 sources:
   - title: "Monitoring Analytics, PJM State of the Market Q2 2026, Section 1"
@@ -21,7 +22,7 @@
     section: "s.961, 2025/26 FTR kârı, sahiplik ve %55.7 denkleşme"
   - title: "PJM Manual 28: Operating Agreement Accounting, Rev. 104, effective 2026-03-01"
     url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m28.pdf"
-    section: "§3.4, §3.8, §5.1-5.3, §8.2, §8.4, §9.4, §17.1"
+    section: "§3.4, §3.8, §5.1-5.3 (özellikle §5.2.1, s.48), §8.2, §8.4 (özellikle §8.4.1-8.4.4, s.92-95; beş aşamalı dağıtım), §9.4, §17.1"
   - title: "PJM Manual 27: Open Access Transmission Tariff Accounting, rev. 103, effective 2025-07-23"
     url: "https://www.pjm.com/-/media/DotCom/documents/manuals/m27.pdf"
     section: "§5.2.1-5.3"
@@ -132,10 +133,10 @@
     choices: ["Load cost is $147.51/MWh; the table is incomplete", "Billing and cost are the same; the difference is rounding", "The table implies about 404.8 TWh and about $46.35 billion of cost; billing is 1.288 times that amount and is not cost to load", "Billing covers energy only"]
     answer: 2
     why: "7,938 / 19.61 gives about 404.8 TWh. 114.50 × 404.8 TWh gives about $46.35 billion. Billing is the total amount passing through settlement and differs from cost to load. $147.51/MWh is the misleading result of dividing billing by load MWh."
-  - q: "PJM collects $9,000 of congestion rent in an hour. Positive FTR target allocations total $10,500. Your target is $7,500. What credit do you receive for that hour?"
+  - q: "PJM collects $9,000 of DA congestion rent in an hour. Assume no JOA adjustment, no net negative targets and one FTR per holder. Positive target allocations total $10,500 and your target is $7,500. What credit do you receive in the initial hourly allocation?"
     choices: ["$6,428.57", "$7,500.00", "$9,000.00", "$2,571.43"]
     answer: 0
-    why: "When total targets exceed rent, PJM prorates the hourly credits: 9,000 / 10,500 = 0.8571. 7,500 × 0.8571 = $6,428.57. $2,571.43 is the other holder's share. Selling more FTRs than the network can support creates this shortfall. PJM reported 88% funding for September 2026 and 100% for the 2026/27 planning year to date."
+    why: "Under these assumptions, the initial hourly allocation is prorated: 9,000 / 10,500 ≈ 0.8571. Retaining full precision gives 7,500 × (9,000 / 10,500) ≈ $6,428.57. $2,571.43 is the other holder's share. The ratio does not identify the cause of the gap; later monthly and planning-year allocations can change the payment (Manual 28 §8.4.2-4). PJM reported 88% funding for September 2026 and 100% for the 2026/27 planning year to date."
 ---

 Load pays almost the entire bill in US wholesale electricity markets. Money flows from the retail customer to the load-serving entity (LSE), then to the regional transmission organization (RTO), and from there to generators, capacity sellers, transmission owners and rights holders. This lesson follows four large charges: energy, capacity, transmission and uplift. PJM's independent market monitor reported a wholesale cost of $114.50/MWh for the first half of 2026 (H1 2026), against $76.16 a year earlier, an increase of 50.3%. Watching only the locational marginal price (LMP) misses the capacity and congestion charges that grew rapidly in 2025-26.
@@ -227,7 +228,7 @@

 ### 2. The RTO balance

-Money into the RTO equals money out. These formulas account for the payments and credits.
+Payments and credits balance the RTO's ledger. The congestion identity below describes a lossless DA dispatch model with binding constraints at their limits. The first three expressions cover one hour: each MW × $/MWh product includes a one-hour duration. The FTR credit formula covers only the initial hourly allocation to participants with positive targets, each holding one FTR. DA congestion rent is nonnegative; there is no MISO/NYISO Joint Operating Agreement (JOA) adjustment or net negative target. The general rule charges negative targets in full and includes the JOA adjustment in the pool; monthly and planning-year allocations follow (Manual 28 Rev. 104, effective 2026-03-01, §8.4.1-4).

 ::: formul
 $$CR_{h}=\sum_{n}\bigl(W_{n,h}-I_{n,h}\bigr)\pi^{C}_{n,h}=\sum_{k}\mu_{k,h}F^{\max}_{k}$$
@@ -245,21 +246,23 @@

 | Term | Meaning | Unit | Source |
 |---|---|---|---|
-| $CR_{h}$ | Congestion rent | $ | Manual 28 §8.4 |
+| $CR_{h}$ | DA congestion rent in the simplified model | $ | Manual 28 §8.4 |
 | $W_{n,h}$, $I_{n,h}$ | Withdrawals and injections at bus $n$ | MWh | Manual 28 §8.2 |
-| $\pi^{C}_{n,h}$ | LMP congestion component | $/MWh | Manual 28 §8.2 |
+| $\pi^{C}_{n,h}$ | DA LMP congestion component | $/MWh | Manual 28 §8.2 |
 | $\mu_{k,h}$, $F^{\max}_{k}$ | Constraint shadow price and limit | $/MWh, MW | LP duality |
 | $TA_{f,h}$ | FTR target allocation | $ | Manual 28 §8.4 |
 | $Q_{f}$ | FTR quantity | MW | Manual 28 §8.4 |
-| $TA^{+}$ | Positive target allocations | $ | Manual 28 §8.4 |
+| $TA^{+}$ | Participants' positive net hourly target allocations | $ | Manual 28 §8.4 |
 | $Credit^{Loss}_{p,h}$ | Participant's loss credit | $ | Manual 28 §9.4 |
-| $Credit^{OR}_{u,d}$ | Operating reserve make-whole credit | $/day | Manual 28 §5.1, §5.2.1 |
+| $Credit^{OR}_{u,d}$ | Simplified operating reserve make-whole credit | $/day | Manual 28 §5.1, §5.2.1 |
 | $Offer_{u,h}$ | Start-up, no-load and energy offer | $ | Manual 28 §5.2.1 |
 | $q_{u,h}$, $\lambda_{u,h}$ | Unit's quantity and LMP | MWh, $/MWh | Manual 28 §5.2.1 |
 | $Load_{p,h}$, $Exports_{p,h}$ | Loss-de-rated RT load and RT exports paying transmission charges | MWh | Manual 28 §9.4 |
 | $TotalLossCharges_{h}$ | Total hourly loss charges | $ | Manual 28 §9.4 |
 | $Rate^{dev}_{r,d}$ | Deviation uplift rate for RTO, East or West | $/MWh | Manual 28 §5.3 |
 | $Credits^{dev}_{r,d}$, $Dev_{p,r,d}$ | Credits assigned to the pool, participant's deviation | $, MWh | Manual 28 §5.3 |
+
+The make-whole expression uses only offered cost minus energy revenue. PJM's actual Balancing Operating Reserve calculation works by operating segment and also accounts for DA and balancing values, earlier DA credits, reserve revenues, Market Revenue Neutrality Offsets (MRNO) and reactive make-whole adjustments (Manual 28 §5.2.1, p.48). Here quantity × LMP is the assumed energy revenue; earlier credits, reserve revenues, MRNO and reactive adjustments are zero.

 PJM's Balancing Operating Reserve Cost Analysis (BORCA) classification determines whether a balancing credit is charged to deviations or to load and exports. The `uplift-mantigi` and `uplift-isolar` lessons cover uplift in detail; `ftr-temelleri` and `arr-fonlama` cover FTRs and ARRs. This lesson follows the money.

@@ -300,6 +303,7 @@
 | $F_{TDU}$ | Fixed delivery charges | $/month | AEP Texas §6.1.1.1.1 |
 | $E$, $w_{j}$ | Monthly consumption, each volumetric delivery charge | kWh, $/kWh | AEP Texas §6.1.1.4 |
 | $p_{supply}$ | Supply price | $/kWh | Structure from the research note, not a tariff |
+| $LMP$ | Energy price in this formula; divide a $/MWh value by 1,000 | $/kWh | Same |
 | $LF_{loss}$, $A$, $S$ | Loss multiplier, ancillary services, Schedule 1A-type charge | ratio, $/kWh | Same |
 | $Cap$, $RPS$ | Monthly capacity charge, compliance cost | $ | Same |
 | $Taxes$ | Taxes | $/month | Varies by state |
@@ -321,7 +325,7 @@

 | Market | Uplift name and 2025 amount | Who pays | Residual revenue |
 |---|---|---|---|
-| PJM | Operating reserve, $764.8 million | DA credits: DA demand, decrement bids, up-to congestion withdrawals and exports. Balancing credits: deviations or RT load plus exports | No general residual line was found. Hourly FTR shortfalls are prorated; year-end surplus goes to FTR holders |
+| PJM | Operating reserve, $764.8 million | DA credits: DA demand, decrement bids, up-to congestion withdrawals and exports. Balancing credits: deviations or RT load plus exports | No general residual line was found. Positive net FTR targets can be underpaid in the initial hourly allocation. Monthly and planning-year stages apply available surplus to FTR deficiencies, then ARR deficiencies; the final surplus goes to ARR holders with net positive ARR targets (Manual 28 §8.4.2-4) |
 | MISO | Revenue Sufficiency Guarantee (RSG), DA $47.8 million | DA RSG: DA withdrawals; RT RSG: three groups | Revenue Neutrality Uplift (RNU), load ratio share |
 | NYISO | Bid Production Cost Guarantee and Day-Ahead Margin Assurance, $81 million | See `uplift-isolar` | Rate Schedule 1 residual, Withdrawal Billing Units. Net congestion rent goes to transmission owners |
 | ISO-NE | Net Commitment Period Compensation (NCPC), about $0.04 billion | By credit category | Monthly FTR rent pool |
@@ -332,7 +336,7 @@
 ## Worked examples

 ::: ornek
-**Example 1: illustrative. Where congestion revenue goes.** Three buses with equal reactance. G1 at bus 1 offers $20, up to 400 MW. G2 at bus 2 offers $45, up to 300 MW. Load is 300 MW at bus 3. Line 1-3 has a 120 MW limit. Shift factors to bus 3 are 2/3 and 1/3. The linear program was solved in code.
+**Example 1: illustrative. Where congestion revenue goes.** A one-hour lossless DA model. Three buses with equal reactance. G1 at bus 1 offers $20, up to 400 MW. G2 at bus 2 offers $45, up to 300 MW. Load is 300 MW at bus 3. Line 1-3 has a 120 MW limit. Shift factors to bus 3 are 2/3 and 1/3. The linear program was solved in code.

 1. Dispatch: G1 60 MW, G2 240 MW. The constraint shadow price is $\mu$ = $75/MWh.
 2. LMP: bus 1 $20, bus 2 $45, bus 3 $70.
@@ -350,7 +354,7 @@
 :::

 ::: ornek
-**Example 2: illustrative. Uplift payments.** Three units operate over four hours. RT demand exceeds the day-ahead forecast. The RTO commits unit C in hour 3 at its 20 MW minimum. LMP stays at $35 because unit B is marginal.
+**Example 2: illustrative. Uplift payments.** Assume a four-hour scenario with three units. RT demand exceeds the day-ahead forecast. Take C's commitment in hour 3 at its 20 MW minimum and an LMP of $35 with B marginal as inputs. Other offers and hourly loads are not given, so we cannot independently solve the commitment or price. The calculation uses C's 20 MWh in that one hour, its total offered cost below and energy revenue alone; other make-whole adjustments are zero.

 1. C's cost: start 1,000 + no-load 200 + 20 × 50 = $2,200.
 2. C's market revenue: 20 × 35 = $700.
@@ -402,7 +406,7 @@
 | Loss credit | −2,779.75 | −1.28 | −1.6% | Returned to the LSE |
 | **Net** | **172,125.12** | **79.26** | **100.0%** | |

-$79.26/MWh equals 7.93¢/kWh. Capacity and NITS total $52,787.61, or 30.7% of the net ledger. This portion does not vary with that day's consumption. Reducing the capacity ticket by one MW saves 1.02 × 0.917 × 329.17 × 365 = $112,378.34 a year. The uplift line uses the H1 2026 average, which includes Fern.
+$79.26/MWh equals 7.93¢/kWh. Capacity and NITS total $52,787.61, or 30.7% of the net ledger. Totals use unrounded amounts; adding the two displayed rounded lines differs by one cent. This portion does not vary with that day's consumption. Reducing the capacity ticket by one MW saves 1.02 × 0.917 × 329.17 × 365 = $112,378.34 a year. The uplift line uses the H1 2026 average, which includes Fern.
 :::

 ::: ornek
@@ -450,7 +454,7 @@
 :::

 ::: ornek
-**Example 6: illustrative. A household's wholesale cost stack.** Consumption is 874 kWh in the AEP zone. Energy and ancillary service assumptions are illustrative; capacity and NITS rates are actual. The capacity ticket is 2.5 kW, the network share is 2.0 kW, and RPS uses Pennsylvania's $5.14/MWh figure. This illustrates the method rather than an actual bill.
+**Example 6: illustrative. A household's wholesale cost stack.** Consumption is 874 kWh in the AEP zone. Energy and ancillary service assumptions are illustrative; capacity and NITS rates are actual. The capacity ticket is 2.5 kW, the network share is 2.0 kW, and RPS uses Pennsylvania's $5.14/MWh figure. This example combines Pennsylvania's RPS cost with AEP-zone transmission to show the method; it does not establish the compliance charge applicable to an AEP-zone household or describe an actual bill. Amounts and totals use full precision, with displayed values rounded to nearest, ties to even (half-even). The energy rate is exactly 4.725¢/kWh, which displays as 4.72.

 | Line | Calculation | $/month | ¢/kWh |
 |---|---:|---:|---:|
@@ -472,7 +476,7 @@
 - **Billing differs from cost.** $59.71 billion is the total amount passing through the RTO. Dividing it by load MWh produces a misleading $147.51/MWh.
 - **BRA value differs from load's bill.** $16.4 billion is cleared MW × price. In PJM's words, this "does not equate to a total cost to load", because self-supply and bilateral hedges are not exposed to that price. For the same reason, a ledger such as Example 3 does not capture a hedged LSE's actual economics.
 - **Gross congestion differs from net load cost, and some revenue stays elsewhere.** PJM H1 2026 ARR and FTR credits were $2,421 million, against congestion of $3,539.7 million. Their ratio is 68.4%, but this simply divides two different reporting lines. The monitor's planning-year measure is 55.7% for 2025/26, which it considers inadequate.
-- **A system $/MWh average does not give your cost.** Capacity is charged in MW. $325/MW-day translates to $12.73/MWh at a 100% load factor and $21.22/MWh at 60%.
+- **A system $/MWh average does not give your cost.** Capacity is charged in MW. With the 2028/29 FPR of 0.9401 and a scaling factor of 1, $325/MW-day translates to $12.73/MWh at a 100% load factor and $21.22/MWh at 60%.
 - **A small uplift line can hide a spike.** In PJM, Fern generated $805 million of uplift in ten days. That was 71.1% of the H1 2026 total, and $247 million went to 51 ComEd units. The average rate hides this spike.
 :::

```

Latest live quota before finishing checks: **71% weekly**, record `2026-11-01T23:44:07.455Z`; below the 80% worker stop threshold. These temporary artifacts await root integration and independent scoped review.
