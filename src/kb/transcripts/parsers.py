"""Turn the transcript formats publishers use into segments.

Everything here is untrusted text from the web. Parsers keep what they can recover, and the
quality gate decides whether the result is a transcript at all.
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter
from collections.abc import Callable, Iterable
from contextlib import suppress
from dataclasses import dataclass
from itertools import groupby

from lxml import etree, html

from kb.models import Segment
from kb.textutil import html_to_text, parse_ts

# Real labels mark every turn. A title or quote that merely looks like one is a stray.
MIN_LABELLED_LINE_SHARE = 0.02
# Below this, too few lines exist for a speaker to come back, so labels are taken as written.
MIN_LINES_TO_JUDGE_LABELS = 10

_BOM = "\ufeff"
_LEADING_BLANKS = f"{_BOM} \t\r\n"

_CLOCK = r"\d{1,3}:\d{2}(?::\d{2})?(?:[.,]\d+)?"
# Bodies can be hostile, and a slow regex holds the GIL, which stops every worker and Ctrl-C. So
# patterns here must fail in linear time: \s must not span lines, or ^\s* rescans each run of
# blank lines from every line in it, and a tag must end at the next "<".
_GAP = r"[^\S\n]*"
_CUE_TIMING = re.compile(rf"^{_GAP}({_CLOCK}){_GAP}-->{_GAP}({_CLOCK})", re.MULTILINE)
_VOICE = re.compile(r"<v(?:\.[^\s<>]*+)?\s++([^<>]*+)>")
# What WebVTT adds to HTML: a timestamp between words, a class on a tag, and a language tag.
_CUE_MARKUP = re.compile(
    rf"<(?:{_CLOCK}|(?:[biuc]|lang|ruby|rt)\.[^\s<>]*+(?:\s[^<>]*+)?|lang\s[^<>]*+)>"
)
_CAPTION_LEAD = re.compile(r"^(?:>+\s*|[-–—]\s+)")

_NAME = r"[A-ZÀ-Þ][\w.'’-]*(?:[ \t]+(?:[A-ZÀ-Þ][\w.'’-]*|\d+)){0,3}"
_LEADING_STAMP = re.compile(rf"^(?:[\[(]({_CLOCK})[\])]|({_CLOCK})(?=\s*$|\s+{_NAME}:\s))\s*")
_SPEAKER_LINE = re.compile(rf"^({_NAME})\s*(?:[\[(]({_CLOCK})[\])])?:(?:\s+(.*))?$")
_SPEAKER_HEADER = re.compile(rf"^({_NAME})\s+[\[(]?({_CLOCK})[\])]?$")
_BARE_NAME = re.compile(rf"^{_NAME}$")
_NOT_SPEAKERS = {
    "ad",
    "advertisement",
    "chapter",
    "disclaimer",
    "editor's note",
    "episode",
    "intro",
    "link",
    "links",
    "music",
    "note",
    "notes",
    "outro",
    "source",
    "sources",
    "sponsor",
    "sponsors",
    "summary",
    "transcript",
    "update",
    "warning",
}

_CELL_END = re.compile(r"</(?:cite|time|dt|dd|td|th)\s*>", re.IGNORECASE)
_HIDDEN_ELEMENTS = ("head", "script", "style", "noscript", "template", etree.Comment)
_SITE_CHROME = ("nav", "header", "footer", "aside", "form")


@dataclass
class _Cue:
    start: float
    end: float
    lines: list[str]


def _read_cues(text: str) -> list[_Cue]:
    """Collect timed cues. Anything outside a cue, such as an index or a NOTE, is skipped."""
    cues: list[_Cue] = []
    current: _Cue | None = None
    for line in text.lstrip(_BOM).splitlines():
        timing = _CUE_TIMING.match(line)
        if timing:
            current = _Cue(parse_ts(timing[1]), parse_ts(timing[2]), [])
            cues.append(current)
        elif not line:
            current = None
        # YouTube pads cues with a line holding one space, so only a truly empty line ends one.
        elif current is not None and line.strip():
            current.lines.append(line)
    return cues


def _split_voices(line: str) -> list[tuple[str | None, str]]:
    """Split a cue line into (voice, text) runs. Text before any voice tag has no voice."""
    parts = _VOICE.split(line)
    return [(None, parts[0]), *zip(parts[1::2], parts[2::2], strict=True)]


def _longest_overlap(previous: list[str], current: list[str]) -> int:
    """Return the size of the longest tail of `previous` that opens `current`.

    This is the Knuth-Morris-Pratt border of the two joined, which keeps it linear. Comparing
    every candidate size would be quadratic in the length of a cue, and cues can be hostile.
    """
    joined = [*current, None, *previous]
    borders = [0] * len(joined)
    for index in range(1, len(joined)):
        size = borders[index - 1]
        while size and joined[index] != joined[size]:
            size = borders[size - 1]
        borders[index] = size + (joined[index] == joined[size])
    return borders[-1]


def _repeated_words(previous: list[str], current: list[str]) -> int:
    """Count the words `current` opens with that `previous` closed on.

    A single word counts only when it is a whole cue, since "and I" then "I think" is speech.
    """
    size = _longest_overlap(previous, current)
    return size if size > 1 or 1 in (len(previous), len(current)) else 0


def _drop_rolling_repeats(segments: list[Segment]) -> list[Segment]:
    """Remove the text a rolling caption carries over from the cue before it.

    Each cue is compared as the file wrote it, not as trimmed, so captions that grow a word
    at a time collapse too.
    """
    kept: list[Segment] = []
    previous: Segment | None = None
    for segment in segments:
        words = segment.text.split()
        repeated = 0
        if previous is not None and previous.speaker == segment.speaker:
            repeated = _repeated_words(previous.text.split(), words)
        previous = segment
        if repeated < len(words):
            kept.append(segment.model_copy(update={"text": " ".join(words[repeated:])}))
    return kept


def _clean_caption(raw: str) -> str:
    return _CAPTION_LEAD.sub("", html_to_text(_CUE_MARKUP.sub("", raw)))


def _parse_cues(text: str) -> list[Segment]:
    cues = _read_cues(text)
    captions = [
        [(voice, _clean_caption(raw)) for line in cue.lines for voice, raw in _split_voices(line)]
        for cue in cues
    ]
    read_label = _label_reader([caption for lines in captions for _, caption in lines])
    segments: list[Segment] = []
    speaker: str | None = None
    for cue, lines in zip(cues, captions, strict=True):
        runs: list[tuple[str | None, list[str]]] = []
        for voice, caption in lines:
            speaker = voice or speaker
            name, _, spoken = read_label(caption)
            speaker = name or speaker
            if not spoken:
                continue
            if runs and runs[-1][0] == speaker:
                runs[-1][1].append(spoken)
            else:
                runs.append((speaker, [spoken]))
        segments.extend(
            Segment(start=cue.start, end=cue.end, speaker=who, text=" ".join(parts))
            for who, parts in runs
        )
    return _drop_rolling_repeats(segments)


def parse_vtt(text: str) -> list[Segment]:
    """Parse WebVTT, including <v Speaker> voices and YouTube's rolling auto-captions."""
    return _parse_cues(text)


def parse_srt(text: str) -> list[Segment]:
    """Parse SubRip. Its cue structure is the part of WebVTT that this parser relies on."""
    return _parse_cues(text)


def _seconds(value: object) -> float | None:
    try:
        seconds = float(value)
    except (TypeError, ValueError):
        return None
    return seconds if math.isfinite(seconds) else None


def _json_text(value: object) -> str:
    """Flatten a JSON value to one line, dropping half of a split emoji, which has no UTF-8 form."""
    return " ".join(str(value or "").encode("utf-8", "ignore").decode("utf-8").split())


def parse_podcast_json(text: str) -> list[Segment]:
    """Parse Podcasting 2.0 JSON.

    Repeats are kept because these files are often word-level, where "no no" is real speech.
    Raises ValueError when `text` is not JSON.
    """
    data = json.loads(text)
    items = data.get("segments") if isinstance(data, dict) else None
    if not isinstance(items, list):
        return []
    segments = []
    for item in items:
        if not isinstance(item, dict):
            continue
        body = _json_text(item.get("body"))
        if body:
            segments.append(
                Segment(
                    start=_seconds(item.get("startTime")),
                    end=_seconds(item.get("endTime")),
                    speaker=_json_text(item.get("speaker")) or None,
                    text=body,
                )
            )
    return segments


def is_markup(body: str) -> bool:
    return body.lstrip(_LEADING_BLANKS).startswith("<")


def visible_text(markup: str, *also_hide: str) -> str:
    """Reduce a page to the text a reader sees, one block per line."""
    parser = html.HTMLParser(encoding="utf-8")
    try:
        root = html.document_fromstring(markup.encode("utf-8", "replace"), parser=parser)
    except etree.ParserError:  # lxml raises this for a document with no content
        return ""
    etree.strip_elements(root, *_HIDDEN_ELEMENTS, *also_hide, with_tail=False)
    # Serialized, an attribute can lose its value, and html_to_text reads <div data-x> as text.
    for element in root.iter(etree.Element):
        element.attrib.clear()
    serialized = etree.tostring(root, encoding="unicode", method="html")
    return html_to_text(_CELL_END.sub("\n", serialized))


def parse_html_transcript(markup: str) -> list[Segment]:
    """Parse an HTML transcript, including the <cite>, <time>, <p> form of Podcasting 2.0.

    Site chrome goes, or the "Sign in" link of a site header would read as a login page.
    """
    return parse_plain_text(visible_text(markup, *_SITE_CHROME))


def _read_stamp(line: str) -> tuple[float | None, str]:
    """Split off a leading timestamp. Unbracketed, only one that heads a turn counts."""
    match = _LEADING_STAMP.match(line)
    if not match:
        return None, line
    return parse_ts(match[1] or match[2]), line[match.end() :]


def _read_label(line: str, recurring: Iterable[str]) -> tuple[str | None, float | None, str]:
    """Split a line into its speaker, any timestamp beside the name, and the speech left."""
    match = _SPEAKER_LINE.match(line)
    if match and match[1].casefold() not in _NOT_SPEAKERS:
        return match[1], parse_ts(match[2]) if match[2] else None, match[3] or ""
    match = _SPEAKER_HEADER.match(line)
    if match:
        return match[1], parse_ts(match[2]), ""
    if line in recurring:
        return line, None, ""
    return None, None, line


def _recurring_names(lines: list[str]) -> set[str]:
    """Find speakers named on lines of their own, as many Substack transcripts do.

    A name must have two words and recur, which rules out one-off headings and repeated
    one-word replies such as "Yes".
    """
    counts = Counter(
        line
        for line in lines
        if _BARE_NAME.match(line)
        and len(line.split()) > 1
        and line[-1].isalnum()
        and line.casefold() not in _NOT_SPEAKERS
    )
    return {line for line, count in counts.items() if count > 1}


def _has_repeat_speaker(lines: list[str], recurring: set[str]) -> bool:
    """Say whether anyone speaks twice. A rolling caption repeating its line does not count."""
    labels = (_read_label(line, recurring)[0] for line, _ in groupby(lines))
    return any(count > 1 for count in Counter(filter(None, labels)).values())


def _label_reader(lines: list[str]) -> Callable[[str], tuple[str | None, float | None, str]]:
    """Build the function that reads speaker labels in one document.

    A line alone cannot show that it holds a label. "Madhouse: A Tragic Tale" opened a caption
    in a real track, and since a speaker carries down until the next label, that title took
    half the episode. So labels count only if they are common across the document, and if a
    speaker comes back, since one line clears any share of a text in 40 paragraphs. Rolling
    repeats inflate the lines as well as the labels, which leaves the share a fair measure.
    """
    filled = [line for line in lines if line]
    recurring = _recurring_names(filled)
    labelled = sum(1 for line in filled if _read_label(line, recurring)[0])
    if labelled < MIN_LABELLED_LINE_SHARE * len(filled) or (
        len(filled) >= MIN_LINES_TO_JUDGE_LABELS and not _has_repeat_speaker(filled, recurring)
    ):
        return lambda line: (None, None, line)
    return lambda line: _read_label(line, recurring)


def _settle_timing(segments: list[Segment]) -> list[Segment]:
    """Time the whole text or none of it, since a block ID needs every segment timed.

    Stamps that run through the text are its timing, and a title above them takes the first.
    Stamps that stop short, like a chapter list above an untimed body, are not, and would date
    everything below them to the last chapter.
    """
    stamps = [
        index
        for index, segment in enumerate(segments)
        if segment.start is not None and (not index or segment.start != segments[index - 1].start)
    ]
    if not stamps:
        return segments
    words = [len(segment.text.split()) for segment in segments]
    if 2 * sum(words[stamps[0] : stamps[-1] + 1]) < sum(words):
        return [segment.model_copy(update={"start": None}) for segment in segments]
    first = segments[stamps[0]].start
    return [
        segment if segment.start is not None else segment.model_copy(update={"start": first})
        for segment in segments
    ]


def parse_plain_text(text: str) -> list[Segment]:
    """Parse text into one segment per line, tracking speakers and any timestamps.

    Lines stay separate so that paragraph building can break a long turn at sentence ends.
    A timestamp carries down to later lines, or one untimed line would untime the transcript.
    """
    lines = (" ".join(line.split()) for line in text.lstrip(_BOM).splitlines())
    stamped = [_read_stamp(line) for line in lines if line]
    read_label = _label_reader([line for _, line in stamped])
    segments: list[Segment] = []
    speaker: str | None = None
    start: float | None = None
    for stamp, line in stamped:
        name, named_stamp, spoken = read_label(line)
        speaker = name or speaker
        if stamp is not None:
            start = stamp
        elif named_stamp is not None:
            start = named_stamp
        if spoken:
            segments.append(Segment(start=start, speaker=speaker, text=spoken))
    return _settle_timing(segments)


def parse_any(body: str) -> list[Segment]:
    """Parse a body by what it holds, because feeds often mislabel transcript files.

    Raises ValueError for a PDF, or for a body that opens with "{" but is not JSON.
    """
    text = body.lstrip(_LEADING_BLANKS)
    if text.startswith("%PDF"):
        raise ValueError("a PDF, not a text transcript")
    if text.startswith("WEBVTT"):
        return parse_vtt(text)
    if text.startswith("{"):
        return parse_podcast_json(text)
    if text.startswith("["):
        # A bracket can also open plain text, as in "[00:12] Alice: Hi." or "[Music]".
        with suppress(ValueError):
            return parse_podcast_json(text)
    if is_markup(text):
        return parse_html_transcript(text)
    if _CUE_TIMING.search(text):
        return parse_srt(text)
    return parse_plain_text(text)
