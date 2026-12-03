"""The Rust driver: from Python with a dict, and as the `delphi` program."""

import json
import subprocess

import numpy as np
import pytest

from orbitall import delphi
from orbitall.delphi import log


def test_energy_matches_pyscf(standard, closed_shell_name):
    result = delphi.run(standard.hf_config(closed_shell_name))
    properties = standard.reference(closed_shell_name)["properties"]
    assert result["converged"]
    np.testing.assert_allclose(
        result["scf_total_energy"], properties["scf_total_energy"], rtol=0, atol=1e-8
    )
    np.testing.assert_allclose(
        [
            result["nuclear_repulsion_energy"],
            result["scf_one_electron_energy"],
            result["scf_two_electron_energy"],
        ],
        [
            properties["nuclear_repulsion_energy"],
            properties["scf_one_electron_energy"],
            properties["scf_two_electron_energy"],
        ],
        rtol=0,
        atol=1e-6,
    )
    for key in (
        "calcinfo_natom",
        "calcinfo_nbasis",
        "calcinfo_nalpha",
        "calcinfo_nbeta",
    ):
        assert result[key] == properties[key], key


def test_driver_takes_the_same_steps_as_the_python_loop(standard, small_name):
    molecule = standard.molecule(small_name)
    loop = delphi.hartree_fock(molecule, delphi.Basis(molecule, standard.basis))
    driver = delphi.run(standard.hf_config(small_name))
    assert driver["scf_iterations"] == len(loop.steps) == len(driver["steps"])
    for key in ("energy", "energy_change", "error"):
        np.testing.assert_allclose(
            [step[key] for step in driver["steps"]],
            [getattr(step, key) for step in loop.steps],
            rtol=0,
            atol=1e-11,
            err_msg=key,
        )
    np.testing.assert_allclose(
        driver["orbital_energies"], loop.orbital_energies, atol=1e-10
    )


def test_molecule_can_be_given_inline(standard, water):
    from_file = delphi.run(standard.hf_config("h2o"))
    inline = delphi.run(
        {
            "molecule": {
                "symbols": water.symbols,
                "geometry": water.coordinates.ravel().tolist(),
            },
            "method": "hf",
            "basis": standard.basis,
        }
    )
    np.testing.assert_allclose(
        inline["scf_total_energy"], from_file["scf_total_energy"], rtol=0, atol=1e-12
    )


def test_charge_in_the_config_changes_the_molecule(standard):
    # OH with one more electron is the OH anion.
    config = standard.hf_config("oh")
    config["molecule"] |= {"charge": -1, "multiplicity": 1}
    result = delphi.run(config)
    expected = standard.reference("oh-anion")["properties"]["scf_total_energy"]
    np.testing.assert_allclose(result["scf_total_energy"], expected, rtol=0, atol=1e-8)


def test_scf_settings_are_used(standard):
    stopped = delphi.run(standard.hf_config("h2o", scf={"max_iterations": 2}))
    assert not stopped["converged"]
    assert stopped["scf_iterations"] == 2
    plain = delphi.run(
        standard.hf_config("h2o", scf={"diis_vectors": 0, "max_iterations": 200})
    )
    with_diis = delphi.run(standard.hf_config("h2o"))
    assert plain["converged"]
    assert plain["scf_iterations"] > with_diis["scf_iterations"]
    np.testing.assert_allclose(
        plain["scf_total_energy"], with_diis["scf_total_energy"], rtol=0, atol=1e-9
    )


def test_output_file_holds_the_returned_result(standard, tmp_path):
    output = tmp_path / "result.json"
    result = delphi.run(standard.hf_config("h2", output=str(output)))
    assert json.loads(output.read_text()) == result


@pytest.mark.parametrize("method", ["b3lyp", "B3LYP", "pbe", "lda"])
def test_density_functionals_are_not_implemented_yet(standard, method):
    config = standard.hf_config("h2o") | {"method": method}
    with pytest.raises(NotImplementedError, match="density functionals"):
        delphi.run(config)


def test_open_shells_are_not_implemented_yet(standard, open_shell_name):
    with pytest.raises(NotImplementedError, match="open shells"):
        delphi.run(standard.hf_config(open_shell_name))


def test_bad_configs_are_refused(standard):
    good = standard.hf_config("h2o")
    with pytest.raises(ValueError, match="unknown method"):
        delphi.run(good | {"method": "ccsd"})
    with pytest.raises(ValueError, match="unknown basis"):
        delphi.run(good | {"basis": "sto-3g"})
    with pytest.raises(ValueError, match="unknown field"):
        delphi.run(good | {"functional": "b3lyp"})
    with pytest.raises(ValueError, match="missing field"):
        delphi.run({"molecule": good["molecule"], "method": "hf"})
    with pytest.raises(ValueError, match="either"):
        delphi.run(good | {"molecule": {"symbols": ["H", "H"]}})
    with pytest.raises(OSError, match="nowhere.xyz"):
        delphi.run(good | {"molecule": {"file": "nowhere.xyz"}})


def write_yaml(folder, text):
    path = folder / "input.yaml"
    path.write_text(text)
    return path


def run_binary(binary, yaml_path, cwd):
    return subprocess.run([binary, yaml_path], cwd=cwd, capture_output=True, text=True)


def test_program_runs_a_yaml_file_and_matches_the_dict(
    standard, delphi_binary, tmp_path
):
    yaml_path = write_yaml(
        tmp_path,
        f"molecule:\n  file: {standard.molecule_path('h2o')}\nmethod: hf\nbasis: def2-svp\n",
    )
    finished = run_binary(delphi_binary, yaml_path, tmp_path)
    assert finished.returncode == 0, finished.stderr
    assert finished.stdout == ""
    from_program = json.loads((tmp_path / "input.json").read_text())
    from_dict = delphi.run(standard.hf_config("h2o"))
    np.testing.assert_allclose(
        [step["energy"] for step in from_program["steps"]],
        [step["energy"] for step in from_dict["steps"]],
        rtol=0,
        atol=1e-11,
    )
    assert from_program["converged"]


def test_program_writes_the_stream_next_to_the_result(
    standard, delphi_binary, tmp_path
):
    yaml_path = write_yaml(
        tmp_path,
        f"molecule:\n  file: {standard.molecule_path('h2')}\nmethod: hf\nbasis: def2-svp\n",
    )
    finished = run_binary(delphi_binary, yaml_path, tmp_path)
    assert finished.returncode == 0, finished.stderr
    assert finished.stdout == ""
    events = log.read(tmp_path / "input.jsonl")
    result = json.loads((tmp_path / "input.json").read_text())
    assert set(events.source) == {"rust"}
    assert list(events.event[events.run_id.notna()])[:2] == [
        "span opened",
        "run started",
    ]
    steps = events[events.event == "scf step"]
    assert list(steps.iteration) == list(range(1, result["scf_iterations"] + 1))
    final = events[events.event == "scf converged"].iloc[-1]
    assert final.energy == result["scf_total_energy"]
    assert final.orbital_energies == result["orbital_energies"]
    assert events.event.iloc[-1] == "result written"
    # Standard error shows readable progress, not the JSON lines.
    assert "scf converged" in finished.stderr
    assert not finished.stderr.lstrip().startswith("{")


def test_program_logs_a_failure_to_its_stream(standard, delphi_binary, tmp_path):
    yaml_path = write_yaml(
        tmp_path,
        f"molecule:\n  file: {standard.molecule_path('h2')}\nmethod: b3lyp\nbasis: def2-svp\n",
    )
    finished = run_binary(delphi_binary, yaml_path, tmp_path)
    assert finished.returncode == 1
    [failure] = [
        json.loads(line)
        for line in (tmp_path / "input.jsonl").read_text().splitlines()
        if "calculation failed" in line
    ]
    assert failure["level"] == "error"
    assert "not implemented" in failure["error"]


def test_program_takes_paths_from_the_yaml_files_folder(
    standard, delphi_binary, tmp_path
):
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    (inputs / "water.xyz").write_text((standard.examples_dir / "water.xyz").read_text())
    yaml_path = write_yaml(
        inputs,
        "molecule:\n  file: water.xyz\nmethod: hf\nbasis: def2-svp\n"
        "output: out/water.json\nlog: logs/water.jsonl\n",
    )
    (inputs / "out").mkdir()
    (inputs / "logs").mkdir()
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    finished = run_binary(delphi_binary, yaml_path, elsewhere)
    assert finished.returncode == 0, finished.stderr
    result = json.loads((inputs / "out" / "water.json").read_text())
    expected = standard.reference("h2o")["properties"]["scf_total_energy"]
    np.testing.assert_allclose(result["scf_total_energy"], expected, rtol=0, atol=1e-6)
    assert "scf converged" in set(log.read(inputs / "logs" / "water.jsonl").event)
    assert list(elsewhere.iterdir()) == []


def test_example_input_runs(standard, delphi_binary, tmp_path):
    for name in ("water.xyz", "water.yaml"):
        (tmp_path / name).write_text((standard.examples_dir / name).read_text())
    finished = run_binary(delphi_binary, tmp_path / "water.yaml", tmp_path)
    assert finished.returncode == 0, finished.stderr
    assert json.loads((tmp_path / "water.json").read_text())["converged"]


def test_program_exit_status_tells_errors_from_not_converging(
    standard, delphi_binary, tmp_path
):
    molecule = f"molecule:\n  file: {standard.molecule_path('h2o')}\n"
    not_implemented = run_binary(
        delphi_binary,
        write_yaml(tmp_path, molecule + "method: b3lyp\nbasis: def2-svp\n"),
        tmp_path,
    )
    assert not_implemented.returncode == 1
    assert "not implemented" in not_implemented.stderr
    assert not_implemented.stdout == ""
    assert not (tmp_path / "input.json").exists()

    stopped = run_binary(
        delphi_binary,
        write_yaml(
            tmp_path,
            molecule + "method: hf\nbasis: def2-svp\nscf:\n  max_iterations: 2\n",
        ),
        tmp_path,
    )
    assert stopped.returncode == 2
    assert not json.loads((tmp_path / "input.json").read_text())["converged"]

    no_arguments = subprocess.run([delphi_binary], capture_output=True, text=True)
    assert no_arguments.returncode == 1
    assert "usage" in no_arguments.stderr
    assert no_arguments.stdout == ""
