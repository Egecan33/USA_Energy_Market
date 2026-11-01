"""The live parts of README.md: the hero, the status board and the numbers under them.

Everything here comes from files in the repo, so `kb readme build` keeps the page honest as the
knowledge base grows. The SVGs embed their own font and animate with CSS, because GitHub shows
them as images, and an image can neither load a font nor run a script.
"""

from __future__ import annotations

import base64
import json
import re
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from html import escape
from pathlib import Path

import yaml

from kb.config import Paths, get_paths
from kb.io import atomic_write_text

README_START = "<!-- kb:readme:start -->"
README_END = "<!-- kb:readme:end -->"
_REGION = re.compile(f"{re.escape(README_START)}.*?{re.escape(README_END)}", re.S)
_SOURCE = re.compile(rb'"source"\s*:\s*"([a-z-]+)"')
_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

_FONT_WEIGHTS = (400, 600)
_SOURCE_LABELS = {
    "publisher-rss": "Publisher feeds",
    "publisher-web": "Publisher sites",
    "youtube-captions": "YouTube captions",
}
_LOCAL_SPEECH = "Local speech-to-text"

THEMES = {
    "light": {
        "panel": "#DFE5E3",
        "sheet": "#F7F9F8",
        "ink": "#17272C",
        "ink2": "#4B5E64",
        "rule": "#B7C3C1",
        "live": "#0E5C8A",
        "spark": "#A9DBF7",
        "closed": "#C2281D",
        "open": "#1C7A4D",
    },
    "dark": {
        "panel": "#1E282C",
        "sheet": "#263237",
        "ink": "#E7EDEB",
        "ink2": "#A9B8B7",
        "rule": "#3C4B50",
        "live": "#6CB4E0",
        "spark": "#E6F6FF",
        "closed": "#F0705F",
        "open": "#5CC795",
    },
}


@dataclass(frozen=True)
class PillarRow:
    name: str
    shows: int
    documents: int
    concepts: int


@dataclass(frozen=True)
class Numbers:
    as_of: str
    shows: int = 0
    feeds: int = 0
    episodes: int = 0
    selected: int = 0
    selected_hours: int = 0
    transcripts: int = 0
    sources: dict[str, int] = field(default_factory=dict)
    mined_episodes: int = 0
    papers: int = 0
    reports: int = 0
    books: int = 0
    datasets: int = 0
    documents_with_text: int = 0
    mined_documents: int = 0
    concepts: int = 0
    entities: int = 0
    guides: int = 0
    notes: int = 0
    lessons_written: int = 0
    lessons_planned: int = 0
    labs_built: int = 0
    labs_planned: int = 0
    pillars: tuple[PillarRow, ...] = ()

    @property
    def documents(self) -> int:
        return self.papers + self.reports + self.books

    @property
    def fetchable(self) -> int:
        """Papers and reports, the documents that can have open full text."""
        return self.papers + self.reports

    @property
    def mined(self) -> int:
        return self.mined_episodes + self.mined_documents


@dataclass(frozen=True)
class ReadmeReport:
    numbers: Numbers
    readme: str
    assets: int


def _load(path: Path) -> dict:
    """Read a YAML mapping, treating a missing file as empty."""
    if not path.is_file():
        return {}
    loaded = yaml.load(path.read_text(encoding="utf-8"), Loader=_LOADER)
    return loaded if isinstance(loaded, dict) else {}


def _entries(path: Path, key: str) -> list[dict]:
    rows = _load(path).get(key)
    return [row for row in rows or [] if isinstance(row, dict)]


def _count_lines(folder: Path) -> int:
    if not folder.is_dir():
        return 0
    return sum(file.read_bytes().count(b"\n") for file in folder.glob("*.jsonl"))


def _selection(paths: Paths) -> tuple[int, int]:
    """Count the selected episodes and their whole hours of audio."""
    if not paths.selection.is_file():
        return 0, 0
    count, seconds = 0, 0
    for line in paths.selection.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        count += 1
        seconds += json.loads(line).get("duration_sec") or 0
    return count, round(seconds / 3600)


def _transcript_sources(paths: Paths) -> Counter[str]:
    sources: Counter[str] = Counter()
    for file in paths.transcripts.glob("*/*.json"):
        with file.open("rb") as handle:
            found = _SOURCE.search(handle.read(1024))
        if found:
            sources[found.group(1).decode("ascii")] += 1
    return sources


def _files(folder: Path, pattern: str) -> int:
    return sum(1 for _ in folder.rglob(pattern)) if folder.is_dir() else 0


def _lessons(paths: Paths) -> tuple[int, int]:
    content = paths.dashboard_content
    planned = {
        lesson["id"]
        for track in _entries(content / "tracks.yaml", "tracks")
        for lesson in track.get("lessons") or []
    }
    written = {
        file.stem
        for language in ("", "en", "tr")
        for file in (content / "lessons" / language).glob("*.md")
    }
    return len(written & planned), len(planned)


def _labs(paths: Paths) -> tuple[int, int]:
    planned = {lab["id"] for lab in _entries(paths.dashboard_content / "labs.yaml", "labs")}
    built = {file.stem for file in paths.dashboard_labs.glob("*.js")}
    return len(built & planned), len(planned)


def _count_notes(paths: Paths) -> int:
    if not paths.vault.is_dir():
        return 0
    return sum(1 for note in paths.vault.rglob("*.md") if paths.system not in note.parents)


def _in_pillar(rows: list[dict], pillar: str) -> int:
    return sum(1 for row in rows if pillar in (row.get("pillars") or []))


def collect(paths: Paths, today: date) -> Numbers:
    """Count what the repo holds right now."""
    registry = paths.registry
    shows = _entries(registry / "podcasts.yaml", "shows")
    papers = _entries(registry / "papers.yaml", "papers")
    reports = _entries(registry / "reports.yaml", "reports")
    books = _entries(registry / "books.yaml", "books")
    taxonomy = _load(registry / "taxonomy.yaml")
    concepts = [row for row in taxonomy.get("concepts") or [] if isinstance(row, dict)]
    documents = papers + reports + books
    pillars = tuple(
        PillarRow(
            name=str(row.get("name") or row.get("id")),
            shows=_in_pillar(shows, row.get("id")),
            documents=_in_pillar(documents, row.get("id")),
            concepts=_in_pillar(concepts, row.get("id")),
        )
        for row in taxonomy.get("pillars") or []
        if isinstance(row, dict)
    )
    selected, hours = _selection(paths)
    written, planned = _lessons(paths)
    built, labs = _labs(paths)
    sources = _transcript_sources(paths)
    return Numbers(
        as_of=today.isoformat(),
        shows=len(shows),
        feeds=sum(1 for show in shows if show.get("rss")),
        episodes=_count_lines(paths.catalog_episodes),
        selected=selected,
        selected_hours=hours,
        transcripts=sum(sources.values()),
        sources=dict(sources),
        mined_episodes=_files(paths.mined_episodes, "*.json"),
        papers=len(papers),
        reports=len(reports),
        books=len(books),
        datasets=len(_entries(registry / "data_sources.yaml", "datasets")),
        documents_with_text=_files(paths.text_papers, "*.md"),
        mined_documents=_files(paths.mined_papers, "*.json"),
        concepts=len(concepts),
        entities=len(taxonomy.get("entities") or []),
        guides=_files(paths.field_guides, "*.md"),
        notes=_count_notes(paths),
        lessons_written=written,
        lessons_planned=planned,
        labs_built=built,
        labs_planned=labs,
        pillars=pillars,
    )


def _font_faces(paths: Paths) -> str:
    """Embed Barlow Semi Condensed, or nothing if the vendored files are absent."""
    folder = paths.dashboard_vendor / "fonts" / "barlow-semi-condensed"
    rules = []
    for weight in _FONT_WEIGHTS:
        file = folder / f"barlow-semi-condensed-latin-{weight}-normal.woff2"
        if file.is_file():
            data = base64.b64encode(file.read_bytes()).decode("ascii")
            rules.append(
                f"@font-face{{font-family:Barlow;font-weight:{weight};"
                f"src:url(data:font/woff2;base64,{data}) format('woff2')}}"
            )
    return "".join(rules)


def _style(colors: dict[str, str], fonts: str, extra: str = "") -> str:
    return f"""<style>{fonts}
text{{font-family:Barlow,"Segoe UI",Helvetica,Arial,sans-serif;fill:{colors["ink"]}}}
.plate{{fill:{colors["panel"]}}}
.soft{{fill:{colors["ink2"]}}}
.strong{{font-weight:600}}
.dead{{stroke:{colors["rule"]};stroke-width:2.5;fill:none}}
.line{{stroke:{colors["live"]};stroke-width:2.5;fill:none}}
.flow{{stroke:{colors["spark"]};stroke-width:2.5;fill:none;stroke-dasharray:3 13;
animation:run 1.1s linear infinite}}
.bus{{stroke:{colors["ink"]};stroke-width:7;stroke-linecap:round}}
.closed{{fill:{colors["closed"]};stroke:{colors["closed"]};stroke-width:2.5}}
.open{{fill:none;stroke:{colors["open"]};stroke-width:2.5}}
.coil{{fill:none;stroke:{colors["live"]};stroke-width:2.5}}
.load{{fill:{colors["live"]}}}
.load.off{{fill:{colors["rule"]}}}
@keyframes run{{to{{stroke-dashoffset:-16}}}}
{extra}
@media (prefers-reduced-motion:reduce){{.flow,.fill{{animation:none}}}}
</style>"""


def _wire(x1: int, y1: int, x2: int, y2: int, live: bool) -> str:
    path = f'x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"'
    if not live:
        return f'<line class="dead" {path}/>'
    return f'<line class="line" {path}/><line class="flow" {path}/>'


def _source(y: int, count: int, word: str) -> str:
    live = count > 0
    return (
        f'<circle class="coil" cx="500" cy="{y}" r="15"/>'
        f'<text x="500" y="{y + 6}" text-anchor="middle" font-size="19">~</text>'
        + _wire(515, y, 640, y, live)
        + f'<text x="526" y="{y - 9}" font-size="15">'
        f'<tspan class="strong">{count:,}</tspan> {word}</text>'
    )


def _feeder(y: int, name: str, detail: str, closed: bool) -> str:
    state = "closed" if closed else "open"
    tip = "load" if closed else "load off"
    return (
        _wire(742, y, 782, y, True)
        + f'<rect class="{state}" x="782" y="{y - 8}" width="16" height="16"/>'
        + _wire(798, y, 824, y, closed)
        + f'<path class="{tip}" d="M824 {y - 7}L838 {y}L824 {y + 7}Z"/>'
        + f'<text class="strong" x="848" y="{y - 2}" font-size="17">{name}</text>'
        + f'<text class="soft" x="848" y="{y + 15}" font-size="13">{detail}</text>'
    )


def hero_svg(numbers: Numbers, theme: str, fonts: str) -> str:
    """Draw the title and the repo as a one-line diagram, with breakers showing real state."""
    colors = THEMES[theme]
    lessons = f"{numbers.lessons_written} of {numbers.lessons_planned} lessons"
    body = "".join(
        (
            '<rect class="plate" width="960" height="320" rx="14"/>',
            '<text class="strong" x="44" y="112" font-size="72">USA Energy</text>',
            '<text class="strong" x="44" y="182" font-size="72">Market</text>',
            '<text class="soft" x="46" y="226" font-size="22">Power, gas and policy,</text>',
            '<text class="soft" x="46" y="254" font-size="22">taken apart and written down.</text>',
            f'<text class="soft" x="46" y="292" font-size="14">As of {numbers.as_of}</text>',
            _source(78, numbers.shows, "shows"),
            _source(160, numbers.documents, "documents"),
            _source(242, numbers.datasets, "datasets"),
            '<line class="bus" x1="640" y1="62" x2="640" y2="258"/>',
            _wire(640, 160, 668, 160, True),
            '<circle class="coil" cx="684" cy="160" r="16"/>',
            '<circle class="coil" cx="704" cy="160" r="16"/>',
            _wire(720, 160, 742, 160, True),
            '<text class="strong" x="694" y="200" font-size="18" text-anchor="middle">kb</text>',
            '<line class="bus" x1="742" y1="62" x2="742" y2="258"/>',
            _feeder(78, "Vault", f"{numbers.notes:,} notes", numbers.notes > 0),
            _feeder(160, "Dashboard", lessons, numbers.lessons_written > 0),
            _feeder(242, "Evidence", f"{numbers.mined:,} sources mined", numbers.mined > 0),
            '<text class="soft" x="500" y="302" font-size="13">'
            "Red breaker closed, green breaker open, as in a US control room</text>",
        )
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 320" width="960" height="320" '
        'role="img" aria-labelledby="t d">'
        '<title id="t">USA Energy Market</title>'
        f'<desc id="d">{numbers.shows:,} podcast shows, {numbers.documents:,} documents and '
        f"{numbers.datasets:,} datasets feed the kb software, which feeds the vault, the "
        f"dashboard and the evidence store.</desc>{_style(colors, fonts)}{body}</svg>\n"
    )


def _rows(numbers: Numbers) -> list[tuple[str, int, int]]:
    return [
        ("Show feeds syncing", numbers.feeds, numbers.shows),
        ("Selected episodes with a transcript", numbers.transcripts, numbers.selected),
        ("Selected episodes mined", numbers.mined_episodes, numbers.selected),
        ("Papers and reports with full text", numbers.documents_with_text, numbers.fetchable),
        ("Papers and reports mined", numbers.mined_documents, numbers.fetchable),
        ("Field guides", numbers.guides, len(numbers.pillars)),
        ("Dashboard lessons", numbers.lessons_written, numbers.lessons_planned),
        ("Dashboard calculators", numbers.labs_built, numbers.labs_planned),
    ]


def _board_row(y: int, label: str, done: int, goal: int) -> str:
    share = min(done / goal, 1) if goal else 0
    width = round(420 * share)
    finished = goal > 0 and done >= goal
    state = "closed" if finished else "open"
    fill = f'<rect class="fill" x="338" y="{y - 11}" width="{width}" height="12"/>' if width else ""
    return (
        f'<text x="28" y="{y}" font-size="17">{escape(label)}</text>'
        f'<rect class="track" x="338" y="{y - 11}" width="420" height="12"/>{fill}'
        f'<rect class="{state}" x="772" y="{y - 12}" width="14" height="14"/>'
        f'<text class="strong" x="932" y="{y}" font-size="17" text-anchor="end">'
        f"{done:,} of {goal:,}</text>"
    )


def board_svg(numbers: Numbers, theme: str, fonts: str) -> str:
    """Draw progress towards each goal, closing a breaker when a row is complete."""
    colors = THEMES[theme]
    rows = _rows(numbers)
    height = 58 + 34 * len(rows)
    extra = (
        f".track{{fill:{colors['rule']}}}"
        f".fill{{fill:{colors['live']};transform-box:fill-box;transform-origin:left;"
        "animation:grow 1.4s ease-out}"
        "@keyframes grow{from{transform:scaleX(0)}}"
    )
    drawn = "".join(
        _board_row(66 + 34 * index, label, done, goal)
        for index, (label, done, goal) in enumerate(rows)
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="960" '
        f'height="{height}" role="img" aria-labelledby="t d">'
        '<title id="t">Pipeline status</title>'
        f'<desc id="d">Progress of the knowledge base as of {numbers.as_of}.</desc>'
        f"{_style(colors, fonts, extra)}"
        f'<rect class="plate" width="960" height="{height}" rx="14"/>'
        '<text class="strong" x="28" y="34" font-size="19">Where the build stands</text>'
        f'<text class="soft" x="932" y="34" font-size="15" text-anchor="end">'
        f"As of {numbers.as_of}</text>{drawn}</svg>\n"
    )


def _picture(name: str, alt: str) -> str:
    return (
        "<picture>\n"
        f'  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/{name}-dark.svg">\n'
        f'  <img src="docs/assets/{name}-light.svg" alt="{escape(alt)}" width="100%">\n'
        "</picture>"
    )


def _pie(numbers: Numbers) -> str:
    slices: Counter[str] = Counter()
    for source, count in numbers.sources.items():
        slices[_SOURCE_LABELS.get(source, _LOCAL_SPEECH)] += count
    if not slices:
        return ""
    lines = "\n".join(f'    "{label}" : {count}' for label, count in sorted(slices.items()))
    return f"```mermaid\npie showData title Where the transcripts came from\n{lines}\n```\n\n"


def _pillar_table(numbers: Numbers) -> str:
    if not numbers.pillars:
        return ""
    rows = "\n".join(
        f"| {row.name.replace('|', ' ')} | {row.shows} | {row.documents} | {row.concepts} |"
        for row in numbers.pillars
    )
    return (
        f"<details>\n<summary><b>Coverage across the {len(numbers.pillars)} pillars</b></summary>"
        "\n\n| Pillar | Shows | Documents | Concepts |\n|---|--:|--:|--:|\n"
        f"{rows}\n\n</details>\n\n"
    )


def region(numbers: Numbers) -> str:
    """The Markdown between the README markers."""
    return (
        f"{README_START}\n"
        f"{_picture('board', 'Pipeline status: progress towards each goal')}\n\n"
        f"**{numbers.episodes:,}** episodes catalogued from **{numbers.feeds}** feeds, with "
        f"**{numbers.selected:,}** picked so far (**{numbers.selected_hours:,}** hours of audio). "
        f"**{numbers.documents:,}** papers, reports and books on the shelf, "
        f"**{numbers.datasets:,}** datasets, **{numbers.concepts:,}** concepts and "
        f"**{numbers.entities:,}** named entities in the taxonomy.\n\n"
        f"{_pie(numbers)}{_pillar_table(numbers)}"
        f"<sub>This block rebuilds itself with `kb readme build`. "
        f"Last run {numbers.as_of}.</sub>\n"
        f"{README_END}"
    )


def _write(path: Path, text: str) -> None:
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, text)


def build_readme(paths: Paths | None = None, *, today: date | None = None) -> ReadmeReport:
    """Rewrite the assets and the marked region of README.md."""
    paths = paths or get_paths()
    numbers = collect(paths, today or date.today())
    fonts = _font_faces(paths)
    assets = paths.root / "docs" / "assets"
    for theme in THEMES:
        _write(assets / f"hero-{theme}.svg", hero_svg(numbers, theme, fonts))
        _write(assets / f"board-{theme}.svg", board_svg(numbers, theme, fonts))
    readme = paths.root / "README.md"
    if not readme.is_file():
        return ReadmeReport(numbers, "missing", 2 * len(THEMES))
    text = readme.read_text(encoding="utf-8")
    if not _REGION.search(text):
        return ReadmeReport(numbers, "no markers", 2 * len(THEMES))
    updated = _REGION.sub(lambda _: region(numbers), text)
    _write(readme, updated)
    return ReadmeReport(numbers, "updated" if updated != text else "unchanged", 2 * len(THEMES))
