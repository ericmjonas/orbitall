"""Molecules: reading files, charge and multiplicity, and simple properties."""

import json

import numpy as np
import pytest
from orbitall import delphi

ANGSTROM_PER_BOHR = 0.529177210544  # CODATA 2022


def write_xyz(folder, text, name="molecule.xyz"):
    path = folder / name
    path.write_text(text)
    return path


def test_xyz_positions_are_converted_from_angstrom_to_bohr(tmp_path):
    path = write_xyz(tmp_path, "2\ncomment\nH 0 0 0\nH 0.3 -0.4 1.2\n")
    molecule = delphi.Molecule.from_xyz(path)
    np.testing.assert_allclose(
        molecule.coordinates * ANGSTROM_PER_BOHR,
        [[0.0, 0.0, 0.0], [0.3, -0.4, 1.2]],
        rtol=1e-12,
        atol=1e-14,
    )


def test_xyz_is_neutral_singlet_unless_told_otherwise(tmp_path):
    path = write_xyz(tmp_path, "2\n\nO 0 0 0\nH 0 0 0.97\n")
    with pytest.raises(ValueError, match="multiplicity"):
        delphi.Molecule.from_xyz(path)  # OH has 9 electrons: not a singlet
    radical = delphi.Molecule.from_xyz(path, multiplicity=2)
    assert (radical.charge, radical.multiplicity, radical.n_electrons) == (0, 2, 9)
    anion = delphi.Molecule.from_xyz(path, charge=-1)
    assert (anion.charge, anion.multiplicity, anion.n_electrons) == (-1, 1, 10)


def test_example_water_file_reads(standard):
    water = delphi.Molecule.from_xyz(standard.examples_dir / "water.xyz")
    assert water.symbols == ["O", "H", "H"]
    assert water.atomic_numbers == [8, 1, 1]
    assert water.n_atoms == 3
    assert water.n_electrons == 10


def test_qcschema_file_gives_its_atoms_geometry_charge_and_multiplicity(
    standard, molecule_name
):
    data = json.loads(standard.molecule_path(molecule_name).read_text())
    molecule = standard.molecule(molecule_name)
    assert molecule.symbols == data["symbols"]
    np.testing.assert_array_equal(molecule.coordinates.ravel(), data["geometry"])
    assert molecule.charge == data["molecular_charge"]
    assert molecule.multiplicity == data["molecular_multiplicity"]


def test_from_file_chooses_the_format_by_extension(standard, water, tmp_path):
    from_json = delphi.Molecule.from_file(standard.molecule_path("h2o"))
    np.testing.assert_array_equal(from_json.coordinates, water.coordinates)
    from_xyz = delphi.Molecule.from_file(standard.examples_dir / "water.xyz")
    assert from_xyz.symbols == ["O", "H", "H"]
    other = write_xyz(tmp_path, "1\n\nHe 0 0 0\n", name="helium.txt")
    with pytest.raises(ValueError, match=r"\.xyz or \.json"):
        delphi.Molecule.from_file(other)


def test_from_file_charge_and_multiplicity_replace_the_files(standard):
    cation = delphi.Molecule.from_file(
        standard.molecule_path("h2o"), charge=1, multiplicity=2
    )
    assert (cation.charge, cation.multiplicity, cation.n_electrons) == (1, 2, 9)
    unchanged = delphi.Molecule.from_file(standard.molecule_path("oh-anion"))
    assert (unchanged.charge, unchanged.multiplicity) == (-1, 1)


def test_symbols_are_stored_in_standard_case():
    molecule = delphi.Molecule(
        ["cl", "H"], np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 2.4]])
    )
    assert molecule.symbols == ["Cl", "H"]
    assert molecule.atomic_numbers == [17, 1]


@pytest.mark.parametrize(
    ("charge", "multiplicity"),
    [(0, 2), (0, 4), (1, 1), (-1, 3), (0, 0), (0, 13)],
)
def test_impossible_multiplicity_is_refused(water, charge, multiplicity):
    # Water has 10 electrons, so 10 - charge of them must pair up.
    with pytest.raises(ValueError, match="multiplicity"):
        delphi.Molecule(water.symbols, water.coordinates, charge, multiplicity)


@pytest.mark.parametrize(
    ("charge", "multiplicity"), [(0, 1), (0, 3), (1, 2), (-1, 2), (2, 3)]
)
def test_possible_multiplicity_is_accepted(water, charge, multiplicity):
    molecule = delphi.Molecule(water.symbols, water.coordinates, charge, multiplicity)
    assert molecule.n_electrons == 10 - charge
    assert molecule.multiplicity == multiplicity


def test_charge_cannot_remove_more_electrons_than_there_are():
    with pytest.raises(ValueError, match="charge"):
        delphi.Molecule(
            ["H", "H"], np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 1.4]]), charge=3
        )


def test_bad_input_is_refused(tmp_path):
    one_atom = np.zeros((1, 3))
    with pytest.raises(ValueError, match="unknown element"):
        delphi.Molecule(["Xx"], one_atom)
    with pytest.raises(ValueError, match="shape"):
        delphi.Molecule(["H", "H"], one_atom)
    with pytest.raises(ValueError, match="same position"):
        delphi.Molecule(["H", "H"], np.zeros((2, 3)))
    with pytest.raises(ValueError, match="finite"):
        delphi.Molecule(["He"], np.array([[0.0, np.nan, 0.0]]))
    with pytest.raises(ValueError, match="2 atoms"):
        delphi.Molecule.from_xyz(write_xyz(tmp_path, "2\n\nH 0 0 0\n"))
    with pytest.raises(ValueError, match="more atom lines"):
        delphi.Molecule.from_xyz(write_xyz(tmp_path, "1\n\nHe 0 0 0\nHe 0 0 1\n"))
    with pytest.raises(ValueError, match="not a number"):
        delphi.Molecule.from_xyz(write_xyz(tmp_path, "1\n\nHe 0 zero 0\n"))
    with pytest.raises(OSError, match="missing.xyz"):
        delphi.Molecule.from_xyz(tmp_path / "missing.xyz")
    not_a_molecule = tmp_path / "bad.json"
    not_a_molecule.write_text('{"symbols": ["H"]}')
    with pytest.raises(ValueError, match="QCSchema"):
        delphi.Molecule.from_qcschema(not_a_molecule)


def test_nuclear_repulsion_of_two_protons_is_one_over_the_distance():
    molecule = delphi.Molecule(["H", "H"], np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 1.6]]))
    np.testing.assert_allclose(molecule.nuclear_repulsion(), 1 / 1.6, rtol=1e-14)


def test_nuclear_repulsion_matches_pyscf(standard, closed_shell_name):
    expected = standard.reference(closed_shell_name)["properties"][
        "nuclear_repulsion_energy"
    ]
    molecule = standard.molecule(closed_shell_name)
    np.testing.assert_allclose(molecule.nuclear_repulsion(), expected, rtol=1e-13)


def test_from_file_checks_the_values_it_uses_not_the_files(tmp_path):
    # With no multiplicity in the file it would be 1, which CH3's nine
    # electrons can't have. A given multiplicity is used instead.
    path = tmp_path / "ch3.json"
    path.write_text(
        json.dumps({"symbols": ["C", "H", "H", "H"], "geometry": list(range(12))})
    )
    with pytest.raises(ValueError, match="multiplicity 1"):
        delphi.Molecule.from_file(path)
    radical = delphi.Molecule.from_file(path, multiplicity=2)
    assert (radical.charge, radical.multiplicity) == (0, 2)
    cation = delphi.Molecule.from_file(path, charge=1)
    assert (cation.charge, cation.multiplicity) == (1, 1)
