import hashlib
import re
from collections import Counter
from pathlib import Path

import numpy as np
import scipy
import yaml
from scipy.optimize import linprog

from kb.dashboard import _MARKDOWN

root = Path(__file__).resolve().parents[3]
source = root / "dashboard/content/lessons/tr/nodal-tek-fiyat.md"
draft = root / "dashboard/content/lessons/en/nodal-tek-fiyat.md"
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


exact(
    math_tokens(sb),
    math_tokens(db.replace(r"\text{Redispatch cost}", r"\text{Redispatch maliyeti}")),
    "actual math with sole approved human-label normalization",
)
exact(numbers(s), numbers(d), "all numeric lexemes")
exact(numbers(sb), numbers(db), "body numeric lexemes")
for i, (a, b) in enumerate(zip(sm["quiz"], dm["quiz"], strict=False)):
    for field in ["q", "why"]:
        exact(numbers(a[field]), numbers(b[field]), f"quiz {i + 1} {field} numbers")
    for j, (ac, bc) in enumerate(zip(a["choices"], b["choices"], strict=False)):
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


def source_block(text):
    return text.split("sources:\n")[1].split("quiz:\n")[0]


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
    f"Math tokens: {len(math_tokens(sb))}; "
    f"numeric lexemes: {sum(numbers(s).values())}; sources: {len(sm['sources'])}"
)
print("Source SHA-256:", hashlib.sha256(s.encode()).hexdigest())
print("Draft SHA-256:", hashlib.sha256(d.encode()).hexdigest())
print("Source block SHA-256:", hashlib.sha256(source_block(s).encode()).hexdigest())
