from decimal import ROUND_HALF_EVEN, Decimal
from pathlib import Path

import frontmatter

from kb.dashboard import _parser

base = Path(__file__).resolve().parents[3] / "dashboard/content/lessons"


def math_tokens(text):
    found = []

    def walk(tokens):
        for token in tokens:
            if token.type in {"math_inline", "math_block"}:
                found.append((token.type, token.content))
            if token.children:
                walk(token.children)

    walk(_parser().parse(text))
    return found


tr = frontmatter.loads((base / "tr/kurumlar.md").read_text())
en = frontmatter.loads((base / "en/kurumlar.md").read_text())
assert tr["sources"] == en["sources"] and len(tr["sources"]) == 33
assert tr["as_of"] == en["as_of"] and tr["updated"] == en["updated"]
assert tr["status"] == en["status"] == "taslak"
assert math_tokens(tr.content) == math_tokens(en.content)
assert [q["answer"] for q in tr["quiz"]] == [q["answer"] for q in en["quiz"]] == [1, 0, 2, 2, 1]
rq = Decimal("6.75")
r = rq / 100
factor = 1 + r / 4
values = [Decimal(30) * factor**q for q in (7, 6, 5, 4, 3)]
assert [v.quantize(Decimal(".001"), rounding=ROUND_HALF_EVEN) for v in values] == list(
    map(Decimal, ["33.728", "33.169", "32.618", "32.077", "31.545"])
)
assert sum(values).quantize(Decimal(".001")) == Decimal("163.136")
assert (sum(values) - 150).quantize(Decimal(".001")) == Decimal("13.136")
assert r == Decimal(".0675") and r / 4 == Decimal(".016875")
assert [Decimal(8 - k) / 4 for k in range(1, 6)] == list(
    map(Decimal, ["1.75", "1.5", "1.25", "1", ".75"])
)
print(
    "Institution paired correction: math",
    len(math_tokens(tr.content)),
    "sources33; metadata/quiz/rate/quarter-end interest checks pass",
)
