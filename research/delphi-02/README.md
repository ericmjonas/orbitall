# delphi-02: one structured event stream

The second phase of Delphi, our own density functional theory (DFT) program.
Before adding DFT, we make every step of a calculation emit structured events
into one stream, so other code can read, analyze and report on what happened.

This page is the plan and what we built. The first phase is in
[delphi-01](../delphi-01/README.md).

## Status

Built on 2026-12-03, on Linux. Not yet built or run on macOS.

## Results

- **One stream from all three routes.** For water, the Python loop and the Rust
  driver emit the same 38 events in a calculation, with the same names, fields,
  field order and spans. Every value is identical except
  `one_electron_energy` and `two_electron_energy`, which differ in the 14th
  digit because NumPy and ndarray add up D·H in different orders; that was
  already so in delphi-01.
- **Results in the stream.** The `scf converged` event holds the same energy and
  orbital energies as the returned result, and the energy matches PySCF's to
  1e-8 Hartree.
- **Arrays are JSON arrays,** from Rust (`tracing`'s `valuable` support) and from
  Python (NumPy arrays are turned into lists).
- **Timings.** Every span writes `span closed` with `elapsed_ms`. For the water
  example, a debug build, the whole run took about 25 ms, of which the
  electron-repulsion integrals took about 8 and the SCF loop about 9.
- **Tests.** All 430 pytest tests and 19 Rust tests pass. The stream's tests are
  the 17 in `tests/py/delphi/test_logging.py` (it had 5), 2 new ones in
  `test_driver.py`, and 2 new ones in `tests/rust/delphi.rs`.

### What changed from the plan

- **Where the stream goes** was decided while building it; see [Where the
  stream goes](#where-the-stream-goes).
- **A missing `tracing_unstable` flag stops the build.** It doesn't silently
  write arrays as text. The code that uses `valuable` doesn't compile without
  the flag, and `stream.rs` adds a `compile_error!` that says how to fix it.
- **The molecule is three flat fields** (`symbols`, `charge`, `multiplicity`),
  not a nested object, so we didn't need `valuable`'s derive macro, a crate we
  don't have.
- **No `basis` span.** The Python loop is handed a basis that's already built,
  so neither loop times it; `basis built` is a debug event outside the run.
- **Python spans and events carry their fields as JSON text** to Rust, which
  turns them back into fields, in their original order. `serde_json`'s
  `float_roundtrip` feature reads every float exactly, so a number from Python
  reaches the stream unchanged.
- **`delphi.run` no longer holds the Python lock** while it calculates, because
  nothing in the calculation calls Python any more.
- **`tracing-subscriber`'s `json` feature is gone,** and with it
  `tracing-serde` from `Cargo.lock`. No crates were added: `valuable` 0.1.1 was
  already there.

## Goal

**Every step of a Delphi calculation emits events into one stream of JSON lines,
and anything that wants to know what happened reads that stream.** At the end of
delphi-02:

1. **One stream, one line format**, whichever way Delphi was run: the Python
   loop (`hartree_fock`), the Rust driver from Python (`delphi.run`), or the
   `delphi` program. The same calculation gives the same events with the same
   fields.
2. **Rust code emits through `tracing`, Python code through structlog**, as
   today. Both end up in the same stream.
3. **Results are events.** The final energy, its parts and the orbital energies
   are fields of the `scf converged` event. Arrays are real JSON arrays, not
   strings.
4. **Timings are events.** Every span records how long it took when it closes.
5. **Something reads the stream.** A small reader loads it into a pandas
   table, and the tests use it to check that the stream holds the results.

We don't add new kinds of result files or record types. If we later want an
ORCA-style text output, a QCSchema result file, a report page or a timing view,
each one is a reader of the stream.

## Why

delphi-01 logs, but only for watching progress:

- The three ways of running Delphi log in three formats: readable `key=value`
  text from the Python loop, all levels through structlog from `delphi.run`, and
  JSON at INFO and above from the program.
- Nothing is timed. There are no spans.
- Rust events reach Python through a bridge (`StructlogLayer` in
  `src/delphi/python.rs`) that takes the Python lock for every event and carries
  only numbers, booleans and strings.
- The numbers that matter are in a result dict or file, separate from the log.

ORCA shows where that leads: everything is in a text log, and reading a result
back means regular expressions (see `parse` in `research/orca-01/omol_orca.py`).
We want the opposite. The structured data comes first, and any text is made
from it.

## Design

### How events flow

```
Rust code      tracing::info!(...), spans  ─┐
                                            ├─>  Delphi's writer (Rust)  ─>  stderr, a file,
Python code    structlog logger            ─┘    one line format             or a test buffer
               (its last step hands the
                event to Rust)
```

- **One writer, in Rust.** A `tracing` layer of ours turns each event, and each
  span as it closes, into one JSON line, and writes it. The `delphi` program
  and the Python module install the same layer, so they write the same lines.
- **Python events go to the same writer.** Delphi's structlog logger runs the
  usual processors (context variables, log level), then a last processor hands
  the event to Rust, which writes it.
- **Rust events never call into Python.** So they never take the Python lock,
  and later, when Delphi runs work on several threads, worker threads can emit
  events safely.
- **Delphi's own structlog pipeline.** Delphi's logger has its own processor
  chain, so its events reach the stream whatever else has configured structlog.
  Your own code can join the stream by adding Delphi's processor to your
  structlog config.

### The line format

Each line is one JSON object. The keys below come first, and the rest are the
event's own fields. `run_id` is on every line inside a calculation.

| Key | What it is |
|---|---|
| `time` | when, in UTC, ISO 8601 |
| `level` | `debug`, `info`, `warning` or `error` |
| `source` | `rust` or `python` |
| `spans` | the spans the event happened in, outermost first |
| `event` | what happened, such as `scf step` |
| `run_id` | the calculation it belongs to; missing outside a calculation |

A field with one of these names is written as `<name>_field`.

An example from the water example, `delphi/examples/water.yaml`, with
`orbital_energies` cut to its first three values:

```json
{"time":"2026-12-03T17:17:18.599820Z","level":"info","source":"rust","run_id":"a821b34bb8ce-1","spans":["run"],"event":"run started","method":"hf","basis":"def2-svp","symbols":["O","H","H"],"charge":0,"multiplicity":1,"atoms":3,"electrons":10,"basis_functions":24,"max_iterations":100,"energy_tolerance":1e-10,"error_tolerance":1e-8,"diis_vectors":8}
{"time":"2026-12-03T17:17:18.620542Z","level":"info","source":"rust","run_id":"a821b34bb8ce-1","spans":["run","scf","iteration"],"event":"scf step","iteration":7,"energy":-75.96015090900516,"energy_change":-0.00024158595806511585,"error":0.0034871966292867596}
{"time":"2026-12-03T17:17:18.624797Z","level":"info","source":"rust","run_id":"a821b34bb8ce-1","spans":["run"],"event":"span closed","span":"scf","elapsed_ms":8.748479999999999}
{"time":"2026-12-03T17:17:18.624860Z","level":"info","source":"rust","run_id":"a821b34bb8ce-1","spans":["run"],"event":"scf converged","energy":-75.96016577777766,"nuclear_repulsion_energy":9.088293762681717,"one_electron_energy":-122.85170145697911,"two_electron_energy":37.80324191651974,"iterations":14,"orbital_energies":[-20.547837802443837,-1.3135595016408146,-0.6966402765288201]}
```

### Arrays: `tracing`'s structured values

`tracing` fields are numbers, booleans and strings, unless `tracing`'s
`valuable` support is turned on. Then a field can be a list or a map. It's on:

- `orbitall/.cargo/config.toml` sets `[build] rustflags = ["--cfg", "tracing_unstable"]`.
- `Cargo.toml` turns on `tracing`'s `valuable` feature, and declares the
  `tracing_unstable` cfg so the compiler doesn't warn about it.

Two things to know:

- **Cargo ignores the config file's `rustflags` when `RUSTFLAGS` is set.** The
  build then stops with an error that says to add the flag to `RUSTFLAGS`, or to
  build from `orbitall/`.
- **"Unstable" means the API can change** in a `tracing` 0.1 release. We use it
  in two places: `record_value` in `stream.rs`, and `valuable(...)` in the
  events that hold lists.

Pass ndarray arrays as `Vec`s or slices, because ndarray doesn't implement
`Valuable`. NumPy arrays from Python are turned into lists.

Large arrays, such as matrices or orbital coefficients, don't belong in the
stream. If we need them, they go into a side file and the event records its
path. delphi-02 needs none.

### Spans and timings

A span is a named part of a calculation. When it closes, the writer emits
`span closed` with its name, its fields and `elapsed_ms`. The spans:

```
run                    one calculation; carries run_id
├── integrals
│   ├── overlap, kinetic, nuclear_attraction
│   └── electron_repulsion
├── guess
└── scf
    └── iteration      one per SCF step, at debug level
```

The four integral spans are inside the Rust integral functions, so they're the
same whichever loop calls them. The Rust driver opens the others with `tracing`.
The Python loop opens them with `delphi.log.span`, which makes a real
`tracing` span, so Rust spans opened inside a Python span nest under it.

A `tracing` span has to declare its fields when it's created, and a Python
span's fields aren't known until it runs. So every Python span comes from one
place in `stream.rs`, with two fields: its name, and its other fields as JSON
text. The writer unpacks them.

### Events

Both loops emit the same events with the same fields. A test requires this.

| Event | Level | Fields |
|---|---|---|
| `basis built` | debug | basis, shells, functions (outside the run) |
| `run started` | info | method, basis, symbols, charge, multiplicity, atoms, electrons, basis_functions, max_iterations, energy_tolerance, error_tolerance, diis_vectors |
| `scf step` | info | iteration, energy, energy_change, error |
| `scf converged` | info | energy, nuclear_repulsion_energy, one_electron_energy, two_electron_energy, iterations, orbital_energies |
| `scf did not converge` | warning | the same as `scf converged` |
| `span closed` | debug for `iteration`, info for the rest | span, elapsed_ms, and the span's fields |
| `result written` | info | path (the program only) |
| `calculation failed` | error | error (the program only) |

### Where the stream goes

**The program** writes the whole stream to a file and shows readable progress
on standard error:

```sh
delphi water.yaml     # writes water.json (the result) and water.jsonl (the stream)
```

The stream goes to the file named by `log` in the YAML, or next to the result
with `.jsonl` in place of its extension. Standard error gets one readable line
per event, at info and above:

```
17:17:18 info    scf step iteration=1 energy=-68.95148656 energy_change=-68.95148656 error=1.484705495
17:17:18 info    span closed span=scf elapsed_ms=8.74848
17:17:18 info    scf converged energy=-75.96016578 nuclear_repulsion_energy=9.088293763 ... iterations=14 orbital_energies=[24 values]
```

**Python** writes no files unless asked, because a library shouldn't leave files
wherever it's imported. To name one:

| To write | Use |
|---|---|
| one calculation in the Python loop | `delphi.hartree_fock(molecule, basis, log="water.jsonl")` |
| one calculation in the Rust driver | `delphi.run({..., "log": "water.jsonl"})`, or `"output"`, which puts the stream next to the result |
| a calculation of your own | `with delphi.log.run(log="study.jsonl") as run_id:` |
| everything from now on | `delphi.log.to_file("session.jsonl")`; `to_file(None)` stops |
| events in memory, for tests | `with delphi.log.capture() as events:` |

A calculation's file holds only that calculation's events, and is replaced if
it exists.

**Standard error, in Python,** follows one rule. If a file is attached, it shows
readable lines, because the file has the stream. If not, it shows the stream
itself as JSON lines, so nothing is lost. `delphi.log.stderr("text" | "json" |
"off" | "auto")` changes this. Standard error only shows info and above; files
and captures get debug events too.

Nothing goes to standard output.

### Your own events

`delphi.log.get_logger()` is a structlog logger that writes to the stream. It
has its own processors, so it works whatever else has configured structlog.
Context bound with `structlog.contextvars` is added to its events. To send
events from your own structlog setup, put `delphi.log.to_stream` last in its
processors.

```python
from orbitall import delphi
from orbitall.delphi import log

logger = log.get_logger()
with log.run(log="comparison.jsonl"):
    with log.span("compare with pyscf", molecule="h2o"):
        result = delphi.hartree_fock(molecule, basis)  # its events nest in here
        logger.info("energy difference", difference=result.energy - reference_energy)
```

### Reading the stream

`delphi.log.read("water.jsonl")` returns a pandas DataFrame with one row per
event. Pick events by name:

```python
events = delphi.log.read("water.jsonl")
steps = events[events.event == "scf step"]
final = events[events.event == "scf converged"].iloc[-1]
timings = events[events.event == "span closed"][["span", "elapsed_ms"]]
```

## Code

| Place | What's there |
|---|---|
| `orbitall/src/delphi/stream.rs` | the writer: a `tracing` layer, the sinks (files, captures, standard error), and the Python entry points |
| `orbitall/src/delphi/driver.rs` | the Rust driver's events and spans |
| `orbitall/src/delphi/integrals.rs` | the integral spans |
| `orbitall/src/delphi/python.rs` | `emit`, `Span`, `attach_file`, `start_capture` and `set_stderr` for Python |
| `orbitall/src/bin/delphi.rs` | the program: the stream's file, and readable standard error |
| `orbitall/pysrc/orbitall/delphi/log.py` | the Python side: `get_logger`, `to_stream`, `span`, `run`, `to_file`, `stderr`, `capture`, `read` |
| `orbitall/pysrc/orbitall/delphi/scf.py` | the Python loop's events and spans |

### Emitting from Rust

```rust
use tracing::field::valuable;

let run_span = tracing::info_span!("run", run_id = run_id.as_str()).entered();
tracing::info!(method = method.name(), symbols = valuable(&molecule.symbols), "run started");

let scf_span = tracing::info_span!("scf").entered();
for iteration in 1..=max_iterations {
    let iteration_span = tracing::debug_span!("iteration", iteration).entered();
    // ... one SCF step ...
    tracing::info!(iteration, energy, energy_change, error = error_size, "scf step");
    drop(iteration_span);
}
drop(scf_span);

let orbital_energies = orbital_energies.to_vec();
tracing::info!(energy, iterations = steps.len(),
               orbital_energies = valuable(&orbital_energies), "scf converged");
```

### Emitting from Python

```python
with log.run(log=log_path):
    logger.info("run started", method="hf", symbols=molecule.symbols, ...)
    with log.span("integrals"):
        S = basis.overlap()  # Rust's "overlap" span nests under "integrals"
    with log.span("scf"):
        for iteration in range(1, max_iterations + 1):
            with log.span("iteration", level="debug", iteration=iteration):
                ...
                logger.info("scf step", iteration=iteration, energy=energy, ...)
    logger.info("scf converged", energy=energy, orbital_energies=orbital_energies)
```

## Testing

| Check | Test |
|---|---|
| One format | the Python loop and `delphi.run` give the same events, fields, field order and spans for water |
| Results in the stream | `scf converged` matches the returned result, and its energy matches PySCF's to 1e-8 Hartree |
| Arrays are arrays | `orbital_energies` is a JSON list of floats, and `symbols` a list of strings |
| Spans and timings | every span closes once, with `elapsed_ms` of zero or more, nested as above, with `run` last |
| Nesting across languages | a Rust span inside a Python span lists it in `spans` |
| Your own events | they carry the run's `run_id` and structlog's bound context; `to_stream` works in your own structlog setup |
| Files | a calculation's file holds only its events; `to_file` takes everything until it's stopped |
| The program | it writes `input.jsonl` next to `input.json`, with readable standard error; a failure is in the stream; `log` in the YAML is relative to the YAML file |
| Standard error | JSON lines with no file, readable lines with one, nothing when off |
| Nothing on standard output | as in delphi-01 |
| The writer (Rust) | lists and Python fields come out as JSON; a field can't replace a fixed key; trace events aren't written |

## Renderers

Built on 2026-12-03, on Linux. Four renderers of the stream, in
`orbitall.delphi.log.reports`:

| Renderer | What it is | Needs |
|---|---|---|
| `text` | console output in the style of a quantum chemistry program, printed to standard output as events arrive; the default | nothing new |
| `tui` | a terminal app: the span tree with timings, the SCF steps, and messages with scrollback, a debug switch and a text filter | Textual |
| `serve` | a web page that updates as the calculation runs | nothing new |
| `html` | a static HTML report: the same page, saved once | nothing new |

### Running them

```sh
# run a calculation and watch it; the default view is text, on standard output
python -m orbitall.delphi water.yaml [--view text|tui|web|none] [--report [FILE]]

# show a stream file, finished or still growing
python -m orbitall.delphi.log.reports text water.jsonl [--follow]
python -m orbitall.delphi.log.reports tui  water.jsonl
python -m orbitall.delphi.log.reports web  water.jsonl [--port 8000] [--open]
python -m orbitall.delphi.log.reports html water.jsonl [-o water.html]
```

`python -m orbitall.delphi` does what the `delphi` program does (it writes
`water.json` and `water.jsonl`, with the same exit status) and shows the
stream while the calculation runs. The Rust `delphi` program is unchanged: it
can't call the Python renderers, so it keeps its plain lines on standard
error, and any renderer can follow its stream file from a second terminal.

From Python or a notebook:

```python
from orbitall.delphi.log import reports

with reports.watching():  # prints as the calculation runs
    result = delphi.hartree_fock(molecule, basis)

reports.html("water.jsonl")  # writes water.html
run = reports.load("water.jsonl").runs[-1]  # the state: run.steps, run.end, run.span
```

Delphi's library and Rust code still never write to standard output. The text
renderer does, when a person asks for it.

### How they share code

The stream file is the only interface. Every renderer reads a `.jsonl` file,
finished or still growing, through three shared layers:

| Module | What it does |
|---|---|
| `source` | yields the events: `read(path)`, or a `Follower` for a file that's still being written |
| `state` | rebuilds what the calculation knows. `Session.apply(event)` keeps each run's inputs, span tree with timings, SCF steps, result and failure. `to_dict` and `from_dict` save and load it. |
| `sections` | turns a run into titled sections, each made of six kinds of block: fields, progress, table, tree, messages and chart. The content is written once, here. |
| `fmt` | writes numbers, durations and formulas the same way everywhere |

Each renderer only draws blocks in its own medium, so a new section appears in
all four:

| Module | Renderer |
|---|---|
| `console` | text: draws the whole document after each event and prints only the new text, with no cursor movement, so a terminal, a file and a pipe get the same thing. A step prints `Electron repulsion integrals ...` when it starts and ` done (6.25 s)` on the same line when it finishes, and the SCF table grows row by row. Other sections wait until they can't change. |
| `page` | HTML: each section is a piece of HTML with its own id. The static report is the page, saved. |
| `web` | the live page: a server from Python's standard library that sends the pieces that changed to the browser, which swaps them in |
| `terminal` | the Textual app |

**Records are defined once.** `RunStart`, `ScfStep` and `ScfEnd` are
dataclasses in `orbitall.delphi.log.records`. The Python loop emits them with
`logger.info(ScfStep.event, **fields(step))`, and the reader gets the same
object back with `parse(ScfStep, event)`. A test requires the round trip to
give the same object, and another that the Rust driver's events parse too.

### What the stream gained

- a `span opened` event, so a live view can show what's running
- `span_id` on every line and `parent_id` on span events, so the tree doesn't
  depend on names or order
- a `run failed` event inside the run, from the Rust driver and from
  `log.run()`
- the Delphi version, stream version, host and process id on the `run` span

### Testing

`tests/py/delphi/streams/` holds seven recorded streams and the script that
makes them: converged runs from the driver and the Python loop, one that
doesn't converge, one that fails, one cut off mid-line, two runs in one file,
and one with events and fields no reader knows. Their timings are fixed, so
every renderer's output for them is repeatable.

| Layer | Tests |
|---|---|
| Records | each one comes back from the stream unchanged; the Rust driver's events parse |
| Source | a file written in odd-sized pieces by another thread; a half-written line; a replaced file |
| State | each fixture's runs; saving and loading; every prefix of every stream; both loops give the same state |
| Sections | the values match the state; a run in progress; runs that end badly |
| Text | each fixture against checked-in output; each event only adds lines; following a growing file gives the same text |
| HTML | the page parses and has every section; its only outside file is the pinned plotly.js; figures hold the run's numbers; text from the stream is escaped |
| Web | the page, the state and the stream over HTTP; a late browser gets everything, then only what changes |
| Terminal app | Textual's test pilot: the table, the tree's opening and closing, the filter, the debug switch, run to run, following a growing file |
| Launcher | the text on standard output holds PySCF's energy to 1e-8 Hartree; exit statuses; `--report`; `watching()` |

All 536 pytest tests and 19 Rust tests pass.

### What isn't done

- **Nothing was looked at in a browser.** The machine this was built on has
  none. The HTML is tested as text, and the server over HTTP, but the charts
  and the page's two scripts (`assets/report.js`, `assets/live.js`, about 90
  lines) have never run. Open a report before relying on it.
- **The terminal app was only driven by tests,** never used by a person in a
  real terminal.
- **The terminal app doesn't show an event's full JSON,** which the plan had.
- **State has no checked-in golden files;** the tests check each fixture's
  state directly instead.
- **macOS.** Nothing here has been run on macOS.

## Options we considered

We looked at a dozen ways to join Rust and Python logging on 2026-12-03:

- **The crates that bridge `tracing` and Python** don't fit:
  - `pyo3-tracing-subscriber`, `pyo3-opentelemetry`, `trapy` and
    `pyo3-python-tracing-subscriber` need pyo3 0.29 or older, and we use 0.30.1.
  - `pyo3-log` fits, but it turns every field into a string and has no spans.
- **OpenTelemetry and Logfire** work, but they bring an async runtime, a
  collector process and dozens of crates. Logfire's default also sends the data
  to a hosted service. They're worth another look if Delphi ever runs across
  machines.
- **A separate typed results record**, filled by the SCF loop beside the log,
  would be a second structure to keep in step with the first. Putting results
  in the events keeps one.

## Decisions

Made on 2026-12-03:

- **One stream of JSON lines**, written by Rust, for Rust and Python events.
- **Results and timings are events**, not separate files or types.
- **Arrays through `tracing`'s `valuable` support**, with `tracing_unstable`
  on.
- **The program always writes the stream to a file**, and shows readable
  progress on standard error.
- **Python writes files only when asked.** Without one, standard error gets the
  stream as JSON lines.
- **Renderers read the stream file,** never the calculation. Text on standard
  output is the default view of `python -m orbitall.delphi`.
- **Charts use plotly.js from its CDN,** like the project log, so they need a
  network connection. Every chart's numbers are also in a table.

Still open:

1. **The program's result file.** The `delphi` program still writes its result
   JSON, as in delphi-01. The stream now holds everything in it, so the file
   could become a reader's output, or go.
2. **macOS.** Nothing here has been built or run on macOS yet.
