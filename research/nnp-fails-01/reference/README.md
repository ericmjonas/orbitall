# Reference list

The papers the agents found, with metadata we looked up ourselves. **We have not
read these papers.** Each entry has at most the paper's abstract and what an
agent said about it.

- [`papers.md`](papers.md): every paper as a link, by area. Start here.
- `papers.yaml`: the full metadata, one entry per paper.
- `identifiers.txt`: one DOI or arXiv ID per line.
- `areas.yaml`: our tags for the areas of failure, and which of each agent's own
  areas falls under which tag. We wrote this by hand.
- `overrides.yaml`: corrections to single papers, also by hand. See
  [Correct a paper](#correct-a-paper).

`build_references.py`, one folder up, writes the first three. Don't edit them.

## Where the metadata comes from

An agent can get a citation wrong or make one up. So the script takes nothing
from the agents' lists except what they said about a paper (its area, the claim,
where they saw it). It looks each paper up by the DOI and arXiv ID the agent
gave, and by title, in [Crossref](https://api.crossref.org),
[arXiv](https://info.arxiv.org/help/api/), [DataCite](https://api.datacite.org)
and [OpenAlex](https://api.openalex.org). The title, authors, date, journal, DOI
and abstract come from there.

A lookup counts only if the title matches and, when the titles differ a little,
an author matches too. If an agent's DOI or arXiv ID belongs to another paper, or
doesn't exist, the entry says so under `problems`, and the script searches by
title instead. A paper that can't be found at all stays in the list with
`checked: no`. Treat those as possibly invented until someone finds them.

"Checked" means the paper exists with this title and these authors. It does
**not** mean the paper says what the agent claims. Nobody has checked the claims
against the papers.

## Fields in `papers.yaml`

The file is a list under `references:`. Bibliographic fields use the names of
[CSL JSON](https://citeproc-js.readthedocs.io/en/latest/csl-json/markup.html),
the format Zotero and pandoc share, so `id`, `type`, `title`, `author`, `issued`,
`container-title`, `volume`, `issue`, `page`, `publisher`, `DOI`, `URL` and
`abstract` mean what they mean there. A preprint has `type: article`.

- `id` is a short key such as `fu2022forces`. Use it to refer to a paper in notes.
- `URL` is the link to follow: the DOI link if the paper has a DOI, otherwise
  its arXiv page or the address the agent gave.
- `DOI` for a paper that is only on arXiv is arXiv's own DOI, which starts with
  `10.48550/arxiv.`.

Our own fields are under `custom`:

| Field | Meaning |
|---|---|
| `found_by` | The agents that listed the paper. |
| `checked` | Where we confirmed the paper: `crossref`, `arxiv`, `datacite`, or `no`. |
| `arxiv`, `arxiv_url` | The arXiv version, if there is one. Usually the free copy. |
| `arxiv_journal_ref` | Where arXiv says the paper was published, as its authors typed it. |
| `free_copy` | An open-access copy OpenAlex knows of, when there's no arXiv version. |
| `abstract_source` | Where the abstract came from: `arxiv`, `crossref`, `datacite` or `openalex`. |
| `venue_as_reported` | The journal or conference the agents named, when our lookup found none. Unchecked. |
| `areas` | Our tags, from `areas.yaml`. |
| `agent_areas` | For each agent, the areas of its own brainstorm that it found the paper under. |
| `evidence` | `failure`, `counter-evidence` or `mixed`, as the agents judged it. |
| `claims` | For each agent, what it says the paper shows. **Unchecked.** |
| `problems` | What went wrong in a lookup, such as a wrong DOI from an agent. |
| `notes` | Our notes, from `overrides.yaml`. |

An abstract from arXiv is the preprint's, which can differ from the published
one. An abstract from OpenAlex was rebuilt from a word index, and can have odd
spacing.

## Put the papers in Zotero

Nothing here has been added to Zotero yet. To add papers:

1. In Zotero, choose "Add Item(s) by Identifier" (the wand button).
2. Paste lines from `identifiers.txt`. Zotero takes many at once, fetches the
   metadata itself and looks for a free PDF.

Sources with no DOI and no arXiv ID, such as blog posts, aren't in
`identifiers.txt`. Add those from their `URL` with Zotero's browser button.

To read or request a paper, follow [Papers](../../README.md#papers) in the
research README.

## Correct a paper

Add an item to `overrides.yaml` and run the script again. `title` must be the
title as the agent gave it. Every other key is optional:

```yaml
- title: The title as the agent wrote it
  doi: 10.1234/the-right-doi     # look this DOI up instead of the agent's
  arxiv: "2501.01234"            # look this arXiv ID up instead of the agent's
  url: https://example.org/post  # for a source with neither
  note: Why we changed it.       # goes in the entry's notes
  drop: true                     # leave this listing out
```

## Build

From `research/nnp-fails-01/`, in the project's env:

```sh
python build_references.py
```

It asks the four services only for what isn't yet in `reference/.cache/`, which
Git ignores. The first run takes several minutes, mostly because arXiv asks for
three seconds between requests.
