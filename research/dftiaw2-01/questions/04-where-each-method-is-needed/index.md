# 4. Where each level of theory is needed

## Question

Asked on 2026-12-01, following
[question 2](../02-methods-taxonomy/index.md):

> For each level of theory, can you give an example system where it wouldn't
> work on the simpler system but does work on this one? For example, if you
> want to solve these classic problems of X, Y and Z you need MP2 and not DFT,
> or here are classic problems where you need active space methods.

The agents don't see earlier questions, so the prompt lists the levels of
theory. This is `prompt.txt`, sent as it is:

```text
Consider the usual levels of theory for solving the electronic Schrödinger equation in quantum chemistry: HF, DFT, MP2, CCSD(T), local variants such as DLPNO-CCSD(T), multi-reference (active space) methods, and whatever else belongs in the picture (excited-state methods, methods for solids, and so on).

For each level of theory, can you give example systems where the simpler levels don't work but this one does? For example: "to solve the classic problems X, Y and Z you need MP2 and not DFT", or "here are the classic problems where you need active space methods". Give specific, well-known molecules or materials, say what goes wrong at the simpler level, and say briefly why.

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
python ask_agents.py questions/04-where-each-method-is-needed --again
```

## Notes

Nothing has been checked yet, and the three answers haven't been compared.
The examples and numbers in Claude's answer are from memory. Check each one
against a paper before it goes in the book.
