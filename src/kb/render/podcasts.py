"""Transcript, episode and show notes."""

from __future__ import annotations

from dataclasses import dataclass

from kb.citations import cite
from kb.mined import TranscriptView
from kb.models import Episode, Show
from kb.paragraphs import Paragraph, to_paragraphs
from kb.render.library import Library
from kb.render.markup import (
    blocks,
    bullets,
    defuse,
    inline,
    optional,
    pillar_tags,
    plain,
    section,
    table,
    web_link,
    web_url,
)
from kb.render.writer import GeneratedNote
from kb.textutil import format_ts, safe_title

_NUMBER_HEADERS = ["Metric", "Value", "Unit", "As of", "Region", "Speaker", "Source"]


def _episode_url(episode: Episode) -> str | None:
    return web_url(episode.link) or web_url(episode.audio_url)


def _paragraph_line(paragraph: Paragraph, timed: bool = True) -> str:
    """Render one paragraph. Lint and Obsidian need the block ID as the line's last token."""
    parts = []
    if timed and paragraph.start is not None:
        parts.append(f"**[{format_ts(paragraph.start)}]**")
    if paragraph.speaker:
        parts.append(f"**{inline(paragraph.speaker)}:**")
    parts.append(inline(paragraph.text))
    return f"{defuse(' '.join(parts))} ^{paragraph.block}"


PREVIEW_WARNING = (
    "> [!warning] Free preview\n"
    "> The publisher's public audio is only the preview of a paid episode, so this transcript "
    "stops early. A topic missing here may still be in the full episode."
)


def _coverage(episode: Episode) -> dict[str, str]:
    return {"coverage": "free-preview"} if episode.is_free_preview else {}


def _preview_warning(episode: Episode) -> str:
    return PREVIEW_WARNING if episode.is_free_preview else ""


PLACEHOLDER_WARNING = (
    "> [!warning] Untimed\n"
    "> The publisher's timeline is a placeholder that ends minutes into a long episode, so "
    "this transcript shows no times and citations into it are labelled untimed."
)


def transcript_note(library: Library, episode: Episode) -> GeneratedNote:
    show = library.shows[episode.show_id]
    transcript = library.read_transcript(episode)
    placeholder = TranscriptView(transcript, episode.duration_sec).placeholder_timing
    title = library.transcript_title(episode)
    episode_link = f"[[{library.titles.get(episode.id)}]]"
    meta = {
        "type": "transcript",
        "title": title,
        "show": show.name,
        "date": episode.date.isoformat(),
        "episode": episode_link,
        "transcript_source": transcript.source,
        **optional(engine=transcript.engine),
        "word_count": transcript.word_count,
        **optional(episode_url=_episode_url(episode)),
        **_coverage(episode),
        **optional(timing="placeholder" if placeholder else None),
        "status": "draft",
    }
    lines = [
        *filter(None, [_preview_warning(episode), PLACEHOLDER_WARNING if placeholder else ""]),
        f"Episode: {episode_link} · Show: [[{library.show_title(show.id)}]]",
        *(_paragraph_line(item, timed=not placeholder) for item in to_paragraphs(transcript)),
    ]
    path = library.paths.lib_transcripts / library.show_title(show.id) / f"{title}.md"
    return GeneratedNote(path, meta, "\n\n".join(lines), autolinked=False)


@dataclass(frozen=True)
class _Citations:
    """Cites moments in a transcript, in plain text when there is no block to link to.

    TranscriptView resolves them as `kb mined validate` and `kb evidence` do. On its own,
    find_block sends an `at` copied from a block's label to the block before it whenever
    that paragraph starts a fraction into the second.
    """

    note: str | None
    view: TranscriptView | None
    show: str

    def _block(self, moment: str) -> str | None:
        return self.view.block_for(moment) if self.view else None

    @property
    def _timed(self) -> bool:
        return not (self.view and self.view.placeholder_timing)

    def full(self, moment: str) -> str:
        block = self._block(moment)
        if block:
            return cite(self.note, block, self.show, timed=self._timed)
        return f"{self.show} {moment}"

    def short(self, moment: str) -> str:
        block = self._block(moment)
        return cite(self.note, block, timed=self._timed) if block else moment


def _quoted(item: str, quote: str) -> str:
    return f"{item}\n  > {plain(quote)}"


def _attributed(item: dict, citations: _Citations) -> str:
    return f"{plain(item['speaker'])}, {citations.full(item['at'])}"


def _claim(claim: dict, citations: _Citations) -> str:
    source = _attributed(claim, citations)
    grade = f"{claim['kind']}, {claim['confidence']} confidence"
    return _quoted(f"- {inline(claim['text'])} ({source}; {grade})", claim["quote"])


def _prediction(prediction: dict, citations: _Citations) -> str:
    deadline = f" **Deadline:** {prediction['deadline']}." if prediction["deadline"] else ""
    item = f"{inline(prediction['text'])}{deadline} ({_attributed(prediction, citations)})"
    return _quoted(f"- [ ] {item}", prediction["quote"])


def _map_entry(entry: dict, citations: _Citations) -> str:
    title, summary = inline(entry["title"]), inline(entry["summary"])
    return f"{citations.short(entry['at'])} **{title}:** {summary}"


def _model(model: dict, citations: _Citations) -> str:
    return (
        f"**{inline(model['name'])}:** {inline(model['explanation'])} "
        f"({_attributed(model, citations)})"
    )


def _disagreement(item: dict, citations: _Citations) -> str:
    return (
        f"**{inline(item['topic'])}:** {inline(item['position'])} "
        f"Against: {inline(item['against'])} ({_attributed(item, citations)})"
    )


def _number_row(number: dict, citations: _Citations) -> list[object]:
    return [
        number["metric"],
        number["value"],
        number["unit"],
        number["as_of"],
        number["region"],
        plain(number["speaker"] or ""),
        citations.full(number["at"]),
    ]


def _entity(library: Library, entity: dict) -> str:
    return f"{library.linked_name(entity['name'])} ({entity['kind']})"


def _reference(library: Library, reference: dict, citations: _Citations) -> str:
    title = plain(reference["title"])
    note = library.source_title(reference["title"])
    name = f"[[{note}|{title}]]" if note else title
    author = f", {plain(reference['author'])}" if reference["author"] else ""
    return f"{name}{author} ({reference['kind']}, {citations.full(reference['at'])})"


def _guest(library: Library, guest: dict) -> str:
    details = ", ".join(part for part in (guest["role"], guest["org"]) if part)
    link = library.person_link(guest["name"])
    return f"{link} ({plain(details)})" if details else link


def _metadata_line(
    library: Library, episode: Episode, transcript: str | None, guests: str = ""
) -> str:
    parts = [f"[[{library.show_title(episode.show_id)}]]", episode.date.isoformat()]
    if guests:
        parts.append(f"Guests: {guests}")
    parts.append(web_link("Listen", _episode_url(episode)))
    if transcript:
        parts.append(f"[[{transcript}|Transcript]]")
    return " · ".join(part for part in parts if part)


def _mined_body(library: Library, episode: Episode, mined: dict, citations: _Citations) -> str:
    def each(render, field: str) -> list:
        return [render(item, citations) for item in mined[field]]

    guests = ", ".join(_guest(library, guest) for guest in mined["guests"])
    numbers = each(_number_row, "numbers")
    references = (_reference(library, item, citations) for item in mined["references"])
    return blocks(
        _preview_warning(episode),
        f"> {inline(mined['one_liner'])}",
        _metadata_line(library, episode, citations.note, guests),
        section("Summary", mined["summary"].strip()),
        section("Why It Matters", mined["why_it_matters"].strip()),
        section("Episode Map", bullets(each(_map_entry, "sections"))),
        section("Key Claims", "\n".join(each(_claim, "claims"))),
        section("Numbers", table(_NUMBER_HEADERS, numbers) if numbers else ""),
        section("Mental Models", bullets(each(_model, "mental_models"))),
        section("Predictions", "\n".join(each(_prediction, "predictions"))),
        section("Disagreements", bullets(each(_disagreement, "disagreements"))),
        section("Concepts", library.concept_bullets(mined["concepts"])),
        section("Entities", bullets(_entity(library, item) for item in mined["entities"])),
        section("Referenced Sources", bullets(references)),
        section("Open Questions", bullets(inline(item) for item in mined["open_questions"])),
    )


def episode_note(library: Library, episode: Episode) -> GeneratedNote:
    show = library.shows[episode.show_id]
    title = library.titles.get(episode.id)
    transcript = library.transcript_title(episode)
    mined = library.read_extraction(library.paths.mined_episodes, episode.id)
    link = f"[[{transcript}]]" if transcript else None

    meta = {
        "type": "episode",
        "title": title,
        "show": show.name,
        "date": episode.date.isoformat(),
        **optional(
            duration_min=round(episode.duration_sec / 60) if episode.duration_sec else None,
            episode_url=_episode_url(episode),
            transcript=link,
        ),
        **_coverage(episode),
    }
    if mined is None:
        body = blocks(
            _preview_warning(episode),
            _metadata_line(library, episode, transcript),
            defuse(episode.description.strip()),
        )
        return GeneratedNote(library.episode_path(episode), meta | {"status": "seed"}, body)

    meta |= optional(
        guests=[plain(guest["name"]) for guest in mined["guests"]],
        pillars=mined["pillars"],
        tags=pillar_tags(mined["pillars"]),
        signal=mined["signal"],
        sources=[link] if link else None,
    )
    view = (
        TranscriptView(library.read_transcript(episode), episode.duration_sec)
        if transcript
        else None
    )
    citations = _Citations(transcript, view, safe_title(show.name))
    body = _mined_body(library, episode, mined, citations)
    return GeneratedNote(library.episode_path(episode), meta | {"status": "draft"}, body)


def _show_links(show: Show) -> str:
    apple = f"https://podcasts.apple.com/podcast/id{show.apple_id}" if show.apple_id else None
    links = (
        web_link("Website", show.website),
        web_link("RSS", show.rss),
        web_link("Spotify", show.spotify_url),
        web_link("YouTube", show.youtube),
        web_link("Apple Podcasts", apple),
    )
    return bullets(link for link in links if link)


def show_note(library: Library, show: Show) -> GeneratedNote:
    title = library.show_title(show.id)
    catalogued = [episode for episode in library.catalog if episode.show_id == show.id]
    noted = [
        episode
        for episode in reversed(catalogued)  # the catalog runs oldest first
        if (path := library.episode_path(episode)) and path.exists()
    ]
    stats = (
        f"Catalogued episodes: {len(catalogued)}",
        f"Episode notes: {len(noted)}",
        f"Transcripts: {sum(map(library.has_transcript, catalogued))}",
        f"Mined episodes: {sum(map(library.has_extraction, catalogued))}",
    )
    meta = {
        "type": "show",
        "title": title,
        "tier": show.tier,
        "hosts": show.hosts,
        **optional(publisher=show.publisher, pillars=show.pillars, tags=pillar_tags(show.pillars)),
        "status": "draft",
    }
    body = blocks(
        section("Focus", show.focus.strip()),
        section("Perspective", show.perspective.strip()),
        section("Hosts", bullets(map(library.person_link, show.hosts))),
        section("Links", _show_links(show)),
        section("Stats", bullets(stats)),
        section("Episodes", bullets(f"[[{library.titles.get(item.id)}]]" for item in noted)),
    )
    path = library.paths.lib_shows / f"{title}.md"
    return GeneratedNote(path, meta, body, partial=show.id in library.partial)
