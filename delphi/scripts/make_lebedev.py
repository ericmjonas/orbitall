"""Save the Lebedev angular grids Delphi's integration grid uses.

A Lebedev grid is a set of points on the unit sphere, with weights, that
integrates spherical harmonics exactly up to some order. The points come from
PySCF's own table, so Delphi's grid can match PySCF's to the last digit.

Run it from the repo root, in the project's env:

    python delphi/scripts/make_lebedev.py

It writes delphi/data/grid/lebedev.json, which is built into the Rust code.
"""

import json
import sys
from pathlib import Path

import pyscf
import structlog
from pyscf.dft import gen_grid

GRID_DIR = Path(__file__).resolve().parents[1] / "data" / "grid"

# The largest grid Delphi's levels 0 to 4 ask for. The whole table goes up to
# 5810 points, which would be several megabytes of JSON.
LARGEST = 590


def main():
    structlog.configure(logger_factory=structlog.PrintLoggerFactory(file=sys.stderr))
    log = structlog.get_logger()
    grids = {}
    for count in gen_grid.LEBEDEV_NGRID:
        if count > LARGEST:
            continue
        # One row per point: x, y, z and the weight. The weights sum to 1.
        grid = gen_grid.MakeAngularGrid(int(count)).reshape(-1, 4)
        grids[str(int(count))] = grid.tolist()
    data = {
        "description": "Lebedev angular grids: for each number of points, "
        "rows of x, y, z on the unit sphere and a weight. The weights of a "
        "grid sum to 1.",
        "source": f"PySCF {pyscf.__version__}, pyscf.dft.gen_grid.MakeAngularGrid",
        "script": "delphi/scripts/make_lebedev.py",
        "grids": grids,
    }
    GRID_DIR.mkdir(parents=True, exist_ok=True)
    path = GRID_DIR / "lebedev.json"
    path.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    points = sum(len(grid) for grid in grids.values())
    log.info("wrote Lebedev grids", grids=len(grids), points=points, path=str(path))


if __name__ == "__main__":
    main()
