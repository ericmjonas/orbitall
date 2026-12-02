"""Add a tab to the Google Doc that explains how to write in it.

The tab sits at the top level of the doc, so it isn't a chapter. Its text is
suggested, not written, so the doc's owner accepts it there. That takes two
runs, because the Docs API doesn't keep formatting on text that is itself a
suggestion: the first run suggests the text, and, once that is accepted, the
second suggests its formatting (headings, and code set in a monospace font).
When the rules change, the same two runs bring a tab written by an earlier
version up to date: the paragraphs that differ, then their formatting.

Keep INTRO and RULES in step with what convert.py and book.py do. In them,
`backticks` mark what is typed as shown, which is set as code.
"""

import difflib
import re

from orbitall.tools.gdoctex.book import flatten
from orbitall.tools.gdoctex.convert import GdocError
from orbitall.tools.gdoctex.fetch import API, api, fetch_doc, session

WRITE_SCOPES = ["https://www.googleapis.com/auth/documents"]
TAB_TITLE = "formatting rules"
ADD_ACCESS = "Editor, to add a tab"
SUGGEST_ACCESS = "Commenter, to suggest; Editor with --direct"
CODE_STYLE = {
    "weightedFontFamily": {"fontFamily": "Roboto Mono"},
    "backgroundColor": {
        "color": {"rgbColor": {"red": 0.94, "green": 0.94, "blue": 0.94}}
    },
}

TITLE = "How to write in this doc"
# Sections of (heading, paragraphs).
INTRO = [
    (
        None,
        [
            "This doc is the book's source. A converter (`orbitall.tools.gdoctex`) "
            "turns it into LaTeX, which is built into the PDF. It reads how the "
            "text is styled, and the marks below. This tab isn't part of the book.",
        ],
    ),
    (
        "How the doc is organized",
        [
            "The book is one tab, and each subtab of it is a chapter, in the order "
            "they are in the doc. A chapter's file is named after its subtab, so "
            "renaming a subtab renames the chapter's file.",
            "A chapter's title is the paragraph with the Title style, or else the "
            "subtab's name. Preface, Foreword and Acknowledgments have no chapter "
            "number.",
            "The book's title is the Title, or else the first Heading 1, of the "
            "book's own tab. The rest of that tab isn't set, so use it for an "
            "outline or notes.",
            "Other top-level tabs, such as this one, are left out. So are subtabs "
            "of a chapter.",
        ],
    ),
]

# Sections of (heading, rows of (what to write in the doc, what the PDF gets)).
RULES = [
    (
        "Headings and text",
        [
            (
                "Heading 1, Heading 2, ...",
                "Numbered sections. Don't type the numbers: an outline number such "
                "as 2.1 or 3. at the start of a heading is dropped.",
            ),
            (
                "A short line that is all bold",
                "A heading, one level below the last one.",
            ),
            ("Bold, italic, underline, strikethrough, links", "The same."),
            (
                "Monospace text; a paragraph that is all monospace",
                "Code; a code block.",
            ),
            ("Bulleted and numbered lists", "The same, with their nesting."),
            ("An indented paragraph", "A block quote."),
            (
                "`quote: The text of the quotation. -- Her Name`",
                "A pull quote, with its source below it.",
            ),
            (
                "`[footnote: text]`, `(footnote: text)` or Insert > Footnote",
                "A footnote.",
            ),
            ("`10^-8`, `x^2`, `->`", "Superscripts; an arrow."),
        ],
    ),
    (
        "Notes to ourselves",
        [
            (
                "Colored text, such as red",
                "Nothing: it stays in the doc and is left out of the PDF. Black and "
                "gray text and links are not notes.",
            ),
            (
                "`[FIXME what is missing]`, `[TODO ...]`",
                "The whole bracket in bold red.",
            ),
            (
                "`FIXME: what is missing.` `TODO(eric): ...`",
                "Red to the end of the sentence.",
            ),
            (
                "`FIXME`, `TODO`, `XXX`, `TBD` or `???` alone",
                "That word in red.",
            ),
            ("Yellow highlight", "Stays highlighted."),
            ("Comments and unaccepted suggestions", "Nothing."),
        ],
    ),
    (
        "Maths",
        [
            ("`$x^2$` or `\\(x^2\\)`", "Maths in the line, written as LaTeX."),
            (
                "`$$...$$`, `\\[...\\]` or `\\begin{align}...\\end{align}`",
                "Displayed maths. It may run over several lines.",
            ),
            ("`\\ce{H2O}`", "Chemistry."),
            (
                "`\\eqref{eq:name}`",
                "The number of the equation with `\\label{eq:name}`.",
            ),
            ("`\\$`", "A dollar sign. Prices such as $5 to $10 are left alone."),
            ("Insert > Equation", "Nothing: type maths as text instead."),
        ],
    ),
    (
        "Boxes and tables",
        [
            ("A table with one cell", "A callout box."),
            (
                "...whose text starts `NOTE:` or another label in capitals",
                "A labelled callout. `WARNING`, `CAUTION` and `RISK` are red.",
            ),
            (
                "A table",
                "A table. Its first row is the header. Merged cells are set unmerged.",
            ),
        ],
    ),
    (
        "Figures",
        [
            (
                "`[[figure: NAME]]` on its own line",
                "The figure `figures/NAME.pdf`, made by a script in the repo.",
            ),
            ("`[[figure: NAME 60%]]`", "The same at 60% of the text's width."),
            (
                "`Figure: The caption.` (the line after a figure)",
                "The figure's caption. The figure is then numbered. The colon is "
                "needed.",
            ),
            (
                "Two or more `[[figure: ...]]` lines in a row",
                "One figure, the panels side by side as (a), (b), ...",
            ),
            (
                "An image, then a line `Figure: The caption.`",
                "A numbered, captioned figure.",
            ),
        ],
    ),
    (
        "References",
        [
            ("`[[ref: NAME]]`", '"Figure 3", linked to the figure NAME.'),
            (
                "`[[ref: section Heading text]]`",
                '"Section 2.1": a section of this chapter, by its heading or the '
                "start of it.",
            ),
            (
                "`[[ref: section CHAPTER: Heading text]]`",
                "A section of another chapter. CHAPTER is that chapter's name: "
                "its subtab's name.",
            ),
            (
                "`[[ref: chapter NAME]]`",
                "\"Chapter 2\", by the chapter's name: its subtab's name.",
            ),
            (
                "`see figure [[ref: NAME]]`",
                '"see figure 3": the word isn\'t repeated.',
            ),
            (
                "`[cite: KEY]` or `[cite: KEY1, KEY2]`",
                'A numbered citation, "[3]", of those entries of `references.bib`. '
                "A key that isn't there is left as typed.",
            ),
        ],
    ),
]


def guide_paragraphs():
    """The guide's paragraphs, as (named style, text with `code` marked)."""
    paras = [("TITLE", TITLE)]
    for heading, texts in INTRO:
        if heading:
            paras += [("NORMAL_TEXT", ""), ("HEADING_1", heading)]
        paras.append(("NORMAL_TEXT", ""))
        paras += [("NORMAL_TEXT", text) for text in texts]
    for heading, rows in RULES:
        paras += [("NORMAL_TEXT", ""), ("HEADING_1", heading), ("NORMAL_TEXT", "")]
        paras += [("NORMAL_TEXT", f"{write}  =>  {get}") for write, get in rows]
    return paras


def guide_text():
    """The guide as plain text, one paragraph a line."""
    return "".join(text.replace("`", "") + "\n" for _, text in guide_paragraphs())


def units(text):
    """The length of `text` as the Docs API counts it: in UTF-16 code units."""
    return len(text.encode("utf-16-le")) // 2


def format_requests(tab_id, start=1):
    """The requests that format the guide's text, which starts at index
    `start` of the tab: its headings' styles, and its code."""
    requests, index = [], start
    for style, text in guide_paragraphs():
        pieces = re.split(r"`([^`]*)`", text)  # odd pieces are code
        begin = index
        for n, piece in enumerate(pieces):
            end = index + units(piece)
            if n % 2 and piece:
                span = {"startIndex": index, "endIndex": end, "tabId": tab_id}
                requests.append(
                    {
                        "updateTextStyle": {
                            "range": span,
                            "textStyle": CODE_STYLE,
                            "fields": "weightedFontFamily,backgroundColor",
                        }
                    }
                )
            index = end
        index += 1  # the paragraph's newline
        if style != "NORMAL_TEXT":
            span = {"startIndex": begin, "endIndex": index, "tabId": tab_id}
            requests.append(
                {
                    "updateParagraphStyle": {
                        "range": span,
                        "paragraphStyle": {"namedStyleType": style},
                        "fields": "namedStyleType",
                    }
                }
            )
    return requests


def tab_state(tab):
    """What a tab holds, read with its suggestions shown inline: its text,
    whether it has a suggestion still to accept or reject, the index its text
    starts at, and, for format_missing, its paragraphs' styles by their start
    index and its runs as (start, end, font)."""
    paras = [
        block
        for block in tab.get("documentTab", {}).get("body", {}).get("content", [])
        if "paragraph" in block
    ]
    runs = [
        el
        for block in paras
        for el in block["paragraph"].get("elements", [])
        if "textRun" in el
    ]
    pending = any(
        key.startswith("suggested") and value
        for node in [block["paragraph"] for block in paras]
        + [el["textRun"] for el in runs]
        for key, value in node.items()
    )
    return {
        "text": "".join(el["textRun"].get("content", "") for el in runs),
        "pending": pending,
        "start": runs[0].get("startIndex", 1) if runs else 1,
        "styles": {
            block.get("startIndex", 1): block["paragraph"]
            .get("paragraphStyle", {})
            .get("namedStyleType", "NORMAL_TEXT")
            for block in paras
        },
        "runs": [
            (
                el.get("startIndex", 1),
                el["endIndex"],
                el["textRun"]
                .get("textStyle", {})
                .get("weightedFontFamily", {})
                .get("fontFamily"),
            )
            for el in runs
            if "endIndex" in el
        ],
    }


def format_missing(tab_id, state):
    """The requests of format_requests that the tab's text still needs."""
    font = CODE_STYLE["weightedFontFamily"]["fontFamily"]
    missing = []
    for request in format_requests(tab_id, state["start"]):
        ((kind, value),) = request.items()
        first, last = value["range"]["startIndex"], value["range"]["endIndex"]
        if kind == "updateParagraphStyle":
            done = (
                state["styles"].get(first) == value["paragraphStyle"]["namedStyleType"]
            )
        else:
            done = all(
                run_font == font
                for start, end, run_font in state["runs"]
                if start < last and end > first
            )
        if not done:
            missing.append(request)
    return missing


def text_requests(tab_id, state):
    """The requests that turn the tab's text into the guide's, a paragraph at a
    time, leaving alone the paragraphs that are the same. They are in order
    from the end of the tab, so that each one's indexes still hold."""
    old = state["text"].rstrip("\n").split("\n")
    new = guide_text().rstrip("\n").split("\n")
    starts = [state["start"]]
    for para in old:
        starts.append(starts[-1] + units(para) + 1)
    requests = []
    matcher = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for tag, i1, i2, j1, j2 in reversed(matcher.get_opcodes()):
        if tag == "equal":
            continue
        if i2 == len(old):
            # The tab's last newline can't be deleted or written after: take
            # the newline before these paragraphs instead of the one after.
            first, last = starts[i1] - 1, starts[i2] - 1
            text = "".join("\n" + para for para in new[j1:j2])
        else:
            first, last = starts[i1], starts[i2]
            text = "".join(para + "\n" for para in new[j1:j2])
        if last > first:
            span = {"startIndex": first, "endIndex": last, "tabId": tab_id}
            requests.append({"deleteContentRange": {"range": span}})
        if text:
            location = {"index": first, "tabId": tab_id}
            requests.append({"insertText": {"location": location, "text": text}})
    return requests


def top_level_tab(doc, title):
    for tab in doc.get("tabs", []):
        if (
            tab.get("tabProperties", {}).get("title", "").strip().lower()
            == title.lower()
        ):
            return tab
    return None


def suggest_guide(doc_id, creds_path, title=TAB_TITLE, direct=False):
    """Put the guide in the doc's top-level tab `title`, adding the tab if the
    doc has none. What it does depends on what the tab holds:

      * nothing: the guide's text is suggested ("text");
      * the guide as an earlier version wrote it: the paragraphs that differ
        are suggested ("text changes");
      * the guide's text: the formatting it lacks is suggested ("formatting"),
        or nothing is sent if it lacks none ("nothing").

    A tab with a suggestion still to accept or reject, or with other text, is
    left alone. With `direct` the doc itself is edited, text and formatting at
    once. Returns (the tab's id, whether it was added, what was sent)."""
    sess = session(creds_path, WRITE_SCOPES)
    update = API + doc_id + ":batchUpdate"
    doc = fetch_doc(doc_id, creds_path, "SUGGESTIONS_INLINE", sess)
    for tab in flatten(doc.get("tabs", [])):
        same = tab.get("tabProperties", {}).get("title", "").strip().lower()
        if same == title.lower() and tab is not top_level_tab(doc, title):
            raise GdocError(
                f"the tab {title!r} is a subtab; a subtab of the book would be a "
                "chapter. Move it to the top level, or give another --title."
            )
    tab = top_level_tab(doc, title)
    created = tab is None
    if tab is None:
        request = {"addDocumentTab": {"tabProperties": {"title": title}}}
        try:
            reply = api(sess, "POST", update, ADD_ACCESS, json={"requests": [request]})
        except GdocError as error:
            raise GdocError(
                f"{error}\n  Or add an empty tab named {title!r} to the doc "
                "yourself, at the top level, and run this again: Commenter "
                "access is enough to suggest its text."
            ) from None
        tab_id = reply["replies"][0]["addDocumentTab"]["tabProperties"]["tabId"]
        state = tab_state({})
    else:
        tab_id = tab["tabProperties"]["tabId"]
        state = tab_state(tab)

    def send(requests):
        body = {"requests": requests}
        if not direct:
            body["writeControl"] = {"writeMode": "SUGGEST"}
        api(sess, "POST", update, SUGGEST_ACCESS, json=body)

    text = state["text"]
    if not text.strip():
        location = {"index": 1, "tabId": tab_id}
        requests = [{"insertText": {"location": location, "text": guide_text()}}]
        sent = "text"
        if direct:
            requests += format_requests(tab_id)
            sent = "text and formatting"
        send(requests)
    elif state["pending"]:
        raise GdocError(
            f"the tab {title!r} has suggestions that are still open. Accept or "
            "reject them in the doc, then run this again."
        )
    elif text.strip() == guide_text().strip():
        requests = format_missing(tab_id, state)
        sent = "formatting" if requests else "nothing"
        if requests:
            send(requests)
    elif text.split("\n")[0].strip() != TITLE:
        raise GdocError(
            f"the tab {title!r} has text that isn't these rules, so nothing was "
            f"sent. The rules' tab starts {TITLE!r}."
        )
    else:
        send(text_requests(tab_id, state))
        sent = "text changes"
        if direct:  # the text is in place now, so it can be formatted
            doc = fetch_doc(doc_id, creds_path, "SUGGESTIONS_INLINE", sess)
            requests = format_missing(tab_id, tab_state(top_level_tab(doc, title)))
            if requests:
                send(requests)
            sent = "text changes and formatting"
    return tab_id, created, sent
