# 3. A taxonomy of methods, with the underlying mathematics

## Question

Asked on 2026-12-01. This is
[question 2](../02-methods-taxonomy/index.md) again, for two other models, with
one addition to get longer answers:

> Can you try asking both gpt-astr and gemini-carbon this question but also ask
> them to give a brief tutorial on the underlying mathematics so we get longer
> answers?

The prompt is question 2's with one paragraph added (the one that starts
"Along with the taxonomy"). This is `prompt.txt`, sent as it is:

```text
Can you develop a taxonomy of the various methods that are used to solve the electronic Schrödinger equation (the electronic structure problem of quantum chemistry), with brief (!) explanations of what each one does, no more than a paragraph each? Cover at least:

- HF
- DFT
- MP2
- CCSD(T)
- DLPNO-CCSD(T) and similar local methods
- multi-reference methods
- anything else that belongs in the picture (TDDFT? other, weirder things?)

Along with the taxonomy, give a brief tutorial on the underlying mathematics of each method: the equations it solves, the approximation it makes, and where its computational cost comes from.

Audience: a reader with a PhD in applied mathematics but only undergraduate chemistry.

Format: Markdown with LaTeX math as pandoc reads it, with $...$ for inline math and $$...$$ for display math. Use ## for section headings, and don't add a title.
```

## Answers

| Who | Model | Asked | Answer |
|---|---|---|---|
| ChatGPT | `gpt-6.2-astra` | 2026-12-01 | [ChatGPT's answer](chatgpt.md) |
| Gemini | `gemini-4-carbon` | 2026-12-01 | [Gemini's answer](gemini.md) |

"gpt-astr" and "gemini-carbon" aren't full model names. We used
`gpt-6.2-astra` (OpenAI also lists an older `gpt-6-astra`) and
`gemini-4-carbon`, the only Carbon model Google lists. Claude wasn't asked
this one.

Both were asked with `ask_agents.py`, with each model's default settings and
no web search. To ask again, run this from `research/dftiaw2-01/` in the
project's env (it replaces their answers):

```sh
python ask_agents.py questions/03-methods-taxonomy-with-mathematics \
  --chatgpt-model gpt-6.2-astra --gemini-model gemini-4-carbon --again
```

## Notes

Nothing has been checked yet, and the answers haven't been compared with each
other or with question 2's.
