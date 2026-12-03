"""Write, run and parse ORCA jobs that try to reproduce OMol25 calculations.

The reference rows come from fetch_reference.py. Each named variant below is
one guess at the ORCA input; `python omol_orca.py run <variant> <row> ...` runs
it in runs/<variant>/<row>/ and `python omol_orca.py compare <variant>` prints
how far the results are from the dataset's. Each run's folder keeps its input,
ORCA's output (gzipped) and its result files; `python omol_orca.py pack` tidies
any runs that an interrupted batch left unpacked. The gzipped outputs are too
big for Git and are stored elsewhere; `python omol_orca.py checksums` lists
them with their SHA-256 in runs/logs.sha256, which is committed.

Linux only as set up here: ORCA_DIR is a Linux x86-64 build. On macOS, point
ORCA_DIR at a macOS build of the same ORCA version.
"""

import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORCA_DIR = Path(
    os.environ.get(
        "ORCA_DIR", "/opt/software/orca_6_1_1_linux_x86-64_shared_openmpi418_avx2"
    )
)
# The env that holds OpenMPI 4.1, which the parallel ORCA binaries need.
MPI_ENV = Path(os.environ.get("ORCA_MPI_PREFIX", "/opt/conda/envs/orca-mpi"))
BASIS_FILE = HERE / "data/fairchem-def2-tzvpd.bas"

# ASE's units (CODATA 2014), which fairchem used to convert ORCA's output.
HARTREE = 27.211386024367243
BOHR = 0.5291772105638411

SYMBOLS = (
    "X H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu "
    "Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba "
    "La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi "
    "Po At Rn"
).split()

# Electrons in each element's def2 ECP, as in fairchem's calc.py.
ECP_SIZE = {
    **{z: 28 for z in range(37, 55)},
    **{z: 46 for z in range(55, 58)},
    **{z: 28 for z in range(58, 72)},
    **{z: 60 for z in range(72, 87)},
}

# fairchem's calc.py as first released (May 2025).
SIMPLE_2025_05 = (
    "wB97M-V def2-TZVPD EnGrad RIJCOSX def2/J NoUseSym DIIS NOSOSCF NormalConv "
    "DEFGRID3 ALLPOP"
)
BLOCKS_2025_05 = [
    "%scf Convergence Tight maxiter 300 end",
    "%elprop Dipole true Quadrupole true end",
    "%output Print[P_ReducedOrbPopMO_L] 1 Print[P_ReducedOrbPopMO_M] 1 "
    "Print[P_BondOrder_L] 1 Print[P_BondOrder_M] 1 end",
]
# What calc.py added in August 2025.
PRINT_2025_08 = "%output Print[P_Fockian] 1 Print[P_OrbEn] 2 end"
BASIS_2025_08 = '%basis GTOName "def2-tzvpd.bas" end'
THRESH_2025_08 = "%scf THRESH 1e-12 TCUT 1e-13 end"

# Each variant: the simple-input line and the blocks. NBO needs the separate
# NBO7 program, which we don't have, so every variant leaves it out.
VARIANTS = {
    # calc.py of May 2025: ORCA's own def2-TZVPD and default thresholds.
    "v2025-05": (SIMPLE_2025_05, BLOCKS_2025_05),
    # calc.py now: fairchem's basis file, and Thresh and TCut set.
    "current": (
        SIMPLE_2025_05,
        [*BLOCKS_2025_05, PRINT_2025_08, BASIS_2025_08, THRESH_2025_08],
    ),
    # The two August 2025 additions, one at a time.
    "basis-only": (SIMPLE_2025_05, [*BLOCKS_2025_05, BASIS_2025_08]),
    "thresh-only": (SIMPLE_2025_05, [*BLOCKS_2025_05, THRESH_2025_08]),
    # Sensitivity checks: the thresholds as in "thresh-only", with one setting
    # changed to something other than what we think OMol25 used.
    "defgrid2": (
        SIMPLE_2025_05.replace("DEFGRID3", "DEFGRID2"),
        [*BLOCKS_2025_05, THRESH_2025_08],
    ),
    "verytight": (
        SIMPLE_2025_05,
        [b.replace("Tight", "VeryTight") for b in BLOCKS_2025_05] + [THRESH_2025_08],
    ),
    "normalscf": (
        SIMPLE_2025_05,
        [b.replace("Convergence Tight ", "") for b in BLOCKS_2025_05]
        + [THRESH_2025_08],
    ),
    # For singlets the dataset ran unrestricted: without the rotated guess, and
    # restricted. write_input handles these two by name.
    "uks-norotate": (SIMPLE_2025_05, [*BLOCKS_2025_05, THRESH_2025_08]),
    "rks": (SIMPLE_2025_05, [*BLOCKS_2025_05, THRESH_2025_08]),
    "def2-tzvpp": (
        SIMPLE_2025_05.replace("def2-TZVPD", "def2-TZVPP"),
        [*BLOCKS_2025_05, THRESH_2025_08],
    ),
}


def load_rows():
    rows = json.loads((HERE / "data/reference_rows.json").read_text())
    return {row["names"][0].removeprefix("OMol25_validation_"): row for row in rows}


def symmetry_break_block(numbers, charge):
    """fairchem's get_symm_break_block: mix 20 degrees of LUMO into the beta HOMO."""
    electrons = sum(numbers) - charge - sum(ECP_SIZE.get(z, 0) for z in numbers)
    lumo = electrons // 2
    return f"%scf rotate {{{lumo - 1}, {lumo}, 20, 1, 1}} end end"


# What we keep of each run. Git has all of it except the log, which is stored
# elsewhere. Everything else in a run's folder is scratch.
LOG = "orca.out.gz"
DONE = "ORCA TERMINATED NORMALLY"


def read_log(folder):
    """Return ORCA's output for a run: orca.out.gz, or orca.out if not packed yet."""
    if (folder / LOG).exists():
        return gzip.decompress((folder / LOG).read_bytes()).decode(errors="replace")
    if (folder / "orca.out").exists():
        return (folder / "orca.out").read_text(errors="replace")
    return ""


def pack(folder):
    """Compress a finished run's orca.out, and delete its scratch files."""
    out = folder / "orca.out"
    if not out.exists() or DONE not in out.read_text(errors="replace"):
        return
    # mtime=0 gives the same bytes each time, so the checksum only changes if
    # the output does.
    (folder / LOG).write_bytes(gzip.compress(out.read_bytes(), 9, mtime=0))
    keep = {LOG, "orca.inp", "orca.engrad", "orca.property.txt", "orca_stderr"}
    for path in folder.iterdir():
        if path.name not in keep:
            shutil.rmtree(path) if path.is_dir() else path.unlink()


def checksums():
    """List every run's log with its SHA-256, in the format `shasum -c` reads."""
    runs = HERE / "runs"
    lines = [
        f"{hashlib.sha256(log.read_bytes()).hexdigest()}  {log.relative_to(runs).as_posix()}\n"
        for log in sorted(runs.glob(f"*/*/{LOG}"))
    ]
    (runs / "logs.sha256").write_text("".join(lines))
    print(f"{len(lines)} logs listed in {runs / 'logs.sha256'}")


def write_input(row, variant, folder, nprocs, maxcore):
    simple, blocks = VARIANTS[variant]
    blocks = list(blocks)
    meta = row["property_metadata"]
    charge, mult = meta["charge"], meta["spin"]
    numbers = row["atomic_numbers"]
    # The dataset records whether a singlet was run unrestricted, which fairchem
    # did for metal complexes and reactive systems, with a symmetry-broken guess.
    if mult == 1 and meta["unrestricted"] and variant != "rks":
        simple += " UKS"
        if variant != "uks-norotate":
            blocks.append(symmetry_break_block(numbers, charge))
    simple += " NONBO NONPA"
    lines = [f"! {simple}", f"%pal nprocs {nprocs} end", f"%maxcore {maxcore}"]
    lines += blocks
    lines.append(f"*xyz {charge} {mult}")
    for z, (x, y, w) in zip(numbers, row["positions"]):
        lines.append(f"{SYMBOLS[z]} {x!r} {y!r} {w!r}")
    lines.append("*")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "orca.inp").write_text("\n".join(lines) + "\n")
    if any("GTOName" in block for block in blocks):
        shutil.copy(BASIS_FILE, folder / "def2-tzvpd.bas")


def run(name, row, variant, nprocs, maxcore, redo=False):
    folder = HERE / "runs" / variant / name
    out = folder / "orca.out"
    pack(folder)
    if DONE in read_log(folder) and not redo:
        return name, "cached"
    if folder.exists():
        shutil.rmtree(folder)
    write_input(row, variant, folder, nprocs, maxcore)
    env = dict(os.environ)
    env["PATH"] = f"{MPI_ENV / 'bin'}:{ORCA_DIR}:{env['PATH']}"
    env["LD_LIBRARY_PATH"] = f"{ORCA_DIR}:{ORCA_DIR / 'lib'}:{MPI_ENV / 'lib'}"
    env["OMPI_MCA_btl_vader_single_copy_mechanism"] = "none"
    env["OMPI_MCA_rmaps_base_oversubscribe"] = "1"
    env["OMPI_MCA_hwloc_base_binding_policy"] = "none"
    env["OMPI_MCA_plm_rsh_agent"] = ""  # no ssh in the container; run locally
    # Docker's /dev/shm is small, so concurrent jobs run out of shared memory
    # there. Give each job its own folder on disk instead.
    shared = folder / "mpi-tmp"
    shared.mkdir()
    env["TMPDIR"] = str(shared)
    env["OMPI_MCA_orte_tmpdir_base"] = str(shared)
    env["OMPI_MCA_btl_vader_backing_directory"] = str(shared)
    env["OMPI_MCA_shmem_mmap_backing_file_base_dir"] = str(shared)
    env["OMPI_MCA_osc_sm_backing_directory"] = str(shared)
    env["OMPI_MCA_shmem"] = "mmap"
    with open(out, "w") as log, open(folder / "orca_stderr", "w") as err:
        subprocess.run(
            [str(ORCA_DIR / "orca"), "orca.inp"],
            cwd=folder,
            env=env,
            stdout=log,
            stderr=err,
        )
    ok = DONE in out.read_text(errors="replace")
    shutil.rmtree(shared, ignore_errors=True)
    pack(folder)
    return name, "ok" if ok else "FAILED"


def parse(folder):
    text = read_log(folder)

    def last(pattern, cast=float):
        found = re.findall(pattern, text)
        return cast(found[-1]) if found else None

    result = {
        "version": last(r"Program Version (\S+)", str),
        "energy_hartree": last(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)"),
        "nl_hartree": last(r"NL\s+Energy,? E\(.*?\)\s+[:.]+\s+(-?\d+\.\d+)"),
        "n_alpha": last(r"N\(Alpha\)\s+:\s+(\d+\.\d+)"),
        "n_beta": last(r"N\(Beta\)\s+:\s+(\d+\.\d+)"),
        "n_total": last(r"N\(Total\)\s+:\s+(\d+\.\d+)"),
        "s_squared": last(r"Expectation value of <S\*\*2>\s+:\s+(-?\d+\.\d+)"),
        "n_basis": last(r"Number of basis functions\s+\.+\s+(\d+)", int),
        "n_scf_steps": last(r"SCF CONVERGED AFTER\s+(\d+) CYCLES", int),
    }
    engrad = (folder / "orca.engrad").read_text().split("\n")
    count = int(engrad[3])
    start = engrad.index("# The current gradient in Eh/bohr") + 2
    gradient = [float(value) for value in engrad[start : start + 3 * count]]
    result["forces"] = [
        [-g * HARTREE / BOHR for g in gradient[i : i + 3]]
        for i in range(0, 3 * count, 3)
    ]
    return result


def compare(variant, names, rows):
    print(
        f"{'system':16}{'formula':14}{'q':>3}{'m':>2} {'dE (meV)':>10}"
        f"{'max dF (meV/A)':>15}{'dE_NL (meV)':>12}{'dN_el':>10}"
        f"{'S2 ours/ref':>18}{'SCF ours/ref':>13}{'nbf ours/ref':>13}"
    )
    summary = {}
    for name in names:
        folder = HERE / "runs" / variant / name
        if not (folder / "orca.engrad").exists():
            print(f"{name:16} no result")
            continue
        row, ours = rows[name], parse(folder)
        meta = row["property_metadata"]
        d_energy = (ours["energy_hartree"] * HARTREE - row["energy"]) * 1000
        d_force = 1000 * max(
            abs(a - b)
            for mine, theirs in zip(ours["forces"], row["atomic_forces"])
            for a, b in zip(mine, theirs)
        )
        d_nl = (ours["nl_hartree"] * HARTREE - meta["nl_energy"]) * 1000
        d_electrons = ours["n_total"] - meta["integrated_densities"][-1]
        s2 = ours["s_squared"] or 0.0
        print(
            f"{name:16}{row['chemical_formula_hill']:14}{meta['charge']:>3}"
            f"{meta['spin']:>2} {d_energy:>10.4f}{d_force:>15.4f}{d_nl:>12.5f}"
            f"{d_electrons:>10.1e}{s2:>9.4f}/{meta['s_squared']:<8.4f}"
            f"{ours['n_scf_steps']:>6}/{meta['n_scf_steps']:<6}"
            f"{ours['n_basis']:>6}/{meta['n_basis']:<6}"
        )
        summary[name] = {
            "formula": row["chemical_formula_hill"],
            "charge": meta["charge"],
            "spin": meta["spin"],
            "unrestricted": meta["unrestricted"],
            "source": meta["source"],
            "d_energy_mev": d_energy,
            "max_d_force_mev_per_a": d_force,
            "d_nl_mev": d_nl,
            "d_electrons": d_electrons,
            "s_squared": [s2, meta["s_squared"]],
            "n_scf_steps": [ours["n_scf_steps"], meta["n_scf_steps"]],
            "n_basis": [ours["n_basis"], meta["n_basis"]],
            "orca_version": ours["version"],
        }
    return summary


def main():
    if sys.argv[1:] == ["pack"]:  # tidy every finished run
        for folder in sorted((HERE / "runs").glob("*/*")):
            pack(folder)
        return
    if sys.argv[1:] == ["checksums"]:
        checksums()
        return
    command, variant, *names = sys.argv[1:]
    rows = load_rows()
    if command == "run":
        nprocs = int(os.environ.get("NPROCS", "4"))
        jobs = int(os.environ.get("JOBS", "6"))
        maxcore = int(os.environ.get("MAXCORE", "1000"))
        with ThreadPoolExecutor(jobs) as pool:
            for name, state in pool.map(
                lambda n: run(n, rows[n], variant, nprocs, maxcore), names
            ):
                print(name, state, flush=True)
    # Always compare and save everything that has been run for this variant.
    names = sorted(p.name for p in (HERE / "runs" / variant).iterdir())
    summary = compare(variant, names, rows)
    results = HERE / "results"
    results.mkdir(exist_ok=True)
    (results / f"{variant}.json").write_text(json.dumps(summary, indent=1) + "\n")


if __name__ == "__main__":
    main()
