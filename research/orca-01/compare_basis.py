"""Compare fairchem's def2-tzvpd.bas with the def2-TZVPD built into our ORCA.

Runs ORCA once (no SCF) on elements 1 to 83 with the basis printed, then
compares every shell's exponents and contraction ratios. ORCA normalizes the
printed coefficients, so only their ratios within a shell can be compared.
"""

import os
import subprocess
import tempfile
from pathlib import Path

from omol_orca import BASIS_FILE, ECP_SIZE, ORCA_DIR, SYMBOLS


def read_shells(lines, starts_element):
    """Return [(element label, [(shell type, [(exponent, coefficient)])])]."""
    elements, i = [], 0
    while i < len(lines):
        words = lines[i].split()
        if starts_element(words):
            elements.append((words[-1], []))
        elif (
            elements
            and len(words) == 2
            and words[0] in "SPDFGHI"
            and words[1].isdigit()
        ):
            count = int(words[1])
            primitives = [
                tuple(float(value) for value in lines[i + j].split()[1:3])
                for j in range(1, count + 1)
            ]
            elements[-1][1].append((words[0], primitives))
            i += count
        i += 1
    return elements


def orca_basis_print():
    electrons = sum(z - ECP_SIZE.get(z, 0) for z in range(1, 84))
    lines = [
        "! HF def2-TZVPD def2/J NoIter",
        "%output Print[P_Basis] 2 end",
        f"*xyz {electrons % 2} 1",
        *(f"{SYMBOLS[z]} {8.0 * z} 0 0" for z in range(1, 84)),
        "*",
    ]
    env = dict(os.environ, LD_LIBRARY_PATH=f"{ORCA_DIR}:{ORCA_DIR / 'lib'}")
    with tempfile.TemporaryDirectory() as folder:
        Path(folder, "all.inp").write_text("\n".join(lines) + "\n")
        # The basis is printed at the start; the run is stopped after that.
        try:
            done = subprocess.run(
                [str(ORCA_DIR / "orca"), "all.inp"],
                cwd=folder,
                env=env,
                capture_output=True,
                text=True,
                timeout=120,
            )
            return done.stdout.split("\n")
        except subprocess.TimeoutExpired as stopped:
            return stopped.stdout.decode().split("\n")


def main():
    fair = BASIS_FILE.read_text().split("\n")
    fair = fair[: next(i for i, line in enumerate(fair) if "ECP BASIS SET" in line)]
    printed = orca_basis_print()
    start = printed.index("BASIS SET IN INPUT FORMAT")
    stop = printed.index("AUXILIARY/J BASIS SET IN INPUT FORMAT")
    # fairchem's file lists elements by full name, in order of atomic number.
    ours = read_shells(
        fair,
        lambda w: len(w) == 1 and w[0].isalpha() and w[0].isupper() and len(w[0]) > 2,
    )
    orca = dict(read_shells(printed[start:stop], lambda w: w[:1] == ["NewGTO"]))
    same = 0
    for z, (name, shells) in enumerate(ours, start=1):
        symbol = SYMBOLS[z]
        if symbol not in orca:
            continue
        other = orca[symbol]
        if [(kind, len(p)) for kind, p in shells] != [
            (kind, len(p)) for kind, p in other
        ]:
            print(f"{symbol}: the shells differ")
            continue
        worst = 0.0
        for (kind, p), (kind2, q) in zip(shells, other):
            for (e1, c1), (e2, c2) in zip(p, q):
                ratio1, ratio2 = c1 / p[0][1], c2 / q[0][1]
                worst = max(
                    worst, abs(e1 - e2) / e1, abs(ratio1 - ratio2) / abs(ratio1)
                )
        if worst > 1e-6:
            print(f"{symbol}: max relative difference {worst:.1e}")
        else:
            same += 1
    print(f"{same} of {len(orca)} elements have the same orbital basis")


if __name__ == "__main__":
    main()
