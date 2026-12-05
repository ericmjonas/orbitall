# dftiaw2

A LaTeX book built with latexmk, pdfLaTeX and biber. Its text is written in a
Google Doc: `make sync` turns each chapter's tab into `chapters/<name>.tex`.

```
Google Doc ──make sync──▶ chapters/*.tex ──make──▶ build/main.pdf
  one subtab per chapter   gdoc-book.tex   └─make chapter-<name>──▶ build/chapter-<name>.pdf
```

## Quick start

Run these from this folder (`docs/dftiaw2/`), in the project's env
(`micromamba run -n orbitall make ...`, or the worktree's env):

```sh
make sync               # pull the Google Doc into chapters/*.tex
make                    # build the whole book: build/main.pdf
make chapter-preface    # build one chapter by itself, which is much faster
make help               # list every target
```

## Setup

Install a full TeX distribution, such as TeX Live (Linux or macOS) or MacTeX.
`environment.yml` doesn't install one. This project was tested with TeX Live
2025. On Ubuntu, these packages are enough:

```sh
sudo apt-get install latexmk biber poppler-utils texlive-latex-recommended \
  texlive-latex-extra texlive-fonts-recommended texlive-fonts-extra \
  texlive-science texlive-bibtex-extra texlive-pictures texlive-publishers \
  texlive-plain-generic
```

Check that the tools are available:

```sh
latexmk --version
pdflatex --version
biber --version
```

A small installation, such as BasicTeX, may not include all the packages and
fonts listed in `projectstyle.sty`.

## Google Doc

The book is one tab of the doc, and each subtab of that tab is a chapter:

```
book                  the book's tab: its Title (or first Heading 1) is the book's title
├── preface           a subtab is a chapter: chapters/preface.tex
└── introduction      chapters/introduction.tex
questions we have     other tabs are left out
```

- A chapter's file and label are named after its subtab: the subtab "Basis sets"
  becomes `chapters/basis-sets.tex`, labeled `ch:basis-sets`. Renaming a subtab
  renames its file.
- A chapter's title is its Title-styled paragraph, or else the subtab's name.
  Nothing else in the tab is taken as the title.
  Preface, Foreword and Acknowledgments are set without a number.
- Chapters are in the doc's order. The rest of the book's own tab isn't set, so
  use it for an outline or notes. Subtabs of a chapter are left out.

`make sync` reads the doc with a Google service account's key. To set it up:

1. In a Google Cloud project, enable the Google Docs API, create a service
   account (it needs no roles) and download a JSON key for it. Keep the key out
   of the repo.
2. Share the doc with the service account's email, as Viewer.
3. Tell `make sync` where the key is. It uses `$GOOGLE_APPLICATION_CREDENTIALS`
   if that's set. Otherwise, create `local.mk` in this folder, which Git
   ignores:

   ```make
   CREDS := <path to the key>.json
   ```

The doc's link, `GDOC`, is in the `Makefile`. To sync from another doc, such as
a test copy, set `GDOC` in `local.mk` or on the command line
(`make sync GDOC=<link>`).

`make sync` writes `chapters/<name>.tex` for every chapter, and `gdoc-book.tex`,
which holds the title and the list of chapters. Commit them, so the book builds
without the doc. **Don't edit these files: change the doc and sync again.** Each
starts with a line that says it's generated. `make sync` never overwrites or
deletes a file without that line, and it deletes a generated chapter once the doc
no longer has it. The doc's images go in `figures/gdoc/<chapter>/`.

`make resync` converts the doc as last fetched (`build/gdoc.json`) again,
without the network. The converter is `orbitall.tools.gdoctex`, in
`orbitall/pysrc/`.

### Writing conventions

`make guide` puts these rules in the doc itself, as suggestions for you to
accept there. Run it twice: the first run adds a top-level tab named
"formatting rules" (or `make guide TITLE="another name"`) and suggests the
rules as its text. Accept that, and the second run suggests the formatting:
headings, and code in a monospace font. After the rules change, the same two
runs bring the tab up to date: the paragraphs that differ, then their
formatting. Adding the tab needs Editor access for
the service account. With Commenter access, add an empty tab with that name
yourself, then run it. A tab with other text, or with suggestions still open, is left alone. The rules' text is in
`orbitall/pysrc/orbitall/tools/gdoctex/guide.py`; keep it and this table in step
with the converter.

| Write this in the doc | Get this in the PDF |
|---|---|
| Title style | The chapter's title |
| Heading 1–4 | Numbered sections. Don't type section numbers: an outline number such as `2.1` or `3.` at the start of a heading is dropped. |
| A short line that is all bold | A heading, one level below the last one |
| `[FIXME what is missing]`, `[TODO ...]` | The whole bracket in orange, and a line in the list of corrections at the front |
| `FIXME: what is missing.`, `TODO(eric): ...` | The same, to the end of the sentence |
| `FIXME`, `TODO`, `XXX`, `TBD`, `???` alone | The same, for that word |
| Yellow highlight | Stays highlighted |
| Colored text, such as red | Nothing: it's a note to ourselves, kept in the doc and left out of the PDF. Black and gray text and links are not notes. |
| `[footnote: text]`, `(footnote: text)` or Insert → Footnote | A footnote |
| A one-cell table | A callout box, with red rules on its sides |
| ...starting `NOTE: ` or another label in capitals | A callout that starts with that label in bold |
| A paragraph starting `quote:`, ending `-- Name` | A small italic quotation at the right, with its source under a rule |
| An indented paragraph | A block quote |
| A table | A table; its first row is the header |
| An image, then a line `Figure: caption` | A numbered, captioned figure. The colon is needed. |
| `[[figure: NAME]]` on its own line | `figures/NAME.pdf` (see Figures) |
| `[[figure: NAME 60%]]` | The same at 60% of the text width |
| Two or more `[[figure: ...]]` lines in a row, then `Figure: caption` | One figure, the panels side by side as (a), (b), ... |
| `[[ref: NAME]]` | "Figure 3", linked to that figure |
| `[[ref: section Heading text]]` | "Section 2.1": a section of this chapter, by its heading or the start of it |
| `[[ref: section CHAPTER: Heading text]]` | A section of another chapter. CHAPTER is that chapter's name: its subtab's name. |
| `[[ref: chapter NAME]]`, `[[ref: appendix NAME]]` | "Chapter 2", "Appendix A", by the chapter's name |
| `[cite: KEY]`, `[cite: KEY1, KEY2]` | A numbered citation of those entries of `references.bib` |
| Monospace text; a monospace paragraph | Code; a code block |
| `$x^2$`, `$$...$$`, `\begin{align}...` | Maths, written as LaTeX |
| `\ce{H2O}`, `\eqref{eq:one}` | Chemistry; an equation reference |
| `10^-8`, `->` | A superscript; an arrow |

Not carried over: Docs comments, colored text (see above), unaccepted
suggestions, equations made with Insert → Equation (type maths as text
instead) and merged table cells. `make sync` prints every FIXME it found, and
warns about maths that won't compile and characters the fonts lack. Both are
shown in color in the PDF.

## Build

Run these from this folder (`docs/dftiaw2/`), so latexmk uses its
`.latexmkrc`:

```sh
latexmk                          # build build/main.pdf
open build/main.pdf              # open it (macOS)
xdg-open build/main.pdf          # open it (Linux)
latexmk -pvc                     # rebuild when files change; Ctrl-C to stop
latexmk -g                       # rebuild even if nothing changed
latexmk -c                       # remove most build files but keep the PDF
latexmk -C                       # remove the PDF too
```

latexmk runs pdfLaTeX and biber as many times as needed. `latexmk -pvc` may open
its own PDF viewer. All output goes in `build/`, which Git ignores. To share a
PDF, copy it out of `build/`.

From anywhere in the repo, in the project's env, you can also run:

```sh
fab book_build             # the whole book: build/main.pdf
fab book_chapter:<name>    # one chapter: build/chapter-<name>.pdf
```

`make` and `make chapter-<name>` (or `make chapter NAME=<name>`) do the same
from this folder. `make chapters` builds every chapter by itself, and
`make watch NAME=<name>` rebuilds one chapter as its file changes.

## Chapters

**Split the book into lots of chapters, each in its own file,
`chapters/<name>.tex`. Every chapter must also build by itself.** Use lowercase
letters, numbers and hyphens in names, such as `basis-sets`.

`chapter.tex` is the wrapper that builds a single chapter, with the same style and
references as the book. All chapters share it, so don't copy or edit it for each
one. For example, this builds `chapters/introduction.tex`:

```sh
fab book_chapter:introduction
```

To add a chapter, add a subtab to the doc and run `make sync` (see Google Doc).
A chapter can also be written by hand in LaTeX:

1. Create `chapters/<name>.tex`. Start it with `\chapter{...}` and
   `\label{ch:<name>}`. Don't add `\documentclass`, a preamble or
   `\begin{document}`.
2. Add `\input{chapters/<name>}` to `main.tex`, where it belongs in the book. Put
   appendices after `\startappendices`.
3. Build the chapter by itself, then the whole book, and check both PDFs.

Put packages and commands that chapters need in `projectstyle.sty`, not in
`main.tex` or a chapter, so they work both ways. Paths start from this folder, not
from `chapters/`.

A chapter built by itself is always numbered 1, even if it's an appendix.
References to other chapters show as `??`, but they work in the whole book.
References within the chapter should always work.

## Files

- `Makefile`: `make sync`, and the builds
- `local.mk`: optional; this machine's key for `make sync`, or another doc. Not
  in Git.
- `main.tex`: the book's subtitle, author and date, and what goes around the
  chapters
- `gdoc-book.tex`: the book's title and its chapters in order, written by
  `make sync`
- `chapters/`: one file per chapter, written by `make sync`
- `chapter.tex`: the wrapper that builds one chapter by itself
- `projectstyle.sty`: fonts, colors, headings, callouts, quotes, appendices and
  reference style. Change the look here, not in `main.tex` or the chapters.
- `style-sample.tex`: a few pages of filler that show every element of the
  style. After changing the style, build it with `latexmk style-sample.tex`
  and look at `build/style-sample.pdf`.
- `references.bib`: references
- `figures/`: images. Create this folder when you need it.
- `figures/src/`: the matplotlib scripts that make the figures
- `.latexmkrc`: build settings

To add a separate document that isn't part of the book, create a `.tex` file here that uses `projectstyle`,
then run `latexmk <name>.tex`. Plain `latexmk` only builds `main.tex`. To build
both, change `@default_files` in `.latexmkrc`.

## Write

The look is that of the first DFT in a Weekend: the `scrreprt` class with
`classicthesis` and `arsclassica`. The title comes from the doc. Set the
subtitle, author and date at the top of `main.tex`; `\maketitle` sets them on a
title page, and `\listoffixmes` after it lists everything still to fix. The
style adds these commands:

| Command | Result |
|---|---|
| `\fxnote{...}`, `\fxwarning{...}`, `\fxerror{...}` | a note in the text, as "FiXme: ...", in green, orange or red, and a line in the list of corrections |
| `\fxnote*{note}{text}` | the same, and it marks the text it is about |
| `\fixme{...}` | an orange note without "FiXme:" in front; the converter writes it |
| `\epigraph{text}{source}` | a small italic quotation at the top right of a chapter, with its source in small capitals under a rule |
| `\begin{pullquote} ... \quotesource{...} \end{pullquote}` | the same, written as an environment; the source is optional |
| `\begin{question}[Title] ... \end{question}` | a box with red rules on its sides, for questions to the reader or to ourselves; the title is optional |
| `\begin{callout}{NOTE} ... \end{callout}` | the same box, starting with the label in bold; the label may be empty |
| `\begin{inlinecode}[Title] ... \end{inlinecode}` | the same box in blue, for code |
| `\startappendices` | starts the appendices; each `\chapter` after it is one appendix |

Use `\label` and `\cref` for cross-references (`\Cref` at the start of a
sentence). For appendices, use `\label[appendix]{app:<name>}` instead of `ch:<name>`.

Before sharing a document, check that its list of corrections is empty.

### References

Add BibTeX entries to `references.bib`. To export them from Zotero, see the
Papers section of the [research README](../../research/README.md#papers). Check each
entry against the paper, then cite it by its key:

```latex
\autocite{harris2020numpy}
```

Only cited references appear in the list.

### Figures

Make technical and scientific figures, both plots and diagrams, by writing
matplotlib code. Don't draw them by hand or use an image generator. Keep one
script per figure, `figures/src/<name>.py`, that saves `figures/<name>.pdf`.
Commit both, so the figure can be reproduced and the document builds without
Python.

- Load real data from a file or calculate it in the script. Never make up data.
  Label example or simulated data clearly. Set a seed for anything random.
- Label axes and include units. Give each plot one y-axis, not two.
- Set the figure to its printed size (text is 6 inches wide) so its text stays
  readable. Put the title in the LaTeX caption.
- Don't rely on color alone to tell data apart. Label lines directly or vary
  their markers.

For example, `figures/src/example.py`:

```python
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # no window needed
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9,
        "pdf.fonttype": 42,  # embed TrueType fonts
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)

# Example data: a calculated curve, not measurements.
time = np.linspace(0, 5, 200)
signal = np.exp(-time)

fig, ax = plt.subplots(figsize=(5.2, 3), layout="constrained")
ax.plot(time, signal, color="#0F5C6E", linewidth=2)
ax.set_xlabel("Time (s)")
ax.set_ylabel("Signal (relative to start)")
ax.set_ylim(bottom=0)

output = Path(__file__).resolve().parents[1] / "example.pdf"
fig.savefig(output, metadata={"CreationDate": None})  # same output each run
```

Run it in the project's environment, from this folder, and look at the result:

```sh
python figures/src/example.py
```

Use PNG or JPEG only for photos, screenshots and other pixel images. Within a
matplotlib PDF, use `rasterized=True` for plots with very many points.

Add the figure to the document. Leave `figures/` out of the path:

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics{example.pdf}  % already at its printed size
  \caption{What the figure shows.}
  \label{fig:example}
\end{figure}
```

## Fix build problems

- **The build stops with an error:** find the first error, shown as
  `file:line: message`, in the terminal or `build/main.log`.
- **`File '....sty' not found`:** install the missing package. With TeX Live or
  MacTeX, use `tlmgr install <package>`, which may need `sudo`. The package name
  can differ from the file name.
- **A citation shows as a bold key, or a cross-reference as `??`:** check the key
  or label for typos. For citations, also check `build/main.blg` for biber
  errors.
- **Errors continue after you fix the cause:** run `latexmk -C`, then `latexmk`.
  If that doesn't help, delete `build/` and build again.
- **`Shell escape disabled` warning:** this is expected. It's off so documents
  can't run commands while they build. Packages that need it, such as `minted`,
  may not work.
