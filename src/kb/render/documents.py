"""Paper, report, book and dataset notes."""

from __future__ import annotations

from kb.papers import normalize_doi
from kb.render.library import Document, Library
from kb.render.markup import (
    blocks,
    bullets,
    defuse,
    inline,
    optional,
    pillar_tags,
    plain,
    section,
    web_link,
    web_url,
)
from kb.render.writer import GeneratedNote

DEFAULT_IMPORTANCE = "supporting"


def _citation(author: str, year: int | None, title: str, venue: str = "") -> str:
    lead = " ".join(part for part in (plain(author), f"({year})" if year else "") if part)
    parts = [f"{lead}." if lead else "", f"*{plain(title)}*."]
    if venue:
        parts.append(f"{plain(venue).rstrip('.')}.")
    return " ".join(part for part in parts if part)


def _source_link(fields: dict, doi: str | None = None) -> str:
    if doi:
        return web_link(f"doi:{doi}", f"https://doi.org/{doi}")
    return web_link("Source", fields.get("url") or fields.get("pdf_url"))


def _finding(finding: dict) -> str:
    page = f" (p. {finding['page']})" if finding["page"] else ""
    item = f"- {inline(finding['text'])}{page}"
    return f"{item}\n  > {plain(finding['quote'])}" if finding["quote"] else item


def _sections_of(library: Library, mined: dict) -> list[str]:
    models = (
        f"**{inline(model['name'])}:** {inline(model['explanation'])}"
        for model in mined["mental_models"]
    )
    return [
        section("Summary", mined["summary"].strip()),
        section("Question", mined["question"].strip()),
        section("Method", mined["method"].strip()),
        section("Findings", "\n".join(_finding(finding) for finding in mined["findings"])),
        section("Mental Models", bullets(models)),
        section("Limitations", bullets(inline(item) for item in mined["limitations"])),
        section("Implications", bullets(inline(item) for item in mined["implications"])),
        section("Concepts", library.concept_bullets(mined["concepts"])),
    ]


def _why(fields: dict) -> str:
    return section("Why It Matters", (fields.get("why") or "").strip())


def _unmined_sections(fields: dict) -> list[str]:
    return [_why(fields), section("Abstract", defuse((fields.get("abstract") or "").strip()))]


def document_note(library: Library, document: Document) -> GeneratedNote:
    """Build a paper or report note. `fulltext` is what mining actually read, else false."""
    fields = document.fields
    title = library.titles.get(document.title_key)
    mined = library.read_extraction(library.paths.mined_papers, document.id)
    pillars = mined["pillars"] if mined is not None else fields.get("pillars") or []
    year = fields.get("year")
    # Downloaded text. Lint reads links in frontmatter too, so it must be inert there as well.
    doi = plain(normalize_doi(fields.get("doi")) or "")

    if document.kind == "paper":
        authors = [plain(author) for author in fields.get("authors") or []]
        venue = plain(fields.get("venue") or "")
        citation = _citation(", ".join(authors), year, fields["title"], venue)
        identity = {"authors": authors, "year": year, **optional(venue=venue, doi=doi)}
        folder = library.paths.lib_papers
    else:
        publisher = fields.get("publisher") or fields.get("venue")  # the catalog's spelling
        publisher = plain(publisher) if publisher else None
        citation = _citation(publisher or "", year, fields["title"])
        identity = {"publisher": publisher, "year": year, **optional(doi=doi)}
        folder = library.paths.lib_reports

    meta = {
        "type": document.kind,
        "title": title,
        **identity,
        **optional(url=web_url(fields.get("url"))),
        "importance": fields.get("importance") or DEFAULT_IMPORTANCE,
        "fulltext": bool(mined["fulltext"]) if mined is not None else False,
        **optional(
            pillars=pillars,
            tags=pillar_tags(pillars),
            signal=mined["signal"] if mined is not None else None,
        ),
        "status": "seed" if mined is None else "draft",
    }
    sections = _unmined_sections(fields) if mined is None else _sections_of(library, mined)
    body = blocks(citation, _source_link(fields, doi), *sections)
    return GeneratedNote(folder / f"{title}.md", meta, body, partial=document.id in library.partial)


def book_note(library: Library, document: Document) -> GeneratedNote:
    fields = document.fields
    title = library.titles.get(document.title_key)
    authors = fields.get("authors") or []
    pillars = fields.get("pillars") or []
    meta = {
        "type": "book",
        "title": title,
        **optional(
            authors=authors,
            year=fields.get("year"),
            publisher=fields.get("publisher"),
            url=web_url(fields.get("url")),
            importance=fields.get("importance"),
            pillars=pillars,
            tags=pillar_tags(pillars),
        ),
        "status": "seed",
    }
    citation = _citation(
        ", ".join(authors), fields.get("year"), fields["title"], fields.get("publisher") or ""
    )
    body = blocks(citation, _source_link(fields), _why(fields))
    return GeneratedNote(library.paths.lib_books / f"{title}.md", meta, body)


def dataset_note(library: Library, document: Document) -> GeneratedNote:
    fields = document.fields
    title = library.titles.get(document.title_key)
    pillars = fields.get("pillars") or []
    publisher, cadence, access = (fields.get(key) for key in ("publisher", "cadence", "access"))
    meta = {
        "type": "dataset",
        "title": title,
        **optional(
            publisher=publisher,
            url=web_url(fields.get("url")),
            cadence=cadence,
            access=access,
            pillars=pillars,
            tags=pillar_tags(pillars),
        ),
        "status": "seed",
    }
    details = ", ".join(part for part in (cadence, access) if part)
    lead = " ".join(part for part in (publisher, f"({details})" if details else "") if part)
    body = blocks(
        f"{lead}." if lead else "",
        _source_link(fields),
        section("What It Holds", (fields.get("what") or "").strip()),
        _why(fields),
    )
    return GeneratedNote(library.paths.lib_data_sources / f"{title}.md", meta, body)
