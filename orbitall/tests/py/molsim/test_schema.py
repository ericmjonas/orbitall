"""The three schemas."""

import json

import pyarrow as pa
from orbitall import units
from orbitall.molsim import schema


def required(a_schema):
    return [field.name for field in a_schema if not field.nullable]


def test_each_schema_includes_the_one_before():
    assert schema.state.names == [
        "atomicnos",
        "positions",
        "charge",
        "multiplicity",
        "velocities",
        "masses",
        "meta",
    ]
    assert schema.singlepoint.names == [*schema.state.names, "energy", "forces"]
    count = len(schema.singlepoint.names)
    assert schema.properties.names[:count] == schema.singlepoint.names
    for index, field in enumerate(schema.singlepoint):
        assert schema.properties.field(index).equals(field, check_metadata=True)


def test_required_columns():
    core = ["atomicnos", "positions", "charge", "multiplicity"]
    assert required(schema.state) == core
    assert required(schema.singlepoint) == [*core, "energy", "forces"]
    assert required(schema.properties) == [*core, "energy", "forces"]


def test_each_schema_names_itself():
    for name in ("state", "singlepoint", "properties"):
        described = json.loads(getattr(schema, name).metadata[b"molsim"])
        assert described == {"schema": f"molsim.{name}", "version": "1.0.0"}


def test_types_are_the_documented_ones():
    assert str(schema.state.field("atomicnos").type) == "list<element: uint8 not null>"
    assert (
        str(schema.state.field("positions").type)
        == "list<element: fixed_size_list<element: double not null>[3] not null>"
    )
    assert schema.state.field("charge").type == pa.int32()
    assert schema.state.field("meta").type == pa.string()
    assert schema.properties.field("quadrupole").type.list_size == 9


def test_every_unit_is_one_pint_knows():
    for field in schema.properties:
        if field.metadata:
            units.Quantity(1.0, field.metadata[b"unit"].decode())
    velocity = schema.state.field("velocities").metadata[b"unit"].decode()
    assert (1.0 * units.angstrom / units.fs).to(velocity).magnitude == 1.0
    force = schema.singlepoint.field("forces").metadata[b"unit"].decode()
    assert (1.0 * units.eV / units.angstrom).to(force).magnitude == 1.0


def test_a_prefix_names_every_state_field():
    names = [field.name for field in schema.state_fields("final_")]
    assert names == ["final_" + name for name in schema.state.names[:6]]


def test_no_column_is_a_bare_charges_or_spins():
    assert "charges" not in schema.properties.names
    assert "spins" not in schema.properties.names
