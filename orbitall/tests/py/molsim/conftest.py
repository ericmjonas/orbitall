import numpy as np
import pytest
from orbitall import molsim

# Rounded example positions in Ångström, and made-up velocities and results.
WATER = [[0.0, 0.0, 0.1173], [0.0, 0.7572, -0.4692], [0.0, -0.7572, -0.4692]]


@pytest.fixture
def water():
    return molsim.AtomState(
        [8, 1, 1],
        WATER,
        charge=0,
        multiplicity=1,
        velocities=np.arange(9.0).reshape(3, 3) / 100,
    )


@pytest.fixture
def hydrogen():
    return molsim.AtomState(
        [1, 1],
        [[0.0, 0.0, 0.0], [0.0, 0.0, 0.74]],
        charge=0,
        multiplicity=1,
        masses=[1.008, 2.014],
    )


@pytest.fixture
def hydroxide():
    return molsim.AtomState(
        [8, 1], [[0.0, 0.0, 0.0], [0.0, 0.0, 0.97]], charge=-1, multiplicity=1
    )
