"""Ask ChatGPT and Gemini one of this area's questions and save their answers.

Run it from this folder, in the project's env, with OPENAI_API_KEY and
GEMINI_API_KEY set:

    python ask_agents.py questions/<question> [chatgpt] [gemini]

To use other models than the defaults, add --chatgpt-model and --gemini-model.
Their answers are saved as <model>.md, next to the default models' answers.

It sends the question's prompt.txt as it is, and writes chatgpt.md and gemini.md
next to it: a short header, which includes how long the agent took, then the
answer, unedited. It won't replace an
answer that's already there unless you add --again. Each call costs money.
"""

import argparse
import re
import sys
import time
from datetime import date
from pathlib import Path

from orbitall.tools.agents import AgentError, ask_chatgpt, ask_gemini

AGENTS = {"chatgpt": ("ChatGPT", ask_chatgpt), "gemini": ("Gemini", ask_gemini)}


def question_title(folder):
    """Return the first heading of the question's index.md, without its number."""
    for line in (folder / "index.md").read_text().splitlines():
        if line.startswith("# "):
            return re.sub(r"^\d+\.\s*", "", line[2:].strip())
    sys.exit(f"{folder / 'index.md'} has no '# ' heading")


def format_duration(seconds):
    """Return a time such as "48 s" or "3 min 5 s"."""
    minutes, seconds = divmod(round(seconds), 60)
    return f"{minutes} min {seconds} s" if minutes else f"{seconds} s"


def answer_page(name, title, answer, options, seconds):
    tokens = (
        f"{answer.input_tokens} input and {answer.output_tokens} output tokens"
        if answer.input_tokens is not None and answer.output_tokens is not None
        else "token counts not reported"
    )
    asked = ", ".join(["`prompt.txt` as it is", *options])
    note = (
        f"*{name}'s answer to [this question](index.md). Model `{answer.model}`, "
        f"asked on {date.today().isoformat()} with {asked}. It took "
        f"{format_duration(seconds)} to answer ({tokens}). "
        "Everything below the line is the model's own text, unedited. "
        "We haven't checked it unless the question's notes say so.*"
    )
    lines = [
        f"# {name}: {title}",
        "",
        note,
        "",
        "---",
        "",
        answer.text.strip(),
        "",
    ]
    if answer.sources:
        lines += ["---", "", "Sources the model reported:", ""]
        lines += [f"- [{source.title}]({source.url})" for source in answer.sources]
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("question", type=Path, help="the question's folder")
    parser.add_argument("agents", nargs="*", choices=[[], *AGENTS], default=[])
    parser.add_argument("--chatgpt-model", help="instead of the default model")
    parser.add_argument("--gemini-model", help="instead of the default model")
    parser.add_argument("--effort", help="reasoning effort; depends on the model")
    parser.add_argument("--search", action="store_true", help="allow web search")
    parser.add_argument("--again", action="store_true", help="replace old answers")
    args = parser.parse_args()

    prompt = (args.question / "prompt.txt").read_text().strip()
    title = question_title(args.question)
    options = []
    if args.effort:
        options.append(f"effort `{args.effort}`")
    if args.search:
        options.append("web search allowed")

    failed = False
    for key in args.agents or AGENTS:
        name, ask = AGENTS[key]
        # Another model than the default gets its own file, named after it, so
        # that one question can have answers from two models of one vendor.
        model = getattr(args, f"{key}_model")
        output = args.question / f"{model or key}.md"
        if model:
            name = f"{name} ({model})"
        if output.exists() and not args.again:
            print(f"{output} already exists; add --again to replace it")
            continue
        print(f"Asking {name}...", flush=True)
        request = {"effort": args.effort, "search": args.search}
        if model:
            request["model"] = model
        # Time the whole call, including any retries the SDK makes.
        started = time.monotonic()
        try:
            answer = ask(prompt, **request)
        except AgentError as error:
            print(f"{name} failed: {error}", file=sys.stderr)
            failed = True
            continue
        seconds = time.monotonic() - started
        output.write_text(answer_page(name, title, answer, options, seconds))
        print(f"Wrote {output} ({answer.model}, {format_duration(seconds)})")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
