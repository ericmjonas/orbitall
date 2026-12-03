"""Make the stream files the renderer tests read.

Run it from `orbitall/`, in the project's env, with the package built:

    python tests/py/delphi/streams/make_streams.py

It runs Delphi to record real streams, then makes three more by editing those:
one cut off mid-line, one with a failure, and one with events and fields no
reader knows. The files are checked in so that the renderers' output for them
is the same every time. Run it again when the stream's format changes, and
look at how the golden outputs change. It also writes the text renderer's
output for each stream (`.txt`); `--text-only` does just that, keeping the
streams.
"""

import json
from pathlib import Path

from orbitall import delphi
from orbitall.delphi import log
from orbitall.delphi.log.records import RunStart, ScfStep, fields

HERE = Path(__file__).resolve().parent
MOLECULES = HERE.parents[4] / "delphi" / "data" / "molecules"


def config(name, **extra):
    return {
        "molecule": {"file": str(MOLECULES / f"{name}.json")},
        "method": "hf",
        "basis": "def2-svp",
        **extra,
    }


def molecule_and_basis(name):
    molecule = delphi.Molecule.from_qcschema(MOLECULES / f"{name}.json")
    return molecule, delphi.Basis(molecule, "def2-svp")


def main():
    log.stderr("off")
    logger = log.get_logger()

    # Hydrogen, by the Rust driver.
    delphi.run(config("h2", log=str(HERE / "h2-driver.jsonl")))

    # Hydrogen with a density functional, which adds a grid.
    delphi.run(config("h2", method="b3lyp", log=str(HERE / "h2-b3lyp.jsonl")))

    # Water, by the Python loop.
    delphi.hartree_fock(*molecule_and_basis("h2o"), log=HERE / "water-loop.jsonl")

    # Water, stopped before it converges.
    delphi.run(
        config("h2o", scf={"max_iterations": 4}, log=str(HERE / "not-converged.jsonl"))
    )

    # A calculation that fails part-way. The failure is made up.
    molecule, basis = molecule_and_basis("h2")
    try:
        with log.run(log=HERE / "failed.jsonl"):
            start = RunStart(
                method="hf",
                basis=basis.name,
                symbols=molecule.symbols,
                charge=molecule.charge,
                multiplicity=molecule.multiplicity,
                atoms=molecule.n_atoms,
                electrons=molecule.n_electrons,
                basis_functions=basis.n_functions,
                max_iterations=100,
                energy_tolerance=1e-10,
                error_tolerance=1e-8,
                diis_vectors=8,
            )
            logger.info(RunStart.event, **fields(start))
            with log.span("integrals"):
                basis.overlap()
            with log.span("scf"):
                logger.info(ScfStep.event, **fields(ScfStep(1, -0.5, -0.5, 0.3)))
                logger.warning("energy went up", iteration=2)
                raise ArithmeticError("the Fock matrix has a value that isn't a number")
    except ArithmeticError:
        pass

    # Two calculations in one file, inside a span of the user's own.
    log.to_file(HERE / "session.jsonl")
    with log.span("compare loops", molecule="h2"):
        from_driver = delphi.run(config("h2"))
        from_loop = delphi.hartree_fock(*molecule_and_basis("h2"))
        logger.info(
            "energy difference",
            difference=from_loop.energy - from_driver["scf_total_energy"],
        )
    log.to_file(None)

    # A stream cut off mid-line, as after a crash.
    whole = (HERE / "water-loop.jsonl").read_bytes()
    cut = whole.index(b"\n", int(len(whole) * 0.55)) + 40
    (HERE / "cut-off.jsonl").write_bytes(whole[:cut])

    # Events and fields from a later Delphi that no reader knows, and a line
    # that isn't JSON.
    known = (HERE / "h2-driver.jsonl").read_text().splitlines()
    first = json.loads(known[1])
    place = {
        key: first[key] for key in ("time", "source", "run_id", "spans", "span_id")
    }
    extra = [
        json.dumps(
            {**place, "level": "info", "event": "density fitted", "points": 12345}
        ),
        "this line is not JSON",
        json.dumps(
            {
                **place,
                "level": "warning",
                "event": "something new",
                "nested": {"a": [1, 2]},
            }
        ),
    ]
    edited = []
    for line in known:
        event = json.loads(line)
        if event["event"] == "scf step":
            event["temperature"] = 300.0
        edited.append(json.dumps(event, separators=(",", ":")))
    (HERE / "unknown.jsonl").write_text(
        "\n".join(edited[:3] + extra + edited[3:]) + "\n"
    )


def write_golden_text():
    """Write the text renderer's output for each stream, for its tests to
    compare with. Look at what changed before committing."""
    from orbitall.delphi.log.reports import console, state

    for path in sorted(HERE.glob("*.jsonl")):
        lines = console.render(state.load(path))
        path.with_suffix(".txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    import sys

    if "--text-only" not in sys.argv:
        main()
    write_golden_text()
