"""Turn a Google Doc into the book: one chapter file for each subtab.

The book is one tab of the doc (the one in its link, else the first). Its
title is that tab's Title-styled paragraph, else its first Heading 1, else the
doc's name. The rest of that tab isn't set: use it for an outline or notes.
Each subtab of it is a chapter, in the doc's order. The doc's other tabs are
left out.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path

from orbitall.tools.gdoctex.convert import (
    CITE_RE,
    MARKER,
    Converter,
    GdocError,
    all_text,
    slug,
    warn,
)

# Written into the book's folder; main.tex inputs it. It sets the title and
# defines \gdocchapters, which inputs the chapters in order.
BOOK_FILE = "gdoc-book.tex"
NAME_RE = r"[a-z0-9]+(-[a-z0-9]+)*"  # what `fab book_chapter` accepts


@dataclass
class Chapter:
    name: str  # its file is chapters/<name>.tex
    title: str
    tex: str
    converter: Converter


@dataclass
class Book:
    title: str  # as TeX
    chapters: list[Chapter] = field(default_factory=list)


def flatten(tabs):
    for tab in tabs:
        yield tab
        yield from flatten(tab.get("childTabs", []))


def pick_book_tab(doc, tab_id=None):
    """The tab that is the book: the one with `tab_id`, else the first."""
    tabs = list(flatten(doc.get("tabs", [])))
    if not tabs:
        raise GdocError("the document has no tabs")
    if not tab_id:
        return tabs[0]
    match = [t for t in tabs if t.get("tabProperties", {}).get("tabId") == tab_id]
    if not match:
        raise GdocError(f"the document has no tab {tab_id!r}")
    return match[0]


def chapter_name(title, used):
    """A tab's name as a chapter name: lowercase letters, numbers and hyphens."""
    name = slug(title) or "chapter"
    unique, n = name, 2
    while unique in used:
        unique, n = f"{name}-{n}", n + 1
    used.add(unique)
    return unique


def read_bib_keys(path):
    """The citation keys in a .bib file; none if there is no such file."""
    path = Path(path)
    if not path.is_file():
        return set()
    return set(
        re.findall(r"^\s*@\w+\s*\{\s*([^,\s]+)\s*,", path.read_text(), re.MULTILINE)
    )


def convert_book(doc, tab_id=None, cites=(), images=None):
    """Convert a doc (the Docs API's JSON). `images` maps a chapter's name to
    its {inlineObjectId: path}, or is a function that returns that for
    (name, tab), such as one that downloads them."""
    book_tab = pick_book_tab(doc, tab_id)
    props = book_tab.get("tabProperties", {})
    front = Converter(book_tab.get("documentTab", {}), "book", doc.get("title", ""))
    content = front.tab.get("body", {}).get("content", [])
    title = None
    for wanted in ("TITLE", "HEADING_1"):
        for el in content:
            para = el.get("paragraph")
            if para and title is None and front.named_style(para) == wanted:
                title = front.inline(front.segments(para), heading=True) or None
    book = Book(title or front.escape(doc.get("title", "") or "Untitled"))

    children = book_tab.get("childTabs", [])
    if not children:
        raise GdocError(
            f"the tab {props.get('title', '?')!r} has no subtabs: each subtab is a chapter"
        )
    used, converters = set(), []
    for tab in children:
        tab_title = tab.get("tabProperties", {}).get("title", "")
        if tab.get("childTabs"):
            warn(f"the subtabs of the chapter {tab_title!r} are left out")
        name = chapter_name(tab_title, used)
        chapter_images = (
            images(name, tab) if callable(images) else (images or {}).get(name)
        )
        converters.append(
            Converter(
                tab.get("documentTab", {}), name, tab_title, chapter_images, cites=cites
            )
        )
    # Plan every chapter's headings first, sharing their labels, so that a
    # chapter can cite a section of a later one.
    shared = converters[0]
    for conv in converters:
        conv.section_labels = shared.section_labels
        conv.used_labels = shared.used_labels
        conv.fig_labels = shared.fig_labels
        conv.labels = shared.labels
        conv.chapter_names = used
        conv.plan_headings()
    for conv in converters:
        book.chapters.append(Chapter(conv.name, conv.title, conv.convert(), conv))
    return book


def cited_keys(doc, tab_id=None):
    """Every key cited with [cite: ...] in the book's chapters."""
    return {
        key
        for tab in pick_book_tab(doc, tab_id).get("childTabs", [])
        for text in all_text(tab)
        for group in CITE_RE.findall(text)
        for key in re.split(r"\s*[,;]\s*", group)
    }


def is_generated(path):
    with open(path) as f:
        return f.readline().startswith(MARKER)


def write_book(book, book_dir):
    """Write chapters/<name>.tex for each chapter, and BOOK_FILE. Chapter files
    that an earlier run wrote and the doc no longer has are deleted.
    Hand-written files are never overwritten or deleted. Returns the paths
    written and the paths deleted."""
    book_dir = Path(book_dir)
    chapters = book_dir / "chapters"
    targets = {chapters / f"{ch.name}.tex": ch.tex for ch in book.chapters}
    lines = [
        f"{MARKER} -- don't edit; run `make sync`.",
        r"\title{%s}" % book.title,
        r"\newcommand{\gdocchapters}{%",
    ]
    lines += [r"  \input{chapters/%s}%%" % ch.name for ch in book.chapters]
    targets[book_dir / BOOK_FILE] = "\n".join(lines + ["}"]) + "\n"
    clashes = [p for p in targets if p.exists() and not is_generated(p)]
    if clashes:
        raise GdocError(
            "these files are hand-written, and a chapter of the doc has the same name: "
            + ", ".join(str(p) for p in clashes)
            + "\n  Rename or delete them, or rename the doc's tab. Nothing was written."
        )
    stale = [
        p
        for p in sorted(chapters.glob("*.tex"))
        if p not in targets and is_generated(p)
    ]
    chapters.mkdir(parents=True, exist_ok=True)
    for path, tex in targets.items():
        path.write_text(tex)
    for path in stale:
        path.unlink()
    return list(targets), stale
