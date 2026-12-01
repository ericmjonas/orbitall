# 1. The fundamental problem of electronic structure theory

## Question

Asked on 2026-12-01:

> What is the fundamental problem in electronic structure theory? Show the
> electronic Schrödinger equation, discuss the Born–Oppenheimer approximation,
> the need for antisymmetry, and the like. We're writing this for someone with
> a PhD in applied math but only undergrad chemistry knowledge.

The agents got the same question, lightly tidied, with the audience and the
format spelled out. This is `prompt.txt`, sent as it is:

```text
What is the fundamental problem in electronic structure theory? Show the electronic Schrödinger equation, and discuss the Born–Oppenheimer approximation, the need for antisymmetry, and the other essentials of this kind.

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
python ask_agents.py questions/01-electronic-structure-problem --again
```

## Notes

Nothing has been checked yet, and the three answers haven't been compared.
Claude's answer gives its references from memory; none of them has been checked
against the paper.
