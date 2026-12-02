"""Test the Google Doc converter on made-up documents, in the Docs API's shape.

Nothing here contacts Google.
"""

import json

import pytest
from click.testing import CliRunner
from orbitall.tools.gdoctex import GdocError, convert_book, write_book
from orbitall.tools.gdoctex.book import BOOK_FILE, read_bib_keys
from orbitall.tools.gdoctex.cli import main
from orbitall.tools.gdoctex.convert import MARKER
from orbitall.tools.gdoctex.fetch import parse_doc_ref

RED = {"foregroundColor": {"color": {"rgbColor": {"red": 0.8}}}}


def para(*runs, style="NORMAL_TEXT", **extra):
    """A paragraph. Each run is its text, or (text, text style)."""
    elements = []
    for run in runs:
        text, text_style = (run, {}) if isinstance(run, str) else run
        elements.append({"textRun": {"content": text, "textStyle": text_style}})
    elements[-1]["textRun"]["content"] += "\n"
    return {
        "paragraph": {
            "elements": elements,
            "paragraphStyle": {"namedStyleType": style},
            **extra,
        }
    }


def tab(tab_id, title, *content, children=(), **doc_tab):
    return {
        "tabProperties": {"tabId": tab_id, "title": title},
        "documentTab": {"body": {"content": list(content)}, **doc_tab},
        "childTabs": list(children),
    }


def make_doc(*chapters):
    book = tab("t.0", "book", para("My Book", style="HEADING_1"), children=chapters)
    notes = tab("t.notes", "notes", para("Not part of the book"))
    return {"title": "the doc", "tabs": [book, notes]}


def convert(*content, **doc_tab):
    """The TeX of a one-chapter book whose chapter, "Methods", has `content`."""
    doc = make_doc(tab("t.1", "Methods", *content, **doc_tab))
    return convert_book(doc, cites={"knownkey"}).chapters[0].tex


def test_each_subtab_is_a_chapter():
    doc = make_doc(
        tab("t.1", "preface", para("Preface", style="TITLE"), para("Hello.")),
        tab(
            "t.2",
            "Basis sets!",
            para("Basis Sets", style="TITLE"),
            para("Gaussians", style="HEADING_2"),
            para("Contraction", style="HEADING_4"),
        ),
    )
    book = convert_book(doc)
    assert book.title == "My Book"
    assert [ch.name for ch in book.chapters] == ["preface", "basis-sets"]
    preface, basis = (ch.tex for ch in book.chapters)
    assert preface.startswith(MARKER)
    assert "\\chapter*{Preface}" in preface and "{chapter}{Preface}" in preface
    assert "Not part of the book" not in preface + basis
    assert "\\chapter{Basis Sets}\n\\label{ch:basis-sets}" in basis
    # The heading levels in use are closed up: Heading 2 and 4 are levels 1 and 2.
    assert "\\section{Gaussians}\n\\label{sec:basis-sets-gaussians}" in basis
    assert "\\subsection{Contraction}" in basis


def test_title_is_the_title_paragraph_else_the_tabs_name():
    tex = convert(para("Text."), para("How we did it", style="TITLE"))
    assert "\\chapter{How we did it}\n\\label{ch:methods}\n\nText." in tex
    # Without a Title the tab's name is used, and no line of the text is dropped:
    # a first heading that repeats the name is a section like any other.
    tex = convert(
        para("Methods", style="HEADING_1"),
        para("Basics", style="HEADING_2"),
    )
    assert "\\chapter{Methods}\n\\label{ch:methods}\n\n\\section{Methods}" in tex
    assert "\\subsection{Basics}" in tex


def test_only_outline_numbers_are_dropped_from_headings():
    tex = convert(
        para("2 electron integrals", style="HEADING_1"),
        para("2.1 Scope", style="HEADING_1"),
        para("3. Results", style="HEADING_1"),
        para("C. elegans data", style="HEADING_1"),
    )
    for heading in ("2 electron integrals", "Scope", "Results", "C. elegans data"):
        assert "\\section{%s}" % heading in tex
    assert "\\label{sec:methods-2-electron-integrals}" in tex


def test_a_caption_needs_its_colon_and_a_plain_paragraph():
    tex = convert(
        para("[[figure: one]]"),
        para("Figures like this one are common."),
        para("[[figure: two]]"),
        para("Figuring it out", style="HEADING_1"),
        para("[[figure: three]]"),
        para("Fig. 3. The third."),
    )
    assert "Figures like this one are common." in tex
    assert "\\section{Figuring it out}" in tex
    assert tex.count("\\caption") == 1 and "\\caption{The third.}" in tex


def test_monospace_in_a_table_cell_is_code_in_the_line():
    mono = {"weightedFontFamily": {"fontFamily": "Courier New"}}

    def cell(*runs):
        return {"content": [para(*runs)]}

    rows = [
        {"tableCells": [cell("Name"), cell("Does")]},
        {"tableCells": [cell(("scf_run", mono)), cell("Runs it.")]},
    ]
    tex = convert({"table": {"tableRows": rows}}, para(("x = 1", mono)))
    assert "\\texttt{scf\\_run} & Runs it. \\\\" in tex
    assert tex.count("\\begin{verbatim}") == 1  # the paragraph outside the table


def test_the_book_is_the_tab_in_the_link():
    doc = make_doc(tab("t.1", "one", para("Text.")))
    doc["tabs"].append(
        tab("t.other", "other", children=[tab("t.9", "nine", para("Nine."))])
    )
    assert [ch.name for ch in convert_book(doc, "t.other").chapters] == ["nine"]
    with pytest.raises(GdocError, match="no tab"):
        convert_book(doc, "t.missing")
    with pytest.raises(GdocError, match="no subtabs"):
        convert_book(doc, "t.notes")


def test_text_conventions():
    tex = convert(
        para(
            "Cost is 50% & rising (footnote: roughly) [footnote: or so], see x^2 -> y."
        ),
        para("Energy $E = mc^2$ and a price of $5 to $10. TODO: check this."),
        para("Seen [cite: knownkey] but not [cite: otherkey]."),
        para("Keep this. ", ("A note to self.", RED)),
        para("bold", style="NORMAL_TEXT"),
    )
    assert r"50\% \& rising\footnote{Roughly.}\footnote{Or so.}" in tex
    assert r"x\textsuperscript{2} $\rightarrow$ y" in tex
    assert r"\(E = mc^2\)" in tex and r"\$5 to \$10" in tex
    assert r"\fixme{TODO: check this.}" in tex
    assert r"\autocite{knownkey}" in tex and "[cite: otherkey]" in tex
    assert "Keep this." in tex and "note to self" not in tex


def test_lists_callouts_and_figures():
    bullet = {"bullet": {"listId": "l1"}}
    cell = {"content": [para("NOTE: Mind the gap.")]}
    tex = convert(
        para("one", **bullet),
        para("two", **bullet),
        {"table": {"tableRows": [{"tableCells": [cell]}]}},
        para("[[figure: orbitals 60%]]"),
        para("Figure: The orbitals."),
        para("See figure [[ref: orbitals]] and [[ref: chapter methods]]."),
        lists={"l1": {"listProperties": {"nestingLevels": [{"glyphType": "DECIMAL"}]}}},
    )
    assert "\\begin{enumerate}\n  \\item one\n  \\item two\n\\end{enumerate}" in tex
    assert "\\begin{callout}{NOTE}\nMind the gap.\n\\end{callout}" in tex
    assert "\\docfigure[0.60]{orbitals}" in tex
    assert "\\caption{The orbitals.}\n  \\label{fig:orbitals}" in tex
    assert r"See figure \labelcref{fig:orbitals} and \cref{ch:methods}." in tex


def test_section_refs_stay_in_the_chapter_unless_one_is_named():
    doc = make_doc(
        tab(
            "t.1",
            "one",
            para("Summary", style="HEADING_1"),
            para(
                "See [[ref: section summary]] and [[ref: section Part Two: the meth]]."
            ),
            para("Not [[ref: section the method]] or [[ref: chapter three]]."),
            para(
                "But [[ref: chapter Part Two]] and section [[ref: section two: summary]]."
            ),
        ),
        tab(
            "t.2",
            "Part two",
            para("The Method", style="HEADING_1"),
            para("Summary", style="HEADING_1"),
            para("Here: [[ref: section summary]]."),
        ),
        tab("t.3", "two", para("Summary", style="HEADING_1")),
    )
    one, part_two, _ = (ch.tex for ch in convert_book(doc).chapters)
    assert r"See \cref{sec:one-summary} and \cref{sec:part-two-the-method}." in one
    assert r"\fixme{[unknown section: the method]}" in one
    assert r"\fixme{[unknown chapter: three]}" in one
    assert r"But \cref{ch:part-two} and section \labelcref{sec:two-summary}." in one
    assert r"Here: \cref{sec:part-two-summary}." in part_two


def test_write_book_keeps_hand_written_files(tmp_path):
    chapters = tmp_path / "chapters"
    chapters.mkdir()
    (chapters / "by-hand.tex").write_text("\\chapter{By hand}\n")
    book = convert_book(
        make_doc(tab("t.1", "one", para("One.")), tab("t.2", "two", para("Two.")))
    )
    write_book(book, tmp_path)
    assert (tmp_path / BOOK_FILE).read_text().splitlines()[1:] == [
        "\\title{My Book}",
        "\\newcommand{\\gdocchapters}{%",
        "  \\input{chapters/one}%",
        "  \\input{chapters/two}%",
        "}",
    ]
    # A chapter that has left the doc is deleted; a hand-written one is not.
    stale = write_book(
        convert_book(make_doc(tab("t.2", "two", para("Two.")))), tmp_path
    )
    assert stale[1] == [chapters / "one.tex"]
    assert sorted(p.name for p in chapters.iterdir()) == ["by-hand.tex", "two.tex"]
    # A chapter with a hand-written file's name is refused, and nothing changes.
    clash = convert_book(
        make_doc(tab("t.3", "By hand", para("New.")), tab("t.4", "four"))
    )
    with pytest.raises(GdocError, match="hand-written"):
        write_book(clash, tmp_path)
    assert (chapters / "by-hand.tex").read_text() == "\\chapter{By hand}\n"
    assert not (chapters / "four.tex").exists()


def test_command_line_converts_a_saved_response(tmp_path):
    (tmp_path / "references.bib").write_text("@article{knownkey,\n  title = {T},\n}\n")
    saved = tmp_path / "gdoc.json"
    saved.write_text(
        json.dumps(make_doc(tab("t.1", "one", para("See [cite: knownkey]."))))
    )
    result = CliRunner().invoke(
        main, ["sync", "--json", str(saved), "--book", str(tmp_path)]
    )
    assert result.exit_code == 0, result.output
    assert "1 chapters" in result.output
    assert r"\autocite{knownkey}" in (tmp_path / "chapters" / "one.tex").read_text()
    assert read_bib_keys(tmp_path / "references.bib") == {"knownkey"}


def test_parse_doc_ref():
    link = "https://docs.google.com/document/d/abc_-123/edit?tab=t.xyz"
    assert parse_doc_ref(link) == ("abc_-123", "t.xyz")
    assert parse_doc_ref("abc_-123") == ("abc_-123", None)


def test_guide_text_and_formatting():
    from orbitall.tools.gdoctex.guide import (
        format_requests,
        guide_text,
        tab_state,
        top_level_tab,
        units,
    )

    text = guide_text()
    assert text.startswith("How to write in this doc\n") and "`" not in text
    assert "[[figure: NAME 60%]]  =>  The same at 60% of the text's width." in text
    # Each request's range holds what it formats, in a tab whose text starts at 1.
    styled = {}
    for request in format_requests("t.g"):
        ((kind, value),) = request.items()
        span = value["range"]
        assert span["tabId"] == "t.g"
        piece = text[span["startIndex"] - 1 : span["endIndex"] - 1]
        styled.setdefault(kind, []).append(piece)
    assert styled["updateParagraphStyle"][:2] == [
        "How to write in this doc\n",
        "How the doc is organized\n",
    ]
    assert {"[[figure: NAME 60%]]", "\\ce{H2O}", "references.bib"} <= set(
        styled["updateTextStyle"]
    )
    assert units("a\U0001f600") == 3  # the API counts UTF-16 code units

    doc = make_doc(tab("t.1", "one", para("One.")))
    doc["tabs"].append(tab("t.g", "Formatting Rules", para("")))
    guide = top_level_tab(doc, "formatting rules")
    assert guide["tabProperties"]["tabId"] == "t.g"
    assert tab_state(guide)["text"] == "\n" and not tab_state(guide)["pending"]
    assert top_level_tab(doc, "one") is None  # a subtab, which would be a chapter
    # A top-level tab isn't part of the book, whatever it holds.
    guide["documentTab"]["body"]["content"] = [para(line) for line in text.splitlines()]
    assert tab_state(guide)["text"] == text
    assert [ch.name for ch in convert_book(doc).chapters] == ["one"]


def indexed(lines, fonts=None, styles=None):
    """A tab holding `lines`, one run a paragraph, with the indexes the Docs
    API gives. `fonts` and `styles` map a line's number to its font or style."""
    content, index = [], 1
    for n, line in enumerate(lines):
        end = index + len(line) + 1
        block = para(line, style=(styles or {}).get(n, "NORMAL_TEXT"))
        run = block["paragraph"]["elements"][0]
        run.update(startIndex=index, endIndex=end)
        if n in (fonts or {}):
            run["textRun"]["textStyle"] = {
                "weightedFontFamily": {"fontFamily": fonts[n]}
            }
        content.append({**block, "startIndex": index, "endIndex": end})
        index = end
    return tab("t.g", "rules", *content)


def test_guide_formats_only_what_isnt_formatted():
    from orbitall.tools.gdoctex.guide import (
        format_missing,
        format_requests,
        guide_text,
        tab_state,
    )

    lines = guide_text().rstrip("\n").split("\n")
    everything = format_requests("t.g")
    state = tab_state(indexed(lines))
    assert format_missing("t.g", state) == everything
    # The title has its style already, and so has a line that is all code.
    code = lines.index("\\ce{H2O}  =>  Chemistry.")
    state = tab_state(indexed(lines, {code: "Roboto Mono"}, {0: "TITLE"}))
    left = format_missing("t.g", state)
    assert len(left) == len(everything) - 2 and everything[0] not in left
    suggested = indexed(lines)
    suggested["documentTab"]["body"]["content"][0]["paragraph"][
        "suggestedParagraphStyleChanges"
    ] = {"s1": {}}
    assert tab_state(suggested)["pending"]


def test_guide_updates_an_earlier_versions_text():
    from orbitall.tools.gdoctex.guide import guide_text, tab_state, text_requests

    new = guide_text()
    lines = new.rstrip("\n").split("\n")
    # An earlier version: a paragraph worded differently, one that has since
    # gone, one that is new since, and a different last paragraph.
    old = list(lines)
    old[4] = "An older wording."
    old.insert(9, "A rule that has gone.")
    del old[20]
    old[-1] = "An older last line."
    state = tab_state(indexed(old))
    text = "\n".join(old) + "\n"
    for request in text_requests("t.g", state):  # apply them as the API would
        ((kind, value),) = request.items()
        if kind == "deleteContentRange":
            first, last = (
                value["range"]["startIndex"] - 1,
                value["range"]["endIndex"] - 1,
            )
            assert last < len(text)  # never the tab's last newline
            text = text[:first] + text[last:]
        else:
            at = value["location"]["index"] - 1
            assert at < len(text)
            text = text[:at] + value["text"] + text[at:]
    assert text == new
    assert text_requests("t.g", tab_state(indexed(lines))) == []
