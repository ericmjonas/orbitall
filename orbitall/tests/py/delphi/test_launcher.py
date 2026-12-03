"""`python -m orbitall.delphi`, which runs a calculation and shows it, and
`reports.watching`, which does the same inside Python."""

import io
import json
import subprocess
import sys

import numpy as np

from orbitall import delphi, native
from orbitall.delphi import log
from orbitall.delphi.log import reports
from orbitall.delphi.log.reports import fmt, state


def launch(*arguments, cwd):
    return subprocess.run(
        [sys.executable, "-m", "orbitall.delphi", *map(str, arguments)],
        cwd=cwd,
        capture_output=True,
        text=True,
    )


def write_input(folder, standard, name="h2o", extra=""):
    path = folder / "input.yaml"
    path.write_text(
        f"molecule:\n  file: {standard.molecule_path(name)}\nmethod: hf\nbasis: def2-svp\n{extra}"
    )
    return path


def test_the_default_view_is_text_on_standard_output(standard, tmp_path):
    finished = launch(write_input(tmp_path, standard), cwd=tmp_path)
    assert finished.returncode == 0, finished.stderr
    assert finished.stderr == ""
    result = json.loads((tmp_path / "input.json").read_text())
    printed = finished.stdout
    assert "D E L P H I" in printed and "SCF ITERATIONS" in printed
    assert f"{fmt.energy(result['scf_total_energy'])} Eh" in printed
    [line] = [line for line in printed.splitlines() if "Total energy" in line]
    reference = standard.reference("h2o")["properties"]["scf_total_energy"]
    np.testing.assert_allclose(float(line.split()[2]), reference, rtol=0, atol=1e-8)

    # The text is the stream file's text: nothing was lost while following.
    out = io.StringIO()
    session = reports.text(tmp_path / "input.jsonl", out=out)
    assert printed == out.getvalue()
    assert session.runs[0].status == state.CONVERGED


def test_exit_status_and_errors(standard, tmp_path):
    stopped = launch(
        write_input(tmp_path, standard, extra="scf:\n  max_iterations: 2\n"),
        cwd=tmp_path,
    )
    assert stopped.returncode == 2
    assert "NOT CONVERGED after 2 steps" in stopped.stdout

    path = tmp_path / "dft.yaml"
    path.write_text(
        f"molecule:\n  file: {standard.molecule_path('h2')}\nmethod: b3lyp5\nbasis: def2-svp\n"
    )
    failed = launch(path, cwd=tmp_path)
    assert failed.returncode == 1
    assert "not implemented" in failed.stderr
    assert "calculation failed" in failed.stdout
    assert not (tmp_path / "dft.json").exists()

    missing = launch(tmp_path / "nowhere.yaml", cwd=tmp_path)
    assert missing.returncode == 1
    assert "nowhere.yaml" in missing.stderr and missing.stdout == ""


def test_view_none_prints_nothing_on_standard_output(standard, tmp_path):
    finished = launch(
        write_input(tmp_path, standard, "h2"), "--view", "none", cwd=tmp_path
    )
    assert finished.returncode == 0
    assert finished.stdout == ""
    assert "scf converged" in finished.stderr  # Delphi's own readable lines
    assert (tmp_path / "input.jsonl").exists()


def test_report_writes_the_html_page(standard, tmp_path):
    finished = launch(write_input(tmp_path, standard, "h2"), "--report", cwd=tmp_path)
    assert finished.returncode == 0, finished.stderr
    assert "converged after" in (tmp_path / "input.html").read_text()
    named = launch(
        write_input(tmp_path, standard, "h2"),
        "--view",
        "none",
        "--report",
        "r.html",
        cwd=tmp_path,
    )
    assert named.returncode == 0
    assert (tmp_path / "r.html").exists()


def test_a_stale_stream_file_is_not_shown(standard, tmp_path):
    (tmp_path / "input.jsonl").write_text(
        '{"event": "left over", "level": "info"}\n' * 500
    )
    finished = launch(write_input(tmp_path, standard, "h2"), cwd=tmp_path)
    assert finished.returncode == 0
    assert "left over" not in finished.stdout


def test_run_yaml_does_what_the_program_does(standard, delphi_binary, tmp_path):
    path = write_input(tmp_path, standard, "h2", extra="output: out.json\n")
    assert native.yaml_paths(path) == (tmp_path / "out.json", tmp_path / "out.jsonl")
    with log.capture():
        result = native.run_yaml(path)
    from_python = [json.loads(line)["event"] for line in open(tmp_path / "out.jsonl")]
    subprocess.run([delphi_binary, path], cwd=tmp_path, capture_output=True, check=True)
    from_program = [json.loads(line)["event"] for line in open(tmp_path / "out.jsonl")]
    assert from_python == from_program
    assert from_program[-1] == "result written"
    assert json.loads((tmp_path / "out.json").read_text()) == result


def test_watching_prints_a_calculation_as_text(water, water_basis, standard):
    out = io.StringIO()
    with reports.watching(out=out):
        result = delphi.hartree_fock(water, water_basis)
        delphi.run(standard.hf_config("h2"))
    printed = out.getvalue()
    assert printed.count("D E L P H I") == 2
    assert f"{fmt.energy(result.energy)} Eh" in printed
    assert printed.count("converged after") == 2


def test_watching_in_a_fresh_python_uses_standard_output_only(standard):
    script = (
        "from orbitall import delphi\n"
        "from orbitall.delphi.log import reports\n"
        "with reports.watching():\n"
        f"    delphi.run({standard.hf_config('h2')!r})\n"
        f"delphi.run({standard.hf_config('h2')!r})\n"
    )
    finished = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, text=True
    )
    assert finished.returncode == 0, finished.stderr
    assert finished.stdout.count("converged after") == 1
    # Afterwards, standard error is back to what it was: the JSON lines.
    lines = [json.loads(line) for line in finished.stderr.splitlines()]
    assert len({line["run_id"] for line in lines}) == 1
