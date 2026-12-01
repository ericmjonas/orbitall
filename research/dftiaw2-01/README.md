# dftiaw2-01

The first research area for the `dftiaw2` book (`docs/dftiaw2/`). We collect
questions here, ask people and AI agents, and keep the answers as markdown.

This folder is also published in the project log: every `.md` file here becomes
a page under `research/dftiaw2-01/` on the log site. For how that works, see
"Research pages" in `log/README.md`.

## Readers

We're writing for someone with a PhD in applied mathematics but only
undergraduate chemistry. Answers can use analysis and linear algebra freely, and
should explain the chemistry.

## Questions

1. [The fundamental problem of electronic structure theory](questions/01-electronic-structure-problem/index.md)
2. [A taxonomy of electronic structure methods](questions/02-methods-taxonomy/index.md)
3. [A taxonomy of methods, with the underlying mathematics](questions/03-methods-taxonomy-with-mathematics/index.md)
4. [Where each level of theory is needed](questions/04-where-each-method-is-needed/index.md)
5. [When the Born–Oppenheimer approximation breaks down](questions/05-born-oppenheimer-breakdown/index.md)
6. [Relativistic corrections](questions/06-relativistic-corrections/index.md)
7. [Second quantization](questions/07-second-quantization/index.md)

## Add a question

Give each question its own folder, `questions/<nn>-<slug>/`, with:

- `index.md`: the question, a table of who answered, and our notes on what we
  checked and what we think is right or wrong. Start it with a `# ` heading.
- `prompt.txt`: the exact text sent to the agents, including the readers and
  the format we want (markdown with `$...$` and `$$...$$` math).
- One file per answer, such as `claude.md`, `chatgpt.md` and `gemini.md`. Keep
  agents' answers unedited, and put corrections in the notes.

Then link the question from the list above.

## Ask the agents

`ask_agents.py` sends a question's `prompt.txt` to ChatGPT and Gemini and saves
their answers as `chatgpt.md` and `gemini.md`. Each answer's header gives the
model, the date, how long the agent took and the token counts. Run it from this
folder, in the project's env:

```sh
python ask_agents.py questions/<nn>-<slug>            # both
python ask_agents.py questions/<nn>-<slug> gemini     # one
python ask_agents.py questions/<nn>-<slug> --chatgpt-model <id> --gemini-model <id>   # saved as <id>.md
```

It needs `OPENAI_API_KEY` and `GEMINI_API_KEY`, and each call costs money. It
uses the `ask` tools; for setup, see "Ask ChatGPT and Gemini" in
`orbitall/README.md`. It won't replace an existing answer unless you add
`--again`.

An agent's answer is a starting point, not a source. It can be wrong or cite
papers that don't exist. Check claims against a paper or a calculation before
using them in the book, and say in the notes what you checked.
