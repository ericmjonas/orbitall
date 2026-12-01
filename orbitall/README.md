# OrbitAll package

The `orbitall` package: Rust and Python code, built with maturin and PyO3.

- `src/`: Rust code. `kernels.rs` is plain Rust; `bindings.rs` makes it available
  to Python.
- `pysrc/orbitall/`: Python code, including [tools for asking ChatGPT and
  Gemini questions](#ask-chatgpt-and-gemini)
- `tests/py/` and `tests/rust/`: tests

## Build and test

Use the main `orbitall` env (see [Setup](../README.md#setup)): activate it, or put
`micromamba run -n orbitall` before each command. In a
[worktree](../README.md#worktrees), use its own env instead, with
`micromamba run -n orbitall-<slug>`.

Run these from this folder (`orbitall/`):

```sh
maturin develop --locked    # rerun after changing Rust code
pytest                      # Python tests, in parallel with pytest-xdist
cargo test --locked         # Rust tests; these don't need Python
```

`maturin develop` makes a debug build. Add `--release` when measuring speed.

Always run Cargo and maturin from `orbitall/`, so they use the 14-day cooldown in
`.cargo/config.toml`. List each new Rust test file in `Cargo.toml` under its own
`[[test]]` section.

## Ask ChatGPT and Gemini

`orbitall.tools.agents` sends a question to OpenAI's Responses API or Google's
Interactions API, using the vendor's SDK. In the project's env, run:

```sh
ask chatgpt "What is a Slater determinant?"
ask gemini --search --effort high "What's new in DFT?"
ask gemini --json - < question.txt
```

Add `--help` after `chatgpt` or `gemini` to see its options and default model. From
Python, use `ask_chatgpt` and `ask_gemini`. They return an `Answer`, or raise
`AgentError` if they can't get a complete one. The command then prints the error
to stderr and exits with a nonzero status.

Each question is separate, and both vendors charge for use. Don't send anything
you wouldn't share with the vendor. Requests set `store=False`, which turns off
storing responses to retrieve later, but vendors may still keep data under their
own policies.

Create keys with [OpenAI](https://platform.openai.com/api-keys) and
[Google AI Studio](https://aistudio.google.com/apikey). **Keep them secret.** Don't
put them in chat, code, logs or commits. Set the ones you need in your terminal,
and start any agent that needs them from that same terminal:

```sh
printf 'OpenAI API key: '; read -rs OPENAI_API_KEY; echo
printf 'Gemini API key: '; read -rs GEMINI_API_KEY; echo
export OPENAI_API_KEY GEMINI_API_KEY
```

The tests use fake keys and a local server, so they don't need real keys or
cost anything.

The SDKs are in `environment.yml`. If your env is older, add them, following
[the cooldown rules](../SECURITY.md):

```sh
MAMBA_EXCLUDE_NEWER=14d micromamba install -n <env> 'openai>=3' 'google-genai>=3'
```

Then [build the package](#build-and-test) to install the `ask` command.
