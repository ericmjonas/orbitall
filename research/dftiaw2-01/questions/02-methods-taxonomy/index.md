# 2. A taxonomy of electronic structure methods

## Question

Asked on 2026-12-01, as a follow-up to
[question 1](../01-electronic-structure-problem/index.md):

> Can you develop a taxonomy of the various methods that are used to solve
> these, with brief (!) explanations of what they do, no more than a paragraph
> each? HF, DFT, MP2, CCSD(T), DLPNO (etc.) CCSD(T), multi-reference methods,
> anything else (TDDFT? other weird things?)

The agents don't see earlier questions, so the prompt says what "these" are.
This is `prompt.txt`, sent as it is:

```text
Can you develop a taxonomy of the various methods that are used to solve the electronic Schrödinger equation (the electronic structure problem of quantum chemistry), with brief (!) explanations of what each one does, no more than a paragraph each? Cover at least:

- HF
- DFT
- MP2
- CCSD(T)
- DLPNO-CCSD(T) and similar local methods
- multi-reference methods
- anything else that belongs in the picture (TDDFT? other, weirder things?)

Audience: a reader with a PhD in applied mathematics but only undergraduate chemistry.

Format: Markdown with LaTeX math as pandoc reads it, with $...$ for inline math and $$...$$ for display math. Use ## for section headings, and don't add a title.
```

## Answers

| Who | Model | Asked | Answer |
|---|---|---|---|
| Claude | `claude-fable-5-2`, in Claude Code | 2026-12-01 | [Claude's answer](claude.md) |
| ChatGPT | `gpt-6.2-sol` | 2026-12-01 | [ChatGPT's answer](chatgpt.md) |
| Gemini | `gemini-4-argon` | 2026-12-01 | [Gemini's answer](gemini.md) |

ChatGPT and Gemini were asked with `ask_agents.py`, with each model's default
settings and no web search. To ask again, run this from `research/dftiaw2-01/`
in the project's env (it replaces their answers):

```sh
python ask_agents.py questions/02-methods-taxonomy --again
```

## Notes

Nothing has been checked yet, and the three answers haven't been compared.
The cost scalings and accuracy figures in Claude's answer are from memory.
