"""AtomState from Python: making one, its arrays, and what it refuses."""

import copy
import pickle

import numpy as np
import pytest
from orbitall import molsim

# Water, with rounded example positions in Ångström.
WATER = [[0.0, 0.0, 0.1173], [0.0, 0.7572, -0.4692], [0.0, -0.7572, -0.4692]]


def water(**more):
    return molsim.AtomState([8, 1, 1], WATER, charge=0, multiplicity=1, **more)


def test_arrays_come_back_as_numpy_arrays():
    state = water()
    assert state.atomicnos.dtype == np.uint8
    assert state.atomicnos.tolist() == [8, 1, 1]
    assert state.positions.dtype == np.float64
    assert state.positions.shape == (3, 3)
    np.testing.assert_array_equal(state.positions, WATER)
    assert (state.charge, state.multiplicity) == (0, 1)
    assert (state.n_atoms, state.n_electrons) == (3, 10)


def test_velocities_and_masses_are_none_unless_given():
    state = water()
    assert state.velocities is None
    assert state.masses is None
    velocities = np.arange(9.0).reshape(3, 3) / 100
    state = water(velocities=velocities, masses=[15.999, 1.008, 2.014])
    np.testing.assert_array_equal(state.velocities, velocities)
    assert state.masses.tolist() == [15.999, 1.008, 2.014]


@pytest.mark.parametrize(
    "atomicnos",
    [
        pytest.param([8, 1, 1], id="list"),
        pytest.param(np.array([8, 1, 1]), id="int64"),
        pytest.param(np.array([8, 1, 1], dtype=np.uint8), id="uint8"),
    ],
)
def test_atomicnos_can_be_any_integers(atomicnos):
    state = molsim.AtomState(atomicnos, WATER, charge=0, multiplicity=1)
    assert state.atomicnos.tolist() == [8, 1, 1]


def test_atomicnos_must_be_whole_numbers():
    with pytest.raises(TypeError):
        molsim.AtomState([8.5, 1, 1], WATER, charge=0, multiplicity=1)


def test_positions_can_be_any_array_of_numbers():
    as_float32 = np.array(WATER, dtype=np.float32)
    state = molsim.AtomState([8, 1, 1], as_float32, charge=0, multiplicity=1)
    np.testing.assert_array_equal(state.positions, as_float32.astype(np.float64))
    # A view that isn't contiguous: every other row of a longer array.
    padded = np.zeros((6, 3))
    padded[::2] = WATER
    state = molsim.AtomState([8, 1, 1], padded[::2], charge=0, multiplicity=1)
    np.testing.assert_array_equal(state.positions, WATER)


def test_arrays_are_copies():
    positions = np.array(WATER)
    state = molsim.AtomState([8, 1, 1], positions, charge=0, multiplicity=1)
    positions[0, 0] = 99.0
    assert state.positions[0, 0] == 0.0
    state.positions[0, 0] = 99.0
    assert state.positions[0, 0] == 0.0


def test_charge_and_multiplicity_must_be_given():
    with pytest.raises(TypeError, match="charge"):
        molsim.AtomState([8, 1, 1], WATER)
    with pytest.raises(TypeError, match="multiplicity"):
        molsim.AtomState([8, 1, 1], WATER, charge=0)


def test_a_state_cannot_be_changed():
    state = water()
    with pytest.raises(AttributeError):
        state.charge = 1


def test_multiplicity_must_fit_the_electrons():
    hydroxyl = [[0.0, 0.0, 0.0], [0.0, 0.0, 0.97]]
    with pytest.raises(ValueError, match="9 electrons can't have multiplicity 1"):
        molsim.AtomState([8, 1], hydroxyl, charge=0, multiplicity=1)
    assert molsim.AtomState([8, 1], hydroxyl, charge=0, multiplicity=2).n_electrons == 9
    assert (
        molsim.AtomState([8, 1], hydroxyl, charge=-1, multiplicity=1).n_electrons == 10
    )


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ({"atomicnos": [8, 1, 300]}, "atomic number 300 is not an element"),
        ({"atomicnos": [8, 1, 0]}, "atomic number 0 is not an element"),
        ({"atomicnos": [8, 1, -1]}, "atomic number -1 is not an element"),
        ({"atomicnos": [8, 1]}, "2 atoms need 2 positions, got 3"),
        ({"positions": np.zeros((3, 2))}, r"positions must have shape \(atoms, 3\)"),
        ({"positions": np.full((3, 3), np.nan)}, "positions must be finite"),
        ({"velocities": np.zeros((2, 3))}, "3 atoms need 3 velocities, got 2"),
        ({"velocities": np.zeros((3, 4))}, r"velocities must have shape \(atoms, 3\)"),
        ({"masses": [16.0, 1.0]}, "3 atoms need 3 masses, got 2"),
        ({"masses": [16.0, 1.0, 0.0]}, "masses must be finite and greater than zero"),
    ],
)
def test_bad_arrays_are_refused(change, message):
    arguments = {"atomicnos": [8, 1, 1], "positions": WATER} | change
    with pytest.raises(ValueError, match=message):
        molsim.AtomState(**arguments, charge=0, multiplicity=1)


def test_states_compare_by_value():
    assert water() == water()
    assert water() != water(masses=[15.999, 1.008, 1.008])
    assert water() != molsim.AtomState([8, 1, 1], WATER, charge=0, multiplicity=3)


def test_repr_says_what_the_state_holds():
    assert repr(water()) == "AtomState(3 atoms, charge=0, multiplicity=1)"
    state = water(velocities=np.zeros((3, 3)))
    assert (
        repr(state) == "AtomState(3 atoms, charge=0, multiplicity=1, with velocities)"
    )


def test_states_can_be_pickled_and_copied():
    plain = water()
    full = water(
        velocities=np.arange(9.0).reshape(3, 3) / 100, masses=[15.999, 1.008, 2.014]
    )
    for state in (plain, full):
        assert pickle.loads(pickle.dumps(state)) == state
        assert copy.deepcopy(state) == state
        assert copy.copy(state) == state
    assert pickle.loads(pickle.dumps(plain)).velocities is None


def test_states_can_be_sent_to_another_process():
    from concurrent.futures import ProcessPoolExecutor

    state = water(masses=[15.999, 1.008, 2.014])
    with ProcessPoolExecutor(max_workers=1) as pool:
        # copy.copy, because the worker can import it; it can't import this file.
        assert pool.submit(copy.copy, state).result() == state
