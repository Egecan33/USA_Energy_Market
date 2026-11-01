"""Text, title and timestamp helpers shared across the pipeline."""

from __future__ import annotations

import html
import re
import unicodedata

MAX_TITLE_LENGTH = 120
_FORBIDDEN_TITLE_CHARS = re.compile(r'[\[\]#^|\\/:?*"<>]')
_TAG = re.compile(r"<[^>]+>")
_BLOCK_TAGS = re.compile(r"</?(p|div|br|li|h[1-6]|tr|blockquote)[^>]*>", re.IGNORECASE)
_WHITESPACE = re.compile(r"[ \t\f\v]+")
_BLANK_LINES = re.compile(r"\n{3,}")


def slugify(text: str, max_words: int = 6) -> str:
    """Lowercase ASCII kebab slug limited to `max_words` words."""
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    words = re.findall(r"[a-z0-9]+", normalized.lower())
    return "-".join(words[:max_words]) or "untitled"


def safe_title(text: str, max_length: int = MAX_TITLE_LENGTH) -> str:
    """Make `text` usable as an Obsidian note title and file name."""
    cleaned = _FORBIDDEN_TITLE_CHARS.sub(" ", html.unescape(text))
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" .")
    if len(cleaned) > max_length:
        cleaned = cleaned[:max_length].rsplit(" ", 1)[0].rstrip(" .,;-")
    return cleaned or "Untitled"


def html_to_text(markup: str) -> str:
    """Reduce an HTML fragment to plain text, keeping block boundaries as line breaks."""
    text = _BLOCK_TAGS.sub("\n", markup)
    text = html.unescape(_TAG.sub("", text))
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
