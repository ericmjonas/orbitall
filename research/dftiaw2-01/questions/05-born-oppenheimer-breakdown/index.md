# 5. When the Born–Oppenheimer approximation breaks down

## Question

Asked on 2026-12-01:

> When does Born–Oppenheimer break down?

The prompt spells this out, because the agents don't see earlier questions.
This is `prompt.txt`, sent as it is:

```text
When does the Born–Oppenheimer approximation break down? Explain mathematically why it fails when it does, give specific, well-known molecules, materials and processes where it fails, and say briefly what is done instead in those cases.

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
python ask_agents.py questions/05-born-oppenheimer-breakdown --again
python ask_agents.py questions/05-born-oppenheimer-breakdown --again \
  --chatgpt-model gpt-6.2-astra --gemini-model gemini-4-carbon
```

## Notes

Nothing has been checked yet, and the five answers haven't been compared. The
examples and numbers in Claude's answer are from memory.
