"""Send one question to a vendor's API and return its answer."""

import os
from dataclasses import dataclass

import openai
from google import genai

CHATGPT_MODEL = "gpt-6.2-sol"
GEMINI_MODEL = "gemini-4-argon"

# In seconds. Hard questions can take minutes. This limits each attempt, and the
# SDKs may retry, so a call can take longer in total.
DEFAULT_TIMEOUT = 600.0


class AgentError(Exception):
    """We couldn't get a complete answer."""


@dataclass(frozen=True)
class Source:
    title: str
    url: str


@dataclass(frozen=True)
class Answer:
    """A complete answer. Token counts are the vendor's own, or None if missing.

    Vendors count differently (for example, whether output includes reasoning),
    so don't compare counts between them.
    """

    provider: str
    model: str
    text: str
    sources: list[Source]
    input_tokens: int | None
    output_tokens: int | None
    total_tokens: int | None


def ask_chatgpt(
    question: str,
    *,
    model: str = CHATGPT_MODEL,
    system: str | None = None,
    effort: str | None = None,
    search: bool = False,
    timeout: float = DEFAULT_TIMEOUT,
) -> Answer:
    """Ask ChatGPT, using OpenAI's Responses API. Needs OPENAI_API_KEY.

    `effort` is the reasoning effort. Allowed values depend on the model, and
    None uses its default. `search` lets the model search the web.
    """
    api_key = read_key("OPENAI_API_KEY")
    # OpenAI keeps responses for at least 30 days unless store is False.
    request = {"model": model, "input": question, "store": False}
    if system is not None:
        request["instructions"] = system
    if effort is not None:
        request["reasoning"] = {"effort": effort}
    if search:
        request["tools"] = [{"type": "web_search"}]

    try:
        with openai.OpenAI(api_key=api_key, timeout=timeout) as client:
            response = client.responses.create(**request)
    except Exception as error:
        raise AgentError(f"ChatGPT request failed: {error}") from error

    if response.status != "completed":
        reason = None
        if response.error:
            reason = response.error.message
        elif response.incomplete_details:
            reason = response.incomplete_details.reason
        raise not_completed("ChatGPT", response.status, reason)

    content = [
        part
        for item in response.output
        if item.type == "message"
        for part in item.content
    ]
    refusals = [part.refusal for part in content if part.type == "refusal"]
    if refusals:
        raise AgentError(f"ChatGPT refused: {' '.join(refusals)}")

    usage = response.usage
    return make_answer(
        provider="chatgpt",
        model=response.model,
        text=response.output_text,
        content=content,
        input_tokens=usage.input_tokens if usage else None,
        output_tokens=usage.output_tokens if usage else None,
        total_tokens=usage.total_tokens if usage else None,
    )


def ask_gemini(
    question: str,
    *,
    model: str = GEMINI_MODEL,
    system: str | None = None,
    effort: str | None = None,
    search: bool = False,
    timeout: float = DEFAULT_TIMEOUT,
) -> Answer:
    """Ask Gemini, using Google's Interactions API. Needs GEMINI_API_KEY.

    `effort` is the thinking level. Allowed values depend on the model, and None
    uses its default. `search` lets the model use Google Search.
    """
    api_key = read_key("GEMINI_API_KEY")
    request = {"model": model, "input": question, "store": False}
    if system is not None:
        request["system_instruction"] = system
    if effort is not None:
        request["generation_config"] = {"thinking_level": effort}
    if search:
        request["tools"] = [{"type": "google_search"}]

    # Interactions errors aren't subclasses of google.genai.errors.APIError, and
    # the SDK defines them in a private module, so catch everything here.
    try:
        # Set vertexai, so that environment variables can't switch us to Vertex.
        # This timeout is in milliseconds.
        with genai.Client(
            api_key=api_key,
            vertexai=False,
            http_options={"timeout": round(timeout * 1000)},
        ) as client:
            response = client.interactions.create(**request)
    except Exception as error:
        raise AgentError(f"Gemini request failed: {error}") from error

    content = []
    errors = [error.message for error in response.errors or []]
    for step in response.steps or []:
        if step.type == "model_output":
            content.extend(step.content or [])
            if step.error:
                errors.append(step.error.message)
    reason = "; ".join(message for message in errors if message)
    if response.status != "completed" or errors:
        raise not_completed("Gemini", response.status, reason)

    usage = response.usage
    return make_answer(
        provider="gemini",
        model=response.model or model,
        text="".join(part.text for part in content if part.type == "text"),
        content=content,
        input_tokens=usage.total_input_tokens if usage else None,
        output_tokens=usage.total_output_tokens if usage else None,
        total_tokens=usage.total_tokens if usage else None,
    )


def read_key(name):
    key = os.environ.get(name, "").strip()
    if not key:
        raise AgentError(f"{name} isn't set")
    return key


def not_completed(name, status, reason):
    message = f"{name} didn't give a complete answer (status: {status})"
    return AgentError(f"{message}: {reason}" if reason else message)


def make_answer(*, provider, text, content, **fields):
    if not text.strip():
        raise AgentError(f"{provider} returned no text")
    # Both vendors mark web sources as url_citation annotations. Use a dict to
    # keep each URL once, in order.
    sources = {}
    for part in content:
        for note in getattr(part, "annotations", None) or []:
            if note.type == "url_citation" and note.url:
                sources.setdefault(note.url, Source(note.title or note.url, note.url))
    return Answer(
        provider=provider, text=text, sources=list(sources.values()), **fields
    )
