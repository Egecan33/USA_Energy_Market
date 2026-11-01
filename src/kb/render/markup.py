"""Markdown fragments shared by the note builders."""

from __future__ import annotations

import re
from collections.abc import Iterable
from urllib.parse import quote

_SOURCE_MARKUP = re.compile(r"\[\[|\]\]|<!--|%%|\$\$")
# A bare `\r` counts as a line start too: the writer turns it into `\n`.
_LINE_OPENER = re.compile(r"(?:^|(?<=\r))([ \t]*)([#>`~<])", re.MULTILINE)
_BARE_PIPE = re.compile(r"(?<!\\)\|")
_WEB_URL = re.compile(r"https?://\S", re.IGNORECASE)
_URL_PUNCTUATION = ":/?#@!$&'*+,;=%~"


def inline(text: str) -> str:
    """Collapse text onto one line, so it cannot break out of a list item, quote or cell."""
    return " ".join(text.split())


def defuse(text: str) -> str:
    """Stop feed and transcript text from acting as Markdown.

    Such text is untrusted data. Left alone it could add links, or open a comment, fence or
    math or HTML block that runs on and hides the block IDs below it from citations.
    """
    escaped = _SOURCE_MARKUP.sub(lambda match: "".join(f"\\{c}" for c in match[0]), text)
    return _LINE_OPENER.sub(r"\1\\\2", escaped)


def plain(text: str) -> str:
    """One line of source text, which can neither leave its block nor act as Markdown."""
    return defuse(inline(text))


def cell(value: object) -> str:
    """Render one table cell. A bare pipe ends a cell, even inside a wikilink."""
    return _BARE_PIPE.sub(r"\\|", "" if value is None else inline(str(value)))


def _row(values: Iterable[object]) -> str:
    return "| " + " | ".join(cell(value) for value in values) + " |"


def table(headers: list[str], rows: Iterable[Iterable[object]]) -> str:
    return "\n".join([_row(headers), _row("---" for _ in headers), *map(_row, rows)])


def bullets(items: Iterable[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def section(title: str, content: str) -> str:
    """Render an H2 section, or nothing when it has no content."""
    return f"## {title}\n\n{content}" if content else ""


def blocks(*parts: str) -> str:
    return "\n\n".join(part for part in parts if part)


def web_url(url: str | None) -> str | None:
    """Return an http(s) URL that is safe inside link syntax, or None. Feeds can hold anything."""
    url = (url or "").strip()
    return quote(url, safe=_URL_PUNCTUATION) if _WEB_URL.match(url) else None


def web_link(label: str, url: str | None) -> str:
    safe = web_url(url)
    return f"[{label}]({safe})" if safe else ""


def pillar_tags(pillars: list[str]) -> list[str]:
    return [f"pillar/{pillar}" for pillar in pillars]


def optional(**fields: object) -> dict:
    """Keep only the frontmatter keys that have a value."""
    return {key: value for key, value in fields.items() if value not in (None, "", [])}
