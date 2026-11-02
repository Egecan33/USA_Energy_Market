"""Focused installed-lesson checks; no build, external requests or writes."""

import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

from kb.config import Paths
from kb.dashboard import _lesson_row, _parser, _read_lesson, _Run

ROOT = Path(__file__).resolve().parents[3]
manifest = json.loads(Path(__file__).with_name("installed-manifest.json").read_text())
EXPECTED = {
    "kurumlar": (52, 33, [1, 0, 2, 2, 1]),
    "piyasa-haritasi": (97, 58, [2, 2, 1, 1, 2]),
    "para-akisi": (99, 36, [1, 3, 1, 2, 0]),
    "nodal-tek-fiyat": (92, 18, [0, 1, 1, 2, 3]),
}


def walk(tokens):
    for token in tokens:
        yield token
        yield from walk(token.children or [])


def math_tokens(body):
    return [
        (t.type, t.content) for t in walk(_parser().parse(body, {})) if t.type.startswith("math_")
    ]


run = _Run(Paths(ROOT))
all_math = []
for ident, (math_count, source_count, answers) in EXPECTED.items():
    notes, rows, raw, maths = {}, {}, {}, {}
    for lang in ("tr", "en"):
        path = ROOT / manifest[ident][lang]["path"]
        raw[lang] = path.read_text()
        assert (
            hashlib.sha256(path.read_bytes()).hexdigest()
            == manifest[ident][lang]["installed_sha256"]
        )
        note = _read_lesson(run, path)
        assert note is not None
        notes[lang] = note
        rows[lang] = _lesson_row(run, ident, note, {})
        row = rows[lang]
        assert row["id"] == ident and row["status"] == "taslak"
        assert row["as_of"] == "2026-11-01" and row["updated"] == "2026-11-02"
        assert row["source_metadata_lang"] == "tr"
        assert len(row["sources"]) == source_count
        assert len(row["quiz"]) == 5 and [q["answer"] for q in row["quiz"]] == answers
        assert all(len(q["choices"]) == 4 for q in row["quiz"])
        maths[lang] = math_tokens(note.body)
        assert len(maths[lang]) == math_count
        all_math.extend(maths[lang])
    for key in (
        "id",
        "track",
        "minutes",
        "labs",
        "status",
        "as_of",
        "updated",
        "source_metadata_lang",
        "sources",
    ):
        assert rows["tr"][key] == rows["en"][key], (ident, key)
    assert (
        raw["tr"].split("sources:\n")[1].split("quiz:\n")[0]
        == raw["en"].split("sources:\n")[1].split("quiz:\n")[0]
    )
    normalized_en = (
        [
            (ty, text.replace(r"\text{Redispatch cost}", r"\text{Redispatch maliyeti}"))
            for ty, text in maths["en"]
        ]
        if ident == "nodal-tek-fiyat"
        else maths["en"]
    )
    assert maths["tr"] == normalized_en, ident
    if ident == "nodal-tek-fiyat":
        assert sum(r"\text{Redispatch cost}" in text for _, text in maths["en"]) == 1
    for pattern in (r"^:::(.*)$", r"`([^`]+)`", r"{{lab:[^}]+}}"):
        assert re.findall(pattern, notes["tr"].body, re.M) == re.findall(
            pattern, notes["en"].body, re.M
        )
    # Institutions translate written month dates; retain its reviewed exception.
    if ident != "kurumlar":

        def number(s):
            return Counter(re.findall(r"\d+(?:[,.]\d+)*", s))

        assert number(raw["tr"]) == number(raw["en"]), ident
    print(
        f"{ident}: {math_count} math tokens/language; "
        f"{source_count} sources; 5 quizzes; loader/render PASS"
    )
assert not run.warnings, run.warnings
js = (
    "const k=require(process.argv[1]);"
    "for(const [ty,t] of JSON.parse(require('fs').readFileSync(0,'utf8')))"
    "k.renderToString(t,{throwOnError:true,displayMode:ty==='math_block'});"
)
subprocess.run(
    ["node", "-e", js, str(ROOT / "dashboard/vendor/katex/katex.min.js")],
    input=json.dumps(all_math),
    text=True,
    check=True,
)
print(f"KaTeX PASS: {len(all_math)} expressions; no loader/quiz warnings")
