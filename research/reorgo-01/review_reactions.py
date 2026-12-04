"""Ask outside models to review each reaction file, and save their reviews.

Run it from this folder, in the project's env, with OPENAI_API_KEY and
GEMINI_API_KEY set:

    python review_reactions.py                      # every file, both models
    python review_reactions.py sn2 e2               # some reactions, by id
    python review_reactions.py --models gemini-4-carbon --workers 4

Each review is saved as reviews/02-reaction-files/<id>.<model>.review.md: a
short header, then the model's answer, unedited. It skips reviews that already
exist unless you add --again, so a stopped run can be started again. Each call
costs money.
"""

import argparse
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

import yaml
from orbitall.tools.agents import AgentError, ask_chatgpt, ask_gemini

HERE = Path(__file__).resolve().parent
# The version reviewed: these reviews are of the first draft.
REACTIONS = HERE / "reactions" / "v1"
OUTPUT = HERE / "reviews" / "02-reaction-files"
MODELS = {
    "gpt-6.2-astra": ("ChatGPT", ask_chatgpt),
    "gemini-4-carbon": ("Gemini", ask_gemini),
}

PROMPT = """\
You are an expert organic chemist and an experienced teacher of a rigorous \
two-semester undergraduate organic chemistry course for chemistry majors, \
modeled on MIT 5.12/5.13 and taught from Clayden, McMurry and Grossman.

Below is one reaction file from the course's reference set. It was written by \
an AI model, and no person has checked it yet. Students will learn from it, so \
every statement must be correct. Review it line by line.

Check in particular:

1. Every substrate and product: right compound, right name, and right \
regiochemistry and stereochemistry, including each R/S and E/Z label and \
whether a product is racemic, meso or a single enantiomer. Work out CIP labels \
yourself rather than trusting the file.
2. Reagents, solvents and temperatures: do they work, are they standard, and \
is anything missing (equivalents that matter, workup)?
3. The mechanism steps: correct, complete and in the right order, with the \
right intermediates and transition states named. Is each step tagged with \
suitable primitives from the list below?
4. The outcome, summary, competes_with and fails_when fields: correct and not \
misleading?
5. The evidence lines: is each a real, established experimental result? Say \
plainly if you don't recognize one or think it's wrong.
6. The related links: is each relation the right kind? (The linked files \
exist; you can't see them.)
7. Anything important a student should know about this reaction that's missing.

Don't suggest stylistic rewording. Don't add numbers (yields, ratios, rate \
constants) unless they're standard textbook values you are sure of.

Answer in Markdown, with no title, in exactly this format:

**Verdict:** one of `correct` (no changes needed), `minor` (small fixes or \
additions only) or `major` (at least one statement is wrong in a way that \
would mislead a student).

## Errors

A numbered list of things that are wrong. For each: the field (such as \
`examples[1].product` or `steps[2]`), what it says, what's wrong, the \
corrected text, and your confidence (high, medium or low). Write "None." if \
there are none.

## Suggestions

A numbered list of things that are right but incomplete or could teach \
better, in the same form. Write "None." if there are none.

## Claims I couldn't verify

Any statement you can neither confirm nor refute. Write "None." if there are \
none.

---

The allowed mechanism primitives (used in `steps`), with their meanings:

{primitives}

The allowed relations (used in `related`):

{relations}

The file's fields: `outcome` gives regio- and stereochemistry; `steps` is the \
mechanism, each step tagged with primitives and optionally naming an \
intermediate or transition state (`via`); `examples[0]` is the main example; \
`provenance` records where the content came from and isn't chemistry, so \
don't review it.

The reaction file, reactions/{id}.yaml:

```yaml
{text}
```
"""


def build_prompt(reaction_id, vocab):
    primitives = "\n".join(f"- {k}: {v}" for k, v in vocab["primitives"].items())
    relations = "\n".join(f"- {k}: {v}" for k, v in vocab["relations"].items())
    text = (REACTIONS / f"{reaction_id}.yaml").read_text(encoding="utf-8").strip()
    return PROMPT.format(
        primitives=primitives, relations=relations, id=reaction_id, text=text
    )


def format_duration(seconds):
    minutes, seconds = divmod(round(seconds), 60)
    return f"{minutes} min {seconds} s" if minutes else f"{seconds} s"


def review_page(reaction_id, name, answer, seconds):
    tokens = (
        f"{answer.input_tokens} input and {answer.output_tokens} output tokens"
        if answer.input_tokens is not None and answer.output_tokens is not None
        else "token counts not reported"
    )
    note = (
        f"*{name}'s review of [`reactions/v1/{reaction_id}.yaml`]"
        f"(../../reactions/v1/{reaction_id}.yaml). Model `{answer.model}`, asked on "
        f"{date.today().isoformat()} with the prompt in `review_reactions.py`, "
        f"no web search. It took {format_duration(seconds)} ({tokens}). "
        "Everything below the line is the model's own text, unedited. "
        "We haven't checked it.*"
    )
    return "\n".join(
        [
            f"# {name}: review of {reaction_id}",
            "",
            note,
            "",
            "---",
            "",
            answer.text.strip(),
            "",
        ]
    )


def review_one(reaction_id, model, prompt):
    """Ask one model about one reaction and save its review. Return a message."""
    name, ask = MODELS[model]
    name = f"{name} ({model})"
    started = time.monotonic()
    answer = ask(prompt, model=model)
    seconds = time.monotonic() - started
    output = OUTPUT / f"{reaction_id}.{model}.review.md"
    output.write_text(review_page(reaction_id, name, answer, seconds), encoding="utf-8")
    return f"Wrote {output.name} ({format_duration(seconds)})"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("ids", nargs="*", help="reaction ids; default all")
    parser.add_argument(
        "--models", nargs="+", choices=list(MODELS), default=list(MODELS)
    )
    parser.add_argument("--workers", type=int, default=8, help="calls at once")
    parser.add_argument("--again", action="store_true", help="replace old reviews")
    args = parser.parse_args()

    vocab = yaml.safe_load((HERE / "vocabulary.yaml").read_text(encoding="utf-8"))
    ids = args.ids or sorted(path.stem for path in REACTIONS.glob("*.yaml"))
    for reaction_id in ids:
        if not (REACTIONS / f"{reaction_id}.yaml").exists():
            sys.exit(f"no reaction file for '{reaction_id}'")
    OUTPUT.mkdir(parents=True, exist_ok=True)

    jobs = []
    for reaction_id in ids:
        prompt = build_prompt(reaction_id, vocab)
        for model in args.models:
            output = OUTPUT / f"{reaction_id}.{model}.review.md"
            if output.exists() and not args.again:
                continue
            jobs.append((reaction_id, model, prompt))
    print(f"{len(jobs)} reviews to ask for", flush=True)

    failed = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(review_one, *job): job for job in jobs}
        for done, future in enumerate(as_completed(futures), 1):
            reaction_id, model = futures[future][:2]
            try:
                message = future.result()
            except AgentError as error:
                failed += 1
                message = f"FAILED {reaction_id} with {model}: {error}"
            print(f"[{done}/{len(jobs)}] {message}", flush=True)
    if failed:
        sys.exit(f"{failed} reviews failed; run again to retry them")


if __name__ == "__main__":
    main()
