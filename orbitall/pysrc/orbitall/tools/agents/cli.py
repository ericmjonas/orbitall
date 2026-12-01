"""Command line for asking ChatGPT and Gemini questions."""

import json
import sys
from dataclasses import asdict

import click

from orbitall.tools.agents.providers import (
    CHATGPT_MODEL,
    DEFAULT_TIMEOUT,
    GEMINI_MODEL,
    AgentError,
    ask_chatgpt,
    ask_gemini,
)


@click.group()
def main():
    """Ask ChatGPT or Gemini a question.

    Set OPENAI_API_KEY for ChatGPT and GEMINI_API_KEY for Gemini. Each question
    is separate: earlier ones aren't remembered.
    """


def add_command(name, ask, default_model, help_text):
    @main.command(name, help=f"{help_text}\n\nUse - as QUESTION to read it from stdin.")
    @click.argument("question")
    @click.option("--model", default=default_model, show_default=True)
    @click.option("--system", help="Instructions for how to answer.")
    @click.option(
        "--effort",
        help="How much to reason, such as low, medium or high. Allowed values "
        "and the default depend on the model.",
    )
    @click.option("--search", is_flag=True, help="Let the model search the web.")
    @click.option(
        "--timeout",
        type=click.FloatRange(min=0, min_open=True),
        default=DEFAULT_TIMEOUT,
        show_default=True,
        help="Seconds to wait for each attempt. The SDK may retry.",
    )
    @click.option(
        "--json",
        "as_json",
        is_flag=True,
        help="Print JSON, including the model, sources and token counts.",
    )
    def command(question, as_json, **options):
        if question == "-":
            question = sys.stdin.read()
        question = question.strip()
        if not question:
            raise click.UsageError("the question is empty")
        try:
            answer = ask(question, **options)
        except AgentError as error:
            raise click.ClickException(str(error)) from error

        if as_json:
            click.echo(json.dumps(asdict(answer), indent=2))
            return
        click.echo(answer.text)
        if answer.sources:
            click.echo("\nSources:")
            for source in answer.sources:
                click.echo(f"- {source.title}: {source.url}")


add_command("chatgpt", ask_chatgpt, CHATGPT_MODEL, "Ask ChatGPT a question.")
add_command("gemini", ask_gemini, GEMINI_MODEL, "Ask Gemini a question.")
