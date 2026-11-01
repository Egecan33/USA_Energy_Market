"""Text, title and timestamp helpers shared across the pipeline."""

from __future__ import annotations

import html
import re
import unicodedata

MAX_TITLE_LENGTH = 120
_FORBIDDEN_TITLE_CHARS = re.compile(r'[\[\]#^|\\/:?*"<>]')
# HTML's attributes that take no value. Only a closed list tells <details open> from "a<b and c>d".
_VALUELESS = (
    "(?:allowfullscreen|async|autofocus|autoplay|checked|compact|controls|default|defer|disabled"
    "|download|formnovalidate|hidden|inert|ismap|itemscope|loop|multiple|muted|nomodule|noresize"
    "|noshade|novalidate|nowrap|open|playsinline|readonly|required|reversed|selected)"
)
# A tag is a name alone, or a name and attributes. Anything else after a "<" is text, as in
# "<2,300 MW", "<www.example.com>" or "gas<coal and power>gas". Only a quoted value can carry a tag
# past a "<", and that stays linear. A scan is outside quotes or inside one of two kinds, and each
# quote mark swaps two of those states, so two scans are never in the same state. A "<" ends the
# one outside, which leaves at most three overlapping at any point.
HTML_TAG = re.compile(
    rf"""</?[a-zA-Z][\w:-]*+
         (?:\s++(?:{_VALUELESS}\s++)*
            (?:[^\s"'<>=/]++\s*+=(?:"[^"]*+"|'[^']*+'|[^<>"'])*+|{_VALUELESS}\b))?
         \s*+/?>
         |<[!?][a-zA-Z\[][^<>]*+>""",
    re.IGNORECASE | re.VERBOSE,
)
_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
_BLOCK_TAG = re.compile(r"</?(?:p|div|br|li|h[1-6]|tr|blockquote)", re.IGNORECASE)
# Bounded, because html.unescape raises on a decimal reference too long for int().
_REFERENCE = re.compile(r"&#?\w{1,32};")
_WHITESPACE = re.compile(r"[ \t\f\v]+")
_BLANK_LINES = re.compile(r"\n{3,}")


def slugify(text: str, max_words: int = 6) -> str:
    """Lowercase ASCII kebab slug limited to `max_words` words."""
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    words = re.findall(r"[a-z0-9]+", normalized.lower())
    return "-".join(words[:max_words]) or "untitled"


def decode_references(text: str) -> str:
    """Decode complete character references, such as `&amp;` and `&#8217;`.

    Sources are full of bare ampersands, and html.unescape would read the `&reg` of `&regulation`
    as a reference.
    """
    return _REFERENCE.sub(lambda match: html.unescape(match[0]), text)


def safe_title(text: str, max_length: int = MAX_TITLE_LENGTH) -> str:
    """Make `text` usable as an Obsidian note title and file name."""
    cleaned = _FORBIDDEN_TITLE_CHARS.sub(" ", decode_references(text))
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" .")
    if len(cleaned) > max_length:
        cleaned = cleaned[:max_length].rsplit(" ", 1)[0].rstrip(" .,;-")
    return cleaned or "Untitled"


def printable_line(text: str) -> str:
    """Reduce untrusted text to one line, without anything a terminal would act on."""
    return " ".join("".join(char if char.isprintable() else " " for char in text).split())


def _without_comments(markup: str) -> str:
    """Remove comments. One with no end is text.

    No `<!--` past the last `-->` can have an end, so leaving that tail out of the search spares
    each of them a scan to the end of the text.
    """
    end = markup.rfind("-->") + len("-->")
    return _COMMENT.sub("", markup[:end]) + markup[end:]


def _tag_break(tag: re.Match[str]) -> str:
    return "\n" if _BLOCK_TAG.match(tag[0]) else ""


def html_to_text(markup: str) -> str:
    """Reduce an HTML fragment to plain text, keeping block boundaries as line breaks.

    Only real markup goes, in linear time however the text is built. Run this once: a second pass
    would decode text again and strip whatever an escaped tag decoded to.
    """
    text = decode_references(HTML_TAG.sub(_tag_break, _without_comments(markup)))
    lines = (_WHITESPACE.sub(" ", line).strip() for line in text.splitlines())
    return _BLANK_LINES.sub("\n\n", "\n".join(lines)).strip()


def format_ts(seconds: float) -> str:
    """Render seconds as HH:MM:SS."""
    total = max(int(seconds), 0)
    return f"{total // 3600:02d}:{total % 3600 // 60:02d}:{total % 60:02d}"


def parse_ts(value: str) -> float:
    """Parse HH:MM:SS(.mmm), MM:SS(.mmm) or bare seconds. Comma decimals are accepted."""
    cleaned = value.strip().replace(",", ".")
    parts = cleaned.split(":")
    if len(parts) > 3 or not all(parts):
        raise ValueError(f"not a timestamp: {value!r}")
    seconds = 0.0
    for part in parts:
        seconds = seconds * 60 + float(part)
    return seconds


def block_id(seconds: float) -> str:
    """Obsidian block ID for a timestamp, for example 754.2 becomes `t001234`."""
    return "t" + format_ts(seconds).replace(":", "")


def normalize_for_match(text: str) -> str:
    """Lowercase, strip punctuation and collapse spaces, for comparing quotes with sources."""
    normalized = unicodedata.normalize("NFKC", text).replace("’", "'").lower()
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s']", " ", normalized)).strip()
