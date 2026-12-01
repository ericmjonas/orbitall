"""Test the agent tools with the real vendor SDKs and a fake local server.

Nothing here contacts OpenAI or Google. The replies are made up, in the shapes
the SDKs expect.
"""

import json
import subprocess
import sysconfig
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest
from click.testing import CliRunner

from orbitall.tools.agents import AgentError, Source, ask_chatgpt, ask_gemini
from orbitall.tools.agents.cli import main

ASK = {"chatgpt": ask_chatgpt, "gemini": ask_gemini}
KEY_VARS = {"chatgpt": "OPENAI_API_KEY", "gemini": "GEMINI_API_KEY"}


class FakeServer:
    def __init__(self):
        self.status = 200
        self.reply = {}
        self.requests = []


def chatgpt_reply(content, status="completed", **extra):
    return {
        "id": "resp_1",
        "object": "response",
        "created_at": 0,
        "model": "fake-gpt",
        "status": status,
        "output": [
            {
                "id": "msg_1",
                "type": "message",
                "role": "assistant",
                "status": "completed",
                "content": content,
            }
        ],
        "usage": {
            "input_tokens": 3,
            "input_tokens_details": {"cached_tokens": 0},
            "output_tokens": 5,
            "output_tokens_details": {"reasoning_tokens": 0},
            "total_tokens": 8,
        },
        **extra,
    }


def gemini_reply(content, status="completed", **extra):
    return {
        "id": "int_1",
        "model": "fake-gemini",
        "status": status,
        "steps": [{"type": "model_output", "content": content}],
        "usage": {"total_input_tokens": 3, "total_output_tokens": 5, "total_tokens": 8},
        **extra,
    }


def text_reply(provider, text="42", urls=(), status="completed", **extra):
    citations = [
        {
            "type": "url_citation",
            "url": url,
            "title": "Title",
            "start_index": 0,
            "end_index": 1,
        }
        for url in urls
    ]
    if provider == "chatgpt":
        content = [{"type": "output_text", "text": text, "annotations": citations}]
        return chatgpt_reply(content, status, **extra)
    return gemini_reply(
        [{"type": "text", "text": text, "annotations": citations}], status, **extra
    )


@pytest.fixture
def server(monkeypatch):
    fake = FakeServer()

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            length = int(self.headers["content-length"])
            fake.requests.append(
                (self.path, dict(self.headers), json.loads(self.rfile.read(length)))
            )
            body = json.dumps(fake.reply).encode()
            self.send_response(fake.status)
            self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{httpd.server_port}"
    monkeypatch.setenv("OPENAI_BASE_URL", f"{url}/v1")
    monkeypatch.setenv("GOOGLE_GEMINI_BASE_URL", url)
    monkeypatch.setenv("OPENAI_API_KEY", "fake-openai-key")
    monkeypatch.setenv("GEMINI_API_KEY", "fake-gemini-key")
    # A different Google key or Vertex setting must not change what we use.
    monkeypatch.setenv("GOOGLE_API_KEY", "wrong-key")
    monkeypatch.setenv("GOOGLE_GENAI_USE_VERTEXAI", "true")
    monkeypatch.setenv("NO_PROXY", "127.0.0.1")
    yield fake
    httpd.shutdown()
    httpd.server_close()
    thread.join()


@pytest.mark.parametrize("provider", ASK)
def test_returns_the_answer(server, provider):
    server.reply = text_reply(provider, "It's 42.")
    answer = ASK[provider]("What is it?")
    assert answer.text == "It's 42."
    assert answer.provider == provider
    assert answer.model in ("fake-gpt", "fake-gemini")
    assert (answer.input_tokens, answer.output_tokens, answer.total_tokens) == (3, 5, 8)
    assert answer.sources == []


@pytest.mark.parametrize("provider", ASK)
def test_by_default_sends_only_the_question_and_turns_off_storage(server, provider):
    server.reply = text_reply(provider)
    ASK[provider]("What is it?", model="some-model")
    ((path, headers, body),) = server.requests
    assert body == {"model": "some-model", "input": "What is it?", "store": False}
    headers = {name.lower(): value for name, value in headers.items()}
    if provider == "chatgpt":
        assert path == "/v1/responses"
        assert headers["authorization"] == "Bearer fake-openai-key"
    else:
        assert path.endswith("/interactions")
        assert headers["x-goog-api-key"] == "fake-gemini-key"


def test_chatgpt_options(server):
    server.reply = text_reply("chatgpt")
    ask_chatgpt("Q", system="Be brief.", effort="high", search=True)
    body = server.requests[0][2]
    assert body["instructions"] == "Be brief."
    assert body["reasoning"] == {"effort": "high"}
    assert body["tools"] == [{"type": "web_search"}]


def test_gemini_options(server):
    server.reply = text_reply("gemini")
    ask_gemini("Q", system="Be brief.", effort="high", search=True)
    body = server.requests[0][2]
    assert body["system_instruction"] == "Be brief."
    assert body["generation_config"] == {"thinking_level": "high"}
    assert body["tools"] == [{"type": "google_search"}]


@pytest.mark.parametrize("provider", ASK)
def test_lists_each_source_once(server, provider):
    urls = ["https://a.example", "https://b.example", "https://a.example"]
    server.reply = text_reply(provider, urls=urls)
    assert ASK[provider]("Q", search=True).sources == [
        Source("Title", "https://a.example"),
        Source("Title", "https://b.example"),
    ]


@pytest.mark.parametrize("provider", ASK)
def test_incomplete_answer_is_an_error(server, provider):
    server.reply = text_reply(provider, "It's 4", status="incomplete")
    with pytest.raises(AgentError, match="incomplete"):
        ASK[provider]("Q")


def test_chatgpt_says_why_an_answer_is_incomplete(server):
    server.reply = text_reply(
        "chatgpt",
        status="incomplete",
        incomplete_details={"reason": "content_filter"},
    )
    with pytest.raises(AgentError, match="content_filter"):
        ask_chatgpt("Q")


def test_gemini_says_why_it_failed(server):
    server.reply = text_reply(
        "gemini", "", status="failed", errors=[{"message": "it broke"}]
    )
    with pytest.raises(AgentError, match="it broke"):
        ask_gemini("Q")


def test_chatgpt_refusal_is_an_error(server):
    server.reply = chatgpt_reply([{"type": "refusal", "refusal": "I can't do that."}])
    with pytest.raises(AgentError, match="I can't do that"):
        ask_chatgpt("Q")


@pytest.mark.parametrize("provider", ASK)
def test_empty_answer_is_an_error(server, provider):
    server.reply = text_reply(provider, "")
    with pytest.raises(AgentError, match="no text"):
        ASK[provider]("Q")


@pytest.mark.parametrize("provider", ASK)
def test_api_errors_become_agent_errors(server, provider):
    server.status = 400
    server.reply = {"error": {"message": "unknown model", "code": 400}}
    with pytest.raises(AgentError, match="unknown model"):
        ASK[provider]("Q")


@pytest.mark.parametrize("provider", ASK)
@pytest.mark.parametrize("value", [None, "", " "])
def test_missing_key_is_an_error_and_sends_nothing(
    server, monkeypatch, provider, value
):
    if value is None:
        monkeypatch.delenv(KEY_VARS[provider])
    else:
        monkeypatch.setenv(KEY_VARS[provider], value)
    with pytest.raises(AgentError, match=KEY_VARS[provider]):
        ASK[provider]("Q")
    assert server.requests == []


@pytest.mark.parametrize("provider", ASK)
def test_cli_prints_the_answer_and_sources(server, provider):
    server.reply = text_reply(provider, "It's 42.", urls=["https://a.example"])
    result = CliRunner().invoke(main, [provider, "--search", "What is it?"])
    assert result.exit_code == 0, result.output
    assert result.stdout == "It's 42.\n\nSources:\n- Title: https://a.example\n"


@pytest.mark.parametrize("provider", ASK)
def test_cli_reads_stdin_and_prints_json(server, provider):
    server.reply = text_reply(provider, "It's 42.", urls=["https://a.example"])
    result = CliRunner().invoke(main, [provider, "--json", "-"], input="What is it?\n")
    assert result.exit_code == 0, result.output
    printed = json.loads(result.stdout)
    assert printed["text"] == "It's 42."
    assert printed["sources"] == [{"title": "Title", "url": "https://a.example"}]
    assert server.requests[0][2]["input"] == "What is it?"


@pytest.mark.parametrize("provider", ASK)
def test_cli_rejects_an_empty_question(server, provider):
    result = CliRunner().invoke(main, [provider, "-"], input=" \n")
    assert result.exit_code == 2
    assert "empty" in result.stderr
    assert server.requests == []


@pytest.mark.parametrize("provider", ASK)
def test_cli_reports_errors_on_stderr(server, monkeypatch, provider):
    monkeypatch.delenv(KEY_VARS[provider])
    result = CliRunner().invoke(main, [provider, "Q"])
    assert result.exit_code == 1
    assert result.stdout == ""
    assert KEY_VARS[provider] in result.stderr


@pytest.mark.parametrize(
    ("provider", "model"),
    [("chatgpt", "gpt-6.2-sol"), ("gemini", "gemini-4-argon")],
)
def test_default_models(server, provider, model):
    server.reply = text_reply(provider)
    ASK[provider]("Q")
    result = CliRunner().invoke(main, [provider, "Q"])
    assert result.exit_code == 0, result.output
    assert [body["model"] for path, headers, body in server.requests] == [model, model]


def test_ask_command_is_installed(server):
    server.reply = text_reply("chatgpt", "It's 42.")
    command = Path(sysconfig.get_path("scripts")) / "ask"
    result = subprocess.run(
        [command, "chatgpt", "What is it?"], capture_output=True, text=True, timeout=60
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout == "It's 42.\n"
