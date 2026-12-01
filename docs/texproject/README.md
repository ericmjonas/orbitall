# LaTeX project

A LaTeX document built with latexmk, pdfLaTeX and biber.

## Setup

Install a full TeX distribution, such as TeX Live (Linux or macOS) or MacTeX.
`environment.yml` doesn't install one. This project was tested with TeX Live
2022. Check that the tools are available:

```sh
latexmk --version
pdflatex --version
biber --version
```

A small installation, such as BasicTeX, may not include all the packages and
fonts listed in `projectstyle.sty`.

## Build

Run these from this folder (`docs/texproject/`), so latexmk uses its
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

## Files

- `main.tex`: the document, with an example of each main element
- `projectstyle.sty`: fonts, colors, headings, callouts, quotes, appendices and
  reference style. Change the look here, not in `main.tex`.
- `references.bib`: references
- `figures/`: images. Create this folder when you need it.
- `figures/src/`: the matplotlib scripts that make the figures
- `.latexmkrc`: build settings

To add another document, create a `.tex` file here that uses `projectstyle`,
then run `latexmk <name>.tex`. Plain `latexmk` only builds `main.tex`. To build
both, change `@default_files` in `.latexmkrc`.

## Write

Set the title, author and date at the top of `main.tex`. `\subtitle` is
optional. The style adds these commands:

| Command | Result |
|---|---|
| `\fixme{...}` | bold red text, for things still to fix |
| `\begin{callout}{NOTE} ... \end{callout}` | a note box; it's red for `WARNING`, `CAUTION` and `RISK` |
| `\begin{pullquote} ... \end{pullquote}` | an indented quotation |
| `\quotesource{...}` | the quotation's source; put it at the end of a `pullquote` |
| `\startappendices` | starts the appendices; each `\section` after it is one appendix |

Use `\label` and `\cref` for cross-references (`\Cref` at the start of a
sentence). For appendices, use `\label[appendix]{app:<name>}`.

Before sharing a document, check for remaining `\fixme` text:

```sh
grep -n 'fixme{' *.tex
```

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
- Set the figure to its printed size (text is 6.5 inches wide) so its text stays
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

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "pdf.fonttype": 42,  # embed TrueType fonts
    "axes.spines.top": False,
    "axes.spines.right": False,
})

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
