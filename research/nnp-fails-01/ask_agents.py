"""Ask ChatGPT and Gemini where neural network potentials fail, in three steps.

Run it from this folder, in the project's env, with OPENAI_API_KEY and
GEMINI_API_KEY set:

    python ask_agents.py brainstorm   # 1: where NNPs might fail, without web search
    python ask_agents.py search       # 2: a literature search for each area found in 1
    python ask_agents.py report       # 3: each model's report, from its own answers

Each call is separate, so each step's prompt carries the earlier answers it
needs. The prompts are in initial-agent-ask/prompts/. Answers are saved in
initial-agent-ask/, unedited, under a short header that says how the model was
asked: <model>/brainstorm.md, <model>/search-<nn>-<slug>.md, and the report as
<model>.md. A step won't replace a page that's already there unless you add
--again. Each call costs money.
"""

import argparse
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from orbitall.tools.agents import AgentError, ask_chatgpt, ask_gemini

OUT = Path(__file__).parent / "initial-agent-ask"
PROMPTS = OUT / "prompts"

# For each model: the name we show, how to ask it, and the reasoning effort for
# the brainstorm and for the other two steps. The brainstorm gets the most
# effort the model allows.
MODELS = {
    "gpt-6.2-astra": ("ChatGPT", ask_chatgpt, "xhigh", "high"),
    "gemini-4-carbon": ("Gemini", ask_gemini, "high", "high"),
}

# Seconds for each attempt. A search with high effort can take many minutes.
TIMEOUT = 1800.0

JSON_BLOCK = re.compile(r"```json\s*\n(.*?)\n\s*```", re.DOTALL)
RULE = "\n---\n"
SOURCES = "Sources the model reported:"


@dataclass(frozen=True)
class Job:
    """One question for one model, and the page its answer goes to."""

    model: str
    step: str
    output: Path
    title: str
    what: str  # completes "<name>'s ..." in the page's header
    readme: str  # the relative link from the page to this area's README
    question: str
    search: bool = False
    footer: str = ""  # added below the answer


def fill_prompt(step, **fields):
    """Return a step's prompt, with its {{PLACEHOLDERS}} filled in."""
    text = (PROMPTS / f"{step}.txt").read_text()
    fields["CONTEXT"] = (PROMPTS / "context.txt").read_text().strip()
    for key, value in fields.items():
        text = text.replace("{{" + key + "}}", str(value))
    return text.strip()


def format_duration(seconds):
    """Return a time such as "48 s" or "3 min 5 s"."""
    minutes, seconds = divmod(round(seconds), 60)
    return f"{minutes} min {seconds} s" if minutes else f"{seconds} s"


def model_text(page):
    """Return the model's own text from a saved page: no header, no sources."""
    text = page.read_text().split(RULE, 1)[1]
    return text.split(f"{RULE}\n{SOURCES}", 1)[0].strip()


def last_json_block(text):
    """Return the match for the last fenced json block in the text, or None."""
    blocks = list(JSON_BLOCK.finditer(text))
    return blocks[-1] if blocks else None


def without_json(text):
    """Return the text without its last fenced json block."""
    block = last_json_block(text)
    if block is None:
        return text
    return (text[: block.start()] + text[block.end() :]).strip()


def read_areas(model):
    """Return the areas listed in the json block that ends a model's brainstorm."""
    page = OUT / model / "brainstorm.md"
    if not page.exists():
        sys.exit(f"{page} doesn't exist; run the brainstorm step first")
    block = last_json_block(model_text(page))
    try:
        areas = json.loads(block.group(1)) if block else None
    except json.JSONDecodeError:
        areas = None
    usable = isinstance(areas, list) and all(
        isinstance(area, dict) and area.get("slug") and area.get("name")
        for area in areas
    )
    if not usable:
        sys.exit(f"{page} doesn't end with a json list of areas with slugs and names")
    return areas


def search_page(model, number, area):
    slug = re.sub(r"[^a-z0-9]+", "-", area["slug"].lower()).strip("-")
    return OUT / model / f"search-{number:02d}-{slug}.md"


def brainstorm_jobs(model, name):
    return [
        Job(
            model=model,
            step="brainstorm",
            output=OUT / model / "brainstorm.md",
            title=f"{name}: brainstorm of where NNPs might fail",
            what="brainstorm of the areas where neural network potentials might "
            "fail (step 1 of 3)",
            readme="../../README.md",
            question=fill_prompt("brainstorm"),
        )
    ]


def search_jobs(model, name, only):
    areas = read_areas(model)
    brainstorm = without_json(model_text(OUT / model / "brainstorm.md"))
    jobs = []
    for number, area in enumerate(areas, start=1):
        if only and number not in only:
            continue
        jobs.append(
            Job(
                model=model,
                step="search",
                output=search_page(model, number, area),
                title=f"{name}: search {number}, {area['name']}",
                what=f"literature search for area {number} of {len(areas)} of "
                f'[its brainstorm](brainstorm.md), "{area["name"]}" (step 2 of 3)',
                readme="../../README.md",
                question=fill_prompt(
                    "search",
                    NUMBER=number,
                    TOTAL=len(areas),
                    NAME=area["name"],
                    BRAINSTORM=brainstorm,
                ),
                search=True,
            )
        )
    return jobs


def report_jobs(model, name):
    areas = read_areas(model)
    searches = []
    links = [f"- [Brainstorm]({model}/brainstorm.md)"]
    for number, area in enumerate(areas, start=1):
        page = search_page(model, number, area)
        if not page.exists():
            sys.exit(f"{page} doesn't exist; run the search step first")
        searches.append(
            f"### Search results for area {number}: {area['name']}\n\n"
            + without_json(model_text(page))
        )
        links.append(
            f"- [Search {number}: {area['name']}]({page.relative_to(OUT).as_posix()})"
        )
    return [
        Job(
            model=model,
            step="report",
            output=OUT / f"{model}.md",
            title=f"{name}: where neural network potentials fail",
            what=f"final report (step 3 of 3), written from [its brainstorm]"
            f"({model}/brainstorm.md) and its {len(searches)} literature searches, "
            "which are listed at the end",
            readme="../README.md",
            question=fill_prompt(
                "report",
                BRAINSTORM=without_json(model_text(OUT / model / "brainstorm.md")),
                SEARCHES="\n\n".join(searches),
            ),
            footer="\n".join(
                ["The pages this report was written from:", "", *links, ""]
            ),
        )
    ]


def answer_page(job, name, effort, answer, seconds):
    tokens = (
        f"{answer.input_tokens} input and {answer.output_tokens} output tokens"
        if answer.input_tokens is not None and answer.output_tokens is not None
        else "token counts not reported"
    )
    search = "web search allowed" if job.search else "no web search"
    note = (
        f"*{name}'s {job.what}. Model `{answer.model}`, asked on "
        f"{date.today().isoformat()} with `prompts/{job.step}.txt`, effort "
        f"`{effort}`, {search}. It took {format_duration(seconds)} ({tokens}). "
        "Everything below the line is the model's own text, unedited. We haven't "
        f"checked it unless [the README]({job.readme}) says so.*"
    )
    lines = [f"# {job.title}", "", note, "", "---", "", answer.text.strip(), ""]
    if job.footer:
        lines += ["---", "", job.footer]
    if answer.sources:
        lines += ["---", "", SOURCES, ""]
        lines += [f"- [{source.title}]({source.url})" for source in answer.sources]
        lines.append("")
    return "\n".join(lines)


def run_job(job, chosen_effort=None):
    """Ask one question and save the answer. Return a line to print."""
    name, ask, brainstorm_effort, effort = MODELS[job.model]
    name = f"{name} ({job.model})"
    if job.step == "brainstorm":
        effort = brainstorm_effort
    effort = chosen_effort or effort
    # Time the whole call, including any retries the SDK makes.
    started = time.monotonic()
    answer = ask(
        job.question,
        model=job.model,
        effort=effort,
        search=job.search,
        timeout=TIMEOUT,
    )
    seconds = time.monotonic() - started
    job.output.parent.mkdir(parents=True, exist_ok=True)
    job.output.write_text(answer_page(job, name, effort, answer, seconds))
    return f"Wrote {job.output} ({format_duration(seconds)})"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("step", choices=["brainstorm", "search", "report"])
    parser.add_argument("--models", nargs="+", choices=MODELS, default=list(MODELS))
    parser.add_argument(
        "--areas", nargs="+", type=int, help="search only these areas, by number"
    )
    parser.add_argument("--workers", type=int, default=8, help="calls at once")
    parser.add_argument(
        "--effort", help="reasoning effort, instead of the one set for each model"
    )
    parser.add_argument("--again", action="store_true", help="replace old answers")
    args = parser.parse_args()

    jobs = []
    for model in args.models:
        name = f"{MODELS[model][0]} ({model})"
        if args.step == "brainstorm":
            jobs += brainstorm_jobs(model, name)
        elif args.step == "search":
            jobs += search_jobs(model, name, args.areas)
        else:
            jobs += report_jobs(model, name)

    waiting = []
    for job in jobs:
        if job.output.exists() and not args.again:
            print(f"{job.output} already exists; add --again to replace it")
        else:
            waiting.append(job)

    failed = False
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(run_job, job, args.effort): job for job in waiting}
        print(f"Asking {len(futures)} question(s)...", flush=True)
        for future in as_completed(futures):
            try:
                print(future.result(), flush=True)
            except AgentError as error:
                print(f"{futures[future].output} failed: {error}", file=sys.stderr)
                failed = True
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
