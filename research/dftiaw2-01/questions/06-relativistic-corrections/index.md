# 6. Relativistic corrections

## Question

Asked on 2026-12-01:

> And then ask all 5 about the relativistic corrections.

The prompt spells this out, because the agents don't see earlier questions.
This is `prompt.txt`, sent as it is:

```text
What are the relativistic corrections to the electronic Schrödinger equation of quantum chemistry? Explain where they come from and how large they are, give specific, well-known examples of when they matter, and say how they are included in calculations in practice.

Audience: a reader with a PhD in applied mathematics but only undergraduate chemistry.

Format: Markdown with LaTeX math as pandoc reads it, with $...$ for inline math and $$...$$ for display math. Use ## for section headings, and do not add a title.
```

## Answers

| Who | Model | Asked | Answer |
|---|---|---|---|
| Claude | `claude-fable-5-2`, in Claude Code | 2026-12-01 | [Claude's answer](claude.md) |
| ChatGPT | `gpt-6.2-sol` | 2026-12-01 | [ChatGPT's answer](chatgpt.md) |
| ChatGPT | `gpt-6.2-astra` | 2026-12-01 | [ChatGPT's answer (Astra)](gpt-6.2-astra.md) |
| Gemini | `gemini-4-argon` | 2026-12-01 | [Gemini's answer](gemini.md) |
| Gemini | `gemini-4-carbon` | 2026-12-01 | [Gemini's answer (Carbon)](gemini-4-carbon.md) |

ChatGPT and Gemini were asked with `ask_agents.py`, with each model's default
settings and no web search. Each answer's header says how long the model took.
To ask again, run these from `research/dftiaw2-01/` in the project's env (they
replace the answers):

```sh
python ask_agents.py questions/06-relativistic-corrections --again
python ask_agents.py questions/06-relativistic-corrections --again \
  --chatgpt-model gpt-6.2-astra --gemini-model gemini-4-carbon
```

## Notes

Nothing has been checked yet, and the five answers haven't been compared. The
examples and numbers in Claude's answer are from memory.
