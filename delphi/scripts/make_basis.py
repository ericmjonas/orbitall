"""Save a basis set from the Basis Set Exchange to delphi/data/basis/ as JSON.

The file is in the Basis Set Exchange's own JSON format, unchanged, for hydrogen
to krypton. Heavier elements need effective core potentials, which Delphi
doesn't have. Delphi's Rust code reads this file when it's built.

Run it from anywhere, in the project's env:

    python delphi/scripts/make_basis.py def2-svp
"""

import json
import sys
from pathlib import Path

import basis_set_exchange
import click
import structlog

BASIS_DIR = Path(__file__).resolve().parent.parent / "data" / "basis"
HEAVIEST_ELEMENT = 36  # krypton


@click.command()
@click.argument("name")
def main(name):
    """Save the basis set NAME, such as def2-svp."""
    structlog.configure(logger_factory=structlog.PrintLoggerFactory(file=sys.stderr))
    log = structlog.get_logger()
    elements = list(range(1, HEAVIEST_ELEMENT + 1))
    basis = basis_set_exchange.get_basis(name, elements=elements, fmt=None)
    for number, element in basis["elements"].items():
        if "ecp_potentials" in element:
            raise click.ClickException(
                f"element {number} has an effective core potential"
            )
    basis["extras"] = {
        "made_by": "delphi/scripts/make_basis.py",
        "basis_set_exchange_version": basis_set_exchange.__version__,
    }
    BASIS_DIR.mkdir(parents=True, exist_ok=True)
    path = BASIS_DIR / f"{name.lower()}.json"
    path.write_text(json.dumps(basis, indent=1) + "\n")
    log.info(
        "wrote basis",
        name=basis["name"],
        elements=len(basis["elements"]),
        path=str(path),
    )


if __name__ == "__main__":
    main()
