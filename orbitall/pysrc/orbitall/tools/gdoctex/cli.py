"""Command line for turning a Google Doc into the book's chapters."""

import json
import os
from pathlib import Path

import click

from orbitall.tools.gdoctex.book import (
    cited_keys,
    convert_book,
    read_bib_keys,
    write_book,
)
from orbitall.tools.gdoctex.convert import GdocError
from orbitall.tools.gdoctex.fetch import download_images, fetch_doc, parse_doc_ref
from orbitall.tools.gdoctex.guide import TAB_TITLE, suggest_guide


CREDS_OPTION = click.option(
    "--creds",
    default=lambda: os.environ.get("GOOGLE_APPLICATION_CREDENTIALS"),
    help="Service-account or user credentials JSON. "
    "Default: $GOOGLE_APPLICATION_CREDENTIALS.",
)


@click.group()
def main():
    """Write a LaTeX book in a Google Doc.

    The book is one tab of the doc, and each of its subtabs is a chapter.
    """


@main.command()
@click.argument("doc", required=False)
@CREDS_OPTION
@click.option(
    "--book",
    "book_dir",
    type=click.Path(file_okay=False, exists=True, path_type=Path),
    default=".",
    help="The book's folder, which holds chapters/ and references.bib.",
)
@click.option(
    "--json",
    "json_path",
    type=click.Path(dir_okay=False, exists=True, path_type=Path),
    help="Convert a saved Docs API response instead of fetching the doc. "
    "Images aren't downloaded again.",
)
@click.option(
    "--dump",
    type=click.Path(dir_okay=False, path_type=Path),
    help="Where to save the fetched API response. Default: build/gdoc.json in the book's folder.",
)
@click.option(
    "--tab", "tab_id", help="The book's tab id, if DOC isn't a link that has one."
)
def sync(doc, creds, book_dir, json_path, dump, tab_id):
    """Turn the Google Doc DOC (a link or an id) into the book's chapters.

    The book is one tab of the doc: the one in the link, else the first. Each
    of its subtabs becomes chapters/<name>.tex, named after the subtab. Share
    the doc with the credentials' account, and enable the Google Docs API in
    its project.
    """
    try:
        if doc:
            doc_id, link_tab = parse_doc_ref(doc)
            tab_id = tab_id or link_tab
        figdir = book_dir / "figures" / "gdoc"
        if json_path:
            data = json.loads(json_path.read_text())

            def images(name, tab):  # the images an earlier run downloaded
                found = sorted((figdir / name).glob("img-*"))
                ids = sorted(tab.get("documentTab", {}).get("inlineObjects", {}))
                by_number = {int(p.stem[4:]): p for p in found}
                return {
                    obj_id: by_number[n].relative_to(book_dir).as_posix()
                    for n, obj_id in enumerate(ids, 1)
                    if n in by_number
                }
        elif doc:
            data = fetch_doc(doc_id, creds)
            dump = dump or book_dir / "build" / "gdoc.json"
            dump.parent.mkdir(parents=True, exist_ok=True)
            dump.write_text(json.dumps(data, indent=1))

            def images(name, tab):
                return download_images(
                    tab.get("documentTab", {}), figdir / name, book_dir
                )
        else:
            raise click.UsageError("give a document link or id, or --json FILE")

        bib = read_bib_keys(book_dir / "references.bib")
        book = convert_book(data, tab_id, cites=bib, images=images)
        written, stale = write_book(book, book_dir)
    except GdocError as error:
        raise click.ClickException(str(error)) from None

    click.echo(f"gdoctex: {book.title!r}: {len(book.chapters)} chapters")
    for chapter in book.chapters:
        conv = chapter.converter
        click.echo(
            f"  chapters/{chapter.name}.tex: {conv.plain_title!r}, "
            f"{len(conv.images)} images, {conv.n_cites} citations, {len(conv.fixmes)} fixmes"
        )
        for text in conv.fixmes:
            click.echo(f"    fixme: {text.strip()[:90]}")
        for text in conv.bad_math:
            click.echo(
                f"    warning: maths that won't compile, shown in red in the PDF: {text[:90]}",
                err=True,
            )
        if conv.unknown_chars:
            chars = " ".join(
                f"{c} (U+{ord(c):04X} x{n})"
                for c, n in sorted(conv.unknown_chars.items())
            )
            click.echo(
                f"    warning: characters the fonts may lack, shown in red in the PDF: {chars}",
                err=True,
            )
    for path in stale:
        click.echo(
            f"  deleted {path.relative_to(book_dir)}: the doc no longer has that chapter"
        )
    missing = sorted(cited_keys(data, tab_id) - bib)
    if missing:
        click.echo(
            "gdoctex: warning: not in references.bib, so left as typed: "
            + ", ".join(missing),
            err=True,
        )


@main.command()
@click.argument("doc")
@CREDS_OPTION
@click.option("--title", default=TAB_TITLE, show_default=True, help="The tab's name.")
@click.option(
    "--direct",
    is_flag=True,
    help="Edit the doc itself, text and formatting at once, without suggesting.",
)
def guide(doc, creds, title, direct):
    """Add a tab to the Google Doc DOC that explains how to write in it.

    Run it twice. The first run adds the tab at the top level, so it isn't a
    chapter, and suggests the rules as its text. Accept that in the doc, then
    run it again: it suggests the formatting (headings, and code in a
    monospace font), which a suggestion's own text can't carry.

    Adding the tab needs Editor access to the doc. A tab with that name that
    is still empty is used as it is, and Commenter access is enough to suggest
    into it. A tab with other text is left alone.
    """
    try:
        tab_id, created, sent = suggest_guide(
            parse_doc_ref(doc)[0], creds, title, direct
        )
    except GdocError as error:
        raise click.ClickException(str(error)) from None
    how = "wrote" if direct else "suggested"
    used = "added the tab" if created else "used the tab"
    if sent == "nothing":
        click.echo(
            f"gdoctex: the tab {title!r} ({tab_id}) is up to date; nothing was sent"
        )
        return
    click.echo(
        f"gdoctex: {used} {title!r} ({tab_id}) and {how} the rules' {sent} there"
    )
    if not direct and sent.startswith("text"):
        click.echo(
            "  Accept it in the doc, then run this again to suggest its formatting."
        )
