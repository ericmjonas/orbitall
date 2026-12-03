"""What a report says, as data: the same content for every renderer.

`build(session)` turns the state of a stream into groups of titled sections.
Each section is made of blocks, and there are six kinds: `Fields`,
`Progress`, `Table`, `Tree`, `Messages` and `Chart`. A renderer only has to
know how to draw those six in its own medium. To report something new, add a section here, and every
renderer shows it.

All numbers are already formatted (see `fmt`), so every renderer shows the same
digits. Only `Chart` holds raw numbers.

A section is `settled` once it can't change any more. Live views draw
unsettled sections too; the text renderer, which can only add lines, waits.
"""

from dataclasses import dataclass, field

from orbitall.delphi.log.reports import fmt, state

LEVELS = {"debug": 0, "info": 1, "warning": 2, "error": 3}


@dataclass
class Fields:
    """Labelled values."""

    items: list[tuple[str, str]]


@dataclass
class Progress:
    """Steps of the calculation, in the order they started. Each has how long
    it took, or None while it's still running."""

    items: list[tuple[str, str | None]]


@dataclass
class Table:
    columns: list[str]
    rows: list[list[str]]
    numeric: list[bool]  # per column: right-align it


@dataclass
class TreeNode:
    label: str
    value: str
    running: bool = False
    minor: bool = False  # a debug-level detail; short views leave it out
    children: list["TreeNode"] = field(default_factory=list)


@dataclass
class Tree:
    nodes: list[TreeNode]


@dataclass
class MessageLine:
    time: str  # time of day
    level: str
    text: str


@dataclass
class Messages:
    items: list[MessageLine]


@dataclass
class Series:
    name: str
    x: list
    y: list[float]


@dataclass
class Chart:
    title: str
    x_label: str
    y_label: str
    series: list[Series]
    kind: str = "line"  # or "bar"
    log_y: bool = False


@dataclass
class Section:
    key: str  # stable, for HTML ids and widget ids
    title: str
    blocks: list
    settled: bool


@dataclass
class Group:
    """The sections of one calculation, or of what's outside any."""

    key: str
    title: str
    status: str
    run: state.Run | None
    sections: list[Section]


def build(session):
    """The groups of sections for everything in a stream."""
    groups = []
    for index, run in enumerate(session.runs, start=1):
        groups.append(
            Group(
                key=f"run{index}",
                title=run_title(run),
                status=run.status,
                run=run,
                sections=run_sections(run),
            )
        )
    other = other_section(session)
    if other is not None:
        groups.append(Group("other", "Outside any run", "", None, [other]))
    return groups


def run_title(run):
    if run.start is None:
        return f"Run {run.run_id}"
    start = run.start
    return f"{fmt.formula(start.symbols)}  {start.method}/{start.basis}"


def run_sections(run):
    """One run's sections, in the order a report shows them."""
    makers = [
        run_section,
        input_section,
        integrals_section,
        scf_section,
        result_section,
        orbitals_section,
        timings_section,
        messages_section,
    ]
    return [section for make in makers if (section := make(run)) is not None]


def waiting(key, title):
    """A section that isn't there yet, but will be."""
    return Section(key, title, [], settled=False)


def run_section(run):
    items = [("Run", run.run_id), ("Started", fmt.clock(run.started))]
    provenance = run.provenance
    if "host" in provenance:
        items.append(("Host", str(provenance["host"])))
    if "delphi_version" in provenance:
        items.append(("Delphi", str(provenance["delphi_version"])))
    if "pid" in provenance:
        items.append(("Process", str(provenance["pid"])))
    return Section("run", "Run", [Fields(items)], settled=True)


def input_section(run):
    start = run.start
    if start is None:
        return None
    items = [
        ("Molecule", f"{fmt.formula(start.symbols)}  ({' '.join(start.symbols)})"),
        ("Atoms", str(start.atoms)),
        ("Charge", str(start.charge)),
        ("Multiplicity", str(start.multiplicity)),
        ("Electrons", str(start.electrons)),
        ("Method", start.method),
        ("Basis", f"{start.basis}  ({start.basis_functions} functions)"),
        ("SCF steps, at most", str(start.max_iterations)),
        ("Energy tolerance", f"{start.energy_tolerance:.1e} Eh"),
        ("Error tolerance", f"{start.error_tolerance:.1e}"),
        ("DIIS vectors", str(start.diis_vectors)),
    ]
    return Section("input", "Input", [Fields(items)], settled=True)


def integrals_section(run):
    if run.start is None or run.span is None:
        return None
    span = run.span.find("integrals")
    if span is None:
        later = run.steps or run.span.find("scf") is not None or run.ended
        return None if later else waiting("integrals", "Integrals")
    done = not span.open or run.ended
    blocks = [
        Progress(
            [
                (
                    f"{child.name.replace('_', ' ').capitalize()} integrals",
                    step_time(child, run),
                )
                for child in span.children
            ]
        )
    ]
    if done:
        blocks.append(Fields([("All integrals", span_value(span, run))]))
    return Section("integrals", "Integrals", blocks, settled=done)


def step_time(span, run):
    """How long a step took; None while it runs."""
    if span.open and not run.ended:
        return None
    return span_value(span, run)


def scf_section(run):
    if run.start is None:
        return None
    done = run.end is not None or run.ended
    blocks = []
    guess = None if run.span is None else run.span.find("guess")
    if guess is not None:
        blocks.append(Progress([("Starting guess", step_time(guess, run))]))
    if not run.steps:
        if blocks:
            return Section("scf", "SCF iterations", blocks, settled=done)
        return None if done else waiting("scf", "SCF iterations")
    table = Table(
        columns=["Iter", "Energy (Eh)", "Delta E (Eh)", "Error"],
        rows=[
            [
                str(step.iteration),
                fmt.energy(step.energy),
                fmt.scientific(step.energy_change),
                fmt.scientific(step.error),
            ]
            for step in run.steps
        ],
        numeric=[True, True, True, True],
    )
    iterations = [step.iteration for step in run.steps]
    chart = Chart(
        title="SCF convergence",
        x_label="SCF step",
        y_label="Size (log scale)",
        series=[
            Series(
                "Energy change (Eh)",
                iterations,
                [abs(step.energy_change) for step in run.steps],
            ),
            Series("Error", iterations, [step.error for step in run.steps]),
        ],
        log_y=True,
    )
    return Section("scf", "SCF iterations", blocks + [table, chart], settled=done)


def energy_value(hartree):
    """An energy with its unit, padded so a column of them lines up."""
    return f"{fmt.energy(hartree):>18} Eh"


def result_section(run):
    end = run.end
    if end is None and not run.ended:
        return None if run.start is None else waiting("result", "Result")
    items = []
    if end is not None:
        steps = f"{end.iterations} step" + ("" if end.iterations == 1 else "s")
        if run.converged:
            items.append(("SCF", f"converged after {steps}"))
        else:
            items.append(("SCF", f"NOT CONVERGED after {steps}"))
        items += [
            ("Total energy", energy_value(end.energy)),
            ("Nuclear repulsion", energy_value(end.nuclear_repulsion_energy)),
            ("One-electron energy", energy_value(end.one_electron_energy)),
            ("Two-electron energy", energy_value(end.two_electron_energy)),
        ]
    if run.error is not None:
        items.append(("Run", "FAILED"))
        items.append(("Error", run.error))
    elif end is None and run.status == state.INCOMPLETE:
        items.append(("Run", "NOT FINISHED: the stream ends before the run does"))
    if not items:
        return None
    return Section("result", "Result", [Fields(items)], settled=True)


def orbitals_section(run):
    if run.end is None or run.start is None:
        return None
    occupied = run.start.electrons // 2
    rows = [
        [
            str(number),
            "2" if number <= occupied else "0",
            fmt.energy(energy),
            fmt.electron_volts(energy),
        ]
        for number, energy in enumerate(run.end.orbital_energies, start=1)
    ]
    table = Table(
        columns=["Orbital", "Electrons", "Energy (Eh)", "Energy (eV)"],
        rows=rows,
        numeric=[True, True, True, True],
    )
    return Section("orbitals", "Orbital energies", [table], settled=True)


def span_value(span, run):
    if not span.open:
        return fmt.duration(span.elapsed_ms)
    return "not finished" if run.ended else "running"


def span_label(span):
    """A span's name, with what tells it from its siblings: `iteration 3`."""
    own = {
        key: value for key, value in span.fields.items() if key not in state.PROVENANCE
    }
    if span.name in own:
        return f"{span.name} {fmt.value(own.pop(span.name))}"
    extra = " ".join(f"{key}={fmt.value(value)}" for key, value in own.items())
    return f"{span.name} {extra}".strip()


def tree_node(span, run):
    return TreeNode(
        label=span_label(span),
        value=span_value(span, run),
        running=span.open and not run.ended,
        minor=span.level == "debug",
        children=[tree_node(child, run) for child in span.children],
    )


def timings_section(run):
    if run.span is None:
        return None
    blocks = [Tree([tree_node(run.span, run)])]
    phases = [child for child in run.span.children if not child.open]
    if run.ended and phases:
        blocks.append(
            Chart(
                title="Time in each part of the run",
                x_label="Part",
                y_label="Time (ms)",
                series=[
                    Series(
                        "Time (ms)",
                        [span_label(child) for child in phases],
                        [child.elapsed_ms for child in phases],
                    )
                ],
                kind="bar",
            )
        )
    return Section("timings", "Timings", blocks, settled=run.ended)


def message_lines(messages, least="info"):
    return [
        MessageLine(
            time=fmt.time_of_day(message.time),
            level=message.level,
            text=fmt.message_text(message.event, message.fields),
        )
        for message in messages
        if LEVELS.get(message.level, 1) >= LEVELS[least]
    ]


def messages_section(run, least="info"):
    lines = message_lines(run.messages, least)
    if not lines:
        return None if run.ended else waiting("messages", "Messages")
    return Section("messages", "Messages", [Messages(lines)], settled=run.ended)


def other_section(session, least="info"):
    """The events outside every run."""
    lines = message_lines(session.messages, least)
    if not lines:
        return None
    return Section("other", "Other events", [Messages(lines)], settled=session.closed)
