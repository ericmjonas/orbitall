"""Molsim: our own types for molecules.

So far there is one, `AtomState`: a molecule's atoms, where they are and how
they move, with its total charge and multiplicity.

    from orbitall import molsim

    water = molsim.AtomState(
        atomicnos=[8, 1, 1],
        positions=[[0.0, 0.0, 0.12], [0.0, 0.76, -0.47], [0.0, -0.76, -0.47]],
        charge=0,
        multiplicity=1,
    )
    water.positions  # a NumPy array of shape (3, 3), in Ångström

Positions are in Ångström, velocities in Å/fs and masses in atomic mass units;
see `UNITS.md` at the root of the repo. The type is Rust code. The design, and
what comes next, is in `research/orbitall-data-types`.
"""

from orbitall.native import AtomState

__all__ = ["AtomState", "to_parquet"]


def to_parquet(df, schema, location, compression="zstd"):
    """Write a pandas DataFrame to a Parquet file as one of our schemas.

    `schema` is one from `orbitall.molsim.schema`, such as
    `schema.singlepoint`, and `location` is the file's path. The DataFrame's
    columns are named as the schema's are. In a list column, such as
    `positions`, each cell is a NumPy array or a list, or None. Columns of the
    schema that the DataFrame lacks are written as nulls, and columns of the
    DataFrame that the schema lacks are left out.

    `compression` is zstd unless you name another, such as "snappy" or "none".
    """
    # Imported here so that `import orbitall.molsim` doesn't load pyarrow.
    from orbitall.molsim import codec

    codec.write_parquet(codec.table(schema, df), location, compression)
