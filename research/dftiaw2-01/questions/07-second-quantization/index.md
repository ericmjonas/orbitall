# 7. Second quantization

## Question

Asked on 2026-12-01:

> Ask them what second quantization is.

The prompt spells this out, because the agents don't see earlier questions.
This is `prompt.txt`, sent as it is:

```text
What is second quantization, as it is used in electronic structure theory and quantum chemistry? Explain what it is, how it relates to wavefunctions and Slater determinants, why the field uses it, and how the electronic Hamiltonian and the common methods look when written in it.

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
python ask_agents.py questions/07-second-quantization --again
python ask_agents.py questions/07-second-quantization --again \
  --chatgpt-model gpt-6.2-astra --gemini-model gemini-4-carbon
```

## Notes

Nothing has been checked yet, and the five answers haven't been compared.
