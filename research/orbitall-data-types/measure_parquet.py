"""Measure how the proposed Parquet layout behaves, on real rows.

The rows are the 400 OMol25 validation structures that orca-01 downloaded
(`research/orca-01/data/reference_rows.json`, from ColabFit's copy, CC BY 4.0).
Their energies and forces are in eV and eV/Å as OMol25 converted them, with
ASE's constants; this script stores them unchanged, since it only measures
sizes and round trips.

It needs pyarrow, polars, duckdb and pandas, which aren't in the project's env.
See "Rerun the measurements" in README.md.

    python measure_parquet.py --out <folder>               # measure, and write from_python.parquet
    python measure_parquet.py --out <folder> --read-rust   # check from_rust.parquet, written by rust-check
"""

import argparse
import json
import time
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
import polars as pl
import pyarrow as pa
import pyarrow.parquet as pq

HERE = Path(__file__).resolve().parent
ROWS = HERE.parent / "orca-01" / "data" / "reference_rows.json"

VEC3 = pa.list_(pa.field("element", pa.float64(), nullable=False), 3)
PER_ATOM_VEC3 = pa.list_(pa.field("element", VEC3, nullable=False))
PER_ATOM = pa.list_(pa.field("element", pa.float64(), nullable=False))
# The leaf column of a per-atom vector, as Parquet names it.
VEC3_LEAF = ".list.element.list.element"
LIST_LEAF = ".list.element"


def field(name, kind, unit=None, shape=None, required=False):
    metadata = {}
    if unit:
        metadata["unit"] = unit
    if shape:
        metadata["shape"] = shape
    return pa.field(name, kind, nullable=not required, metadata=metadata or None)


# A cut-down version of the proposed schema: enough to test every kind of column.
SCHEMA = pa.schema(
    [
        field("id", pa.string()),
        field(
            "atomic_numbers",
            pa.list_(pa.field("element", pa.uint8(), nullable=False)),
            shape="natoms",
            required=True,
        ),
        field("positions", PER_ATOM_VEC3, "angstrom", "natoms,3", required=True),
        field("charge", pa.int32(), "e", required=True),
        field("multiplicity", pa.int32(), required=True),
        field("velocities", PER_ATOM_VEC3, "(eV / amu) ** 0.5", "natoms,3"),
        field("masses", PER_ATOM, "amu", "natoms"),
        field("method", pa.string()),
        field("basis", pa.string()),
        field("program", pa.string()),
        field("energy", pa.float64(), "eV"),
        field("forces", PER_ATOM_VEC3, "eV / angstrom", "natoms,3"),
        field("dipole", VEC3, "e * angstrom", "3"),
        field("hessian", PER_ATOM, "eV / angstrom ** 2", "3*natoms,3*natoms"),
        field("mulliken_charges", PER_ATOM, "e", "natoms"),
        field("lowdin_charges", PER_ATOM, "e", "natoms"),
        field("nbo_charges", PER_ATOM, "e", "natoms"),
        field("mulliken_spins", PER_ATOM, shape="natoms"),  # unpaired electrons
        field("s_squared", pa.float64()),
    ],
    metadata={"molsim": json.dumps({"version": "0.1.0"})},
)
FLOAT_LEAVES = (
    [name + VEC3_LEAF for name in ("positions", "velocities", "forces")]
    + [
        name + LIST_LEAF
        for name in (
            "masses",
            "dipole",
            "hessian",
            "mulliken_charges",
            "lowdin_charges",
            "nbo_charges",
            "mulliken_spins",
        )
    ]
    + ["energy", "s_squared"]
)
STRING_COLUMNS = ["id", "method", "basis", "program"]


def load_rows():
    return json.loads(ROWS.read_text())


def build_table(rows):
    """The real rows in the proposed schema. Columns OMol25 has no data for,
    such as velocities and the Hessian, are all null."""
    count = len(rows)
    metadata = [row["property_metadata"] for row in rows]
    columns = {
        "id": [row["names"][0] for row in rows],
        "atomic_numbers": [row["atomic_numbers"] for row in rows],
        "positions": [row["positions"] for row in rows],
        "charge": [item["charge"] for item in metadata],
        # OMol25 calls the multiplicity `spin`. ColabFit's own `multiplicity`
        # column is something else: a count of duplicate rows.
        "multiplicity": [item["spin"] for item in metadata],
        "velocities": [None] * count,
        "masses": [None] * count,
        "method": [row["method"] for row in rows],
        "basis": [item["basis_set"] for item in metadata],
        "program": [row["software"] for row in rows],
        "energy": [row["energy"] for row in rows],
        "forces": [row["atomic_forces"] for row in rows],
        "dipole": [None] * count,
        "hessian": [None] * count,
        "mulliken_charges": [item.get("mulliken_charges") for item in metadata],
        "lowdin_charges": [item.get("lowdin_charges") for item in metadata],
        "nbo_charges": [item.get("nbo_charges") for item in metadata],
        "mulliken_spins": [item.get("mulliken_spins") for item in metadata],
        "s_squared": [item["s_squared"] for item in metadata],
    }
    return pa.table(columns, schema=SCHEMA)


def write(table, path, **options):
    """Write with the settings we propose: zstd, a dictionary only for
    strings, and byte-stream-split for floats."""
    settings = {
        "compression": "zstd",
        "use_dictionary": [
            name for name in STRING_COLUMNS if name in table.column_names
        ],
        "use_byte_stream_split": [
            leaf for leaf in FLOAT_LEAVES if leaf.split(".")[0] in table.column_names
        ],
    }
    settings.update(options)
    pq.write_table(table, path, **settings)
    return path.stat().st_size


def heading(text):
    print(f"\n## {text}\n")


def measure_columns(table, folder):
    heading("Size of each column, for the 400 real rows")
    path = folder / "from_python.parquet"
    total = write(table, path)
    atoms = sum(len(numbers) for numbers in table["atomic_numbers"].to_pylist())
    print(f"rows: {table.num_rows}, atoms: {atoms}, file: {total:,} bytes")
    group = pq.ParquetFile(path).metadata.row_group(0)
    for index in range(group.num_columns):
        column = group.column(index)
        print(
            f"  {column.path_in_schema:40s} {column.total_compressed_size:>9,} bytes"
            f"  {'+'.join(column.encodings)}"
        )
    return path


def measure_null_columns(table, folder):
    heading("What an all-null column costs")
    path = folder / "scratch.parquet"
    filled = [
        name for name in table.column_names if table[name].null_count < table.num_rows
    ]
    empty = [name for name in table.column_names if name not in filled]
    with_nulls = write(table, path)
    without = write(table.select(filled), path)
    print(
        f"400 real rows: {with_nulls:,} bytes with the {len(empty)} all-null columns "
        f"({', '.join(empty)}), {without:,} without: "
        f"{(with_nulls - without) / len(empty):.0f} bytes per null column"
    )
    rows = 1_000_000
    for groups, group_size in ((1, rows), (100, rows // 100)):
        sizes = []
        for extra in (0, 50):
            columns = {"key": pa.array(np.arange(rows, dtype=np.int32))}
            for index in range(extra):
                kind = PER_ATOM_VEC3 if index % 2 else pa.float64()
                columns[f"null{index}"] = pa.nulls(rows, kind)
            pq.write_table(
                pa.table(columns), path, compression="zstd", row_group_size=group_size
            )
            sizes.append(path.stat().st_size)
        per_column = (sizes[1] - sizes[0]) / 50
        print(
            f"1,000,000 rows in {groups} row group(s): {per_column:,.0f} bytes per null "
            f"column, {per_column / groups:.0f} per column per row group"
        )


def measure_layouts(rows, folder):
    heading("Layouts and encodings for an N x 3 float column")
    path = folder / "scratch.parquet"
    raw = sum(row["nsites"] for row in rows) * 3 * 8
    print(f"raw size of one N x 3 float64 column: {raw:,} bytes")
    settings = {
        "pyarrow's defaults (dictionary, snappy)": {},
        "dictionary, zstd": {"compression": "zstd"},
        "plain, zstd": {"compression": "zstd", "use_dictionary": False},
        "byte-stream-split, zstd": {
            "compression": "zstd",
            "use_dictionary": False,
            "use_byte_stream_split": True,
        },
    }
    for key in ("positions", "atomic_forces"):
        data = [row[key] for row in rows]
        flat = [np.asarray(item).ravel().tolist() for item in data]
        layouts = {
            "list<fixed_size_list<float64, 3>>": pa.array(data, PER_ATOM_VEC3),
            "list<list<float64>>": pa.array(data, pa.list_(pa.list_(pa.float64()))),
            "flat list<float64>": pa.array(flat, pa.list_(pa.float64())),
            "list<fixed_size_list<float32, 3>>": pa.array(
                data, pa.list_(pa.list_(pa.float32(), 3))
            ),
        }
        print(f"{key}:")
        for layout, array in layouts.items():
            sizes = []
            for label, options in settings.items():
                pq.write_table(pa.table({"x": array}), path, **options)
                sizes.append(f"{label}: {path.stat().st_size:,}")
            print(f"  {layout:34s} " + "; ".join(sizes))


def measure_float32(rows):
    heading("What float32 would lose")
    energy = np.array([row["energy"] for row in rows])
    forces = np.concatenate([np.ravel(row["atomic_forces"]) for row in rows])
    positions = np.concatenate([np.ravel(row["positions"]) for row in rows])
    for name, values, unit in (
        ("energy", energy, "eV"),
        ("forces", forces, "eV/Å"),
        ("positions", positions, "Å"),
    ):
        error = np.abs(values.astype(np.float32).astype(np.float64) - values).max()
        print(
            f"{name}: largest error {error:.2e} {unit} "
            f"(values from {values.min():.6g} to {values.max():.6g})"
        )


def describe(table):
    return {item.name: str(item.type) for item in table.schema}


def measure_readers(path, folder):
    heading("What each reader sees")
    print(
        f"pyarrow {pa.__version__}, polars {pl.__version__}, "
        f"duckdb {duckdb.__version__}, pandas {pd.__version__}"
    )
    table = pq.read_table(path)
    print(
        "pyarrow: schema, nullability and all metadata equal to what was written:",
        table.schema.equals(SCHEMA, check_metadata=True),
    )
    print("pyarrow: positions is", table.schema.field("positions").type)
    print("pyarrow: positions metadata", table.schema.field("positions").metadata)

    column = table["positions"].chunk(0)
    xyz = column.values.values.to_numpy(zero_copy_only=True).reshape(-1, 3)
    offsets = column.offsets.to_numpy()
    print(
        f"pyarrow: all positions as one NumPy view without copying: shape {xyz.shape}; "
        f"molecule 0 is rows {offsets[0]} to {offsets[1]}"
    )

    frame = pl.read_parquet(path)
    print(
        "polars:",
        {
            name: str(kind)
            for name, kind in frame.schema.items()
            if name in ("atomic_numbers", "positions", "dipole", "hessian")
        },
    )
    print("polars: file keys", sorted(pl.read_parquet_metadata(path)))
    rewritten = folder / "via_polars.parquet"
    frame.write_parquet(rewritten)
    back = pq.read_table(rewritten)
    print(
        "after a polars rewrite: positions is",
        back.schema.field("positions").type,
        "| unit metadata:",
        back.schema.field("positions").metadata,
        "| file keys:",
        sorted(back.schema.metadata or {}),
    )

    connection = duckdb.connect()
    described = connection.sql(f"DESCRIBE SELECT * FROM '{path}'").fetchall()
    print(
        "duckdb:",
        {
            row[0]: row[1]
            for row in described
            if row[0] in ("atomic_numbers", "positions", "dipole", "hessian")
        },
    )
    keys = connection.sql(
        f"SELECT decode(key) FROM parquet_kv_metadata('{path}')"
    ).fetchall()
    print("duckdb: file keys", sorted(key for (key,) in keys))
    query = (
        f"SELECT id, energy, len(positions), positions[1][3] FROM '{path}' "
        "WHERE multiplicity = 3 ORDER BY energy LIMIT 1"
    )
    print(
        "duckdb: lowest-energy triplet (id, energy, atoms, z of atom 1):",
        connection.sql(query).fetchall()[0],
    )
    rewritten = folder / "via_duckdb.parquet"
    connection.sql(f"COPY (SELECT * FROM '{path}') TO '{rewritten}' (FORMAT parquet)")
    back = pq.read_table(rewritten)
    print(
        "after a duckdb rewrite: positions is",
        back.schema.field("positions").type,
        "| unit metadata:",
        back.schema.field("positions").metadata,
        "| file keys:",
        sorted(back.schema.metadata or {}),
    )

    frame = pd.read_parquet(path)
    cell = frame["positions"].iloc[0]
    print(
        f"pandas: positions column dtype {frame['positions'].dtype}; one cell is a "
        f"{type(cell).__name__} of shape {cell.shape} holding {type(cell[0]).__name__}s"
    )


def measure_hessians(folder):
    heading("Hessian-sized cells (random symmetric numbers, not chemistry)")
    path = folder / "scratch.parquet"
    generator = np.random.default_rng(1)
    atoms = [350, 120, 60, 30, 12, 350, 3, 200]
    matrices = []
    for count in atoms:
        matrix = generator.normal(size=(3 * count, 3 * count))
        matrices.append((matrix + matrix.T) / 2)
    raw = sum(matrix.size for matrix in matrices) * 8
    layouts = {
        "full matrix, row by row": [matrix.ravel() for matrix in matrices],
        "upper triangle only": [
            matrix[np.triu_indices(len(matrix))] for matrix in matrices
        ],
    }
    for name, cells in layouts.items():
        table = pa.table({"hessian": pa.array(cells, pa.list_(pa.float64()))})
        pq.write_table(
            table,
            path,
            compression="zstd",
            use_dictionary=False,
            use_byte_stream_split=True,
        )
        start = time.perf_counter()
        back = pq.read_table(path)
        seconds = time.perf_counter() - start
        print(
            f"{name}: {path.stat().st_size / 1e6:.1f} MB on disk "
            f"({raw / 1e6:.1f} MB as full matrices in memory), read in "
            f"{seconds * 1e3:.0f} ms"
        )
        if name.startswith("full"):
            first = back["hessian"].chunk(0).values.to_numpy(zero_copy_only=True)
            size = 3 * atoms[0]
            exact = np.array_equal(
                first[: size * size].reshape(size, size), matrices[0]
            )
            print(
                f"  a 350-atom Hessian is one {size * size * 8 / 1e6:.1f} MB cell; "
                f"it reads back exactly: {exact}"
            )
    limit = (2**31 - 1) // (1050 * 1050)
    print(f"a list column's 32-bit offsets hold at most {limit:,} such cells per batch")


def read_rust(folder):
    heading("The file rust-check wrote, read from Python")
    path = folder / "from_rust.parquet"
    table = pq.read_table(path)
    print("created by:", pq.ParquetFile(path).metadata.created_by)
    for item in table.schema:
        print(
            f"  {item.name}: {item.type}, nullable={item.nullable}, metadata={item.metadata}"
        )
    print("positions:", table["positions"].to_pylist())
    print(
        "energy:", table["energy"].to_pylist(), "| forces:", table["forces"].to_pylist()
    )
    group = pq.ParquetFile(path).metadata.row_group(0)
    print(
        "encodings:",
        {
            group.column(i).path_in_schema: "+".join(group.column(i).encodings)
            for i in range(group.num_columns)
        },
    )
    print(
        "polars:",
        {name: str(kind) for name, kind in pl.read_parquet(path).schema.items()},
    )
    keys = duckdb.sql(
        f"SELECT decode(key) FROM parquet_kv_metadata('{path}')"
    ).fetchall()
    print("duckdb: file keys", sorted(key for (key,) in keys))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--out", type=Path, required=True, help="folder for the files written"
    )
    parser.add_argument(
        "--read-rust",
        action="store_true",
        help="only check from_rust.parquet in that folder",
    )
    arguments = parser.parse_args()
    arguments.out.mkdir(parents=True, exist_ok=True)
    if arguments.read_rust:
        read_rust(arguments.out)
        return
    rows = load_rows()
    table = build_table(rows)
    path = measure_columns(table, arguments.out)
    measure_null_columns(table, arguments.out)
    measure_layouts(rows, arguments.out)
    measure_float32(rows)
    measure_readers(path, arguments.out)
    measure_hessians(arguments.out)


if __name__ == "__main__":
    main()
