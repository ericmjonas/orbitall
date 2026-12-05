import subprocess
import sys

import numpy as np
import pytest

import orbitall


def misaligned_array():
    """Return [1.0, 2.0, 3.0] as a field of packed 9-byte records."""
    records = np.zeros(3, dtype=[("tag", "i1"), ("value", "f8")])
    records["value"] = [1.0, 2.0, 3.0]
    values = records["value"]
    assert not values.flags.aligned
    return values


def test_hello_greets_by_name():
    assert orbitall.hello("NumPy") == "Hello, NumPy!"


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        pytest.param(np.array([1.0, 2.0, 3.0]), 14.0, id="contiguous"),
        pytest.param(np.array([1.0, 9.0, 2.0, 9.0, 3.0])[::2], 14.0, id="strided"),
        pytest.param(np.array([3.0, 2.0, 1.0])[::-1], 14.0, id="reversed"),
        pytest.param(np.array([], dtype=np.float64), 0.0, id="empty"),
    ],
)
def test_sum_squares(values, expected):
    assert orbitall.sum_squares(values) == expected


def test_sum_squares_accepts_read_only_array():
    values = np.array([1.0, 2.0, 3.0])
    values.flags.writeable = False
    assert orbitall.sum_squares(values) == 14.0


@pytest.mark.parametrize(
    "values",
    [
        pytest.param(np.ones(3, dtype=np.float32), id="float32"),
        pytest.param(np.ones(3, dtype=np.int64), id="int64"),
        pytest.param(np.ones((3, 1)), id="two-dimensional"),
        pytest.param([1.0, 2.0, 3.0], id="list"),
    ],
)
def test_sum_squares_rejects_input_that_would_need_converting(values):
    with pytest.raises(TypeError):
        orbitall.sum_squares(values)


def test_sum_squares_rejects_misaligned_array():
    values = misaligned_array()
    with pytest.raises(ValueError, match="aligned"):
        orbitall.sum_squares(values)


def test_scale_inplace_writes_to_the_callers_memory():
    values = np.array([1.0, 2.0, 3.0])
    address = values.ctypes.data
    assert orbitall.scale_inplace(values, 10.0) is None
    assert values.tolist() == [10.0, 20.0, 30.0]
    assert values.ctypes.data == address


@pytest.mark.parametrize(
    ("view", "expected"),
    [
        pytest.param(slice(None, None, 2), [10.0, 2.0, 30.0, 4.0], id="strided"),
        pytest.param(slice(1, None, -1), [10.0, 20.0, 3.0, 4.0], id="reversed"),
    ],
)
def test_scale_inplace_changes_only_the_view(view, expected):
    base = np.array([1.0, 2.0, 3.0, 4.0])
    orbitall.scale_inplace(base[view], 10.0)
    assert base.tolist() == expected


def test_scale_inplace_rejects_read_only_array():
    values = np.array([1.0, 2.0, 3.0])
    values.flags.writeable = False
    with pytest.raises(TypeError):
        orbitall.scale_inplace(values, 10.0)
    assert values.tolist() == [1.0, 2.0, 3.0]


def test_scale_inplace_rejects_wrong_dtype():
    values = np.ones(3, dtype=np.float32)
    with pytest.raises(TypeError):
        orbitall.scale_inplace(values, 10.0)
    assert values.tolist() == [1.0, 1.0, 1.0]


def test_scale_inplace_rejects_misaligned_array():
    values = misaligned_array()
    with pytest.raises(ValueError, match="aligned"):
        orbitall.scale_inplace(values, 10.0)
    assert values.tolist() == [1.0, 2.0, 3.0]


@pytest.mark.parametrize(("n", "expected"), [(0, []), (4, [0.0, 1.0, 4.0, 9.0])])
def test_arange_squares(n, expected):
    result = orbitall.arange_squares(n)
    assert result.dtype == np.float64
    assert result.tolist() == expected


def test_arange_squares_uses_rust_memory():
    result = orbitall.arange_squares(4)
    # NumPy would own the data if it had been copied out of Rust.
    assert not result.flags.owndata
    assert result.base is not None
    assert result.flags.writeable


def test_units_have_codata_2022_values():
    from orbitall import units

    # CODATA 2022. ASE's default, CODATA 2014, gives 27.211386024...; see UNITS.md.
    assert pytest.approx(27.211386245981, rel=1e-12) == units.HARTREE_IN_EV
    assert pytest.approx(0.529177210544, rel=1e-11) == units.BOHR_IN_ANGSTROM


def test_units_are_pints_and_the_numbers_come_from_them():
    import pint
    from orbitall import units

    assert isinstance(units.eV, pint.Unit)
    assert (1.0 * units.hartree).to(units.eV).magnitude == units.HARTREE_IN_EV
    assert (1.0 * units.bohr).to(units.angstrom).magnitude == units.BOHR_IN_ANGSTROM
    assert units.Quantity(1.0, "hartree").to("eV").magnitude == units.HARTREE_IN_EV
    # Per mole is already divided out, so these convert straight to eV.
    assert (
        pytest.approx(units.HARTREE_IN_EV, rel=1e-9)
        == 627.5094740631 * units.KCAL_PER_MOL_IN_EV
    )
    assert (
        pytest.approx(4.184, rel=1e-12)
        == units.KCAL_PER_MOL_IN_EV / units.KJ_PER_MOL_IN_EV
    )
    assert (1.0 * units.e * units.angstrom).to(units.debye).magnitude == pytest.approx(
        1 / units.DEBYE_IN_E_ANGSTROM
    )
    # (1/2) m v^2 for 1 amu at 1 A/fs.
    kinetic = 0.5 * (1.0 * units.amu) * (1.0 * units.angstrom / units.fs) ** 2
    assert kinetic.to(units.eV).magnitude == pytest.approx(
        0.5 * units.AMU_ANGSTROM2_PER_FS2_IN_EV
    )


def test_a_unit_that_is_not_listed_is_an_error():
    from orbitall import units

    with pytest.raises(AttributeError):
        getattr(units, "furlong")


def test_importing_orbitall_does_not_import_pint():
    code = "import sys, orbitall, orbitall.delphi; print('pint' in sys.modules)"
    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert result.stdout.strip() == "False"
