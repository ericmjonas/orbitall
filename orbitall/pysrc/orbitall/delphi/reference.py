"""Set up PySCF, our reference program, with Delphi's own molecule and basis.

Both the script that makes the reference results and the tests use this, so
PySCF always computes with exactly the basis functions Delphi has.
"""


def pyscf_molecule(molecule, basis):
    """Return a PySCF `Mole` for a Delphi molecule and basis."""
    from pyscf import gto

    # PySCF wants one list of shells per element: [angular momentum,
    # [exponent, coefficient], ...]. Every atom of an element has the same
    # shells, so take them from the first one.
    shells_of = {}
    first_atom_of = {}
    for shell in basis.shells():
        symbol = molecule.symbols[shell["atom"]]
        if first_atom_of.setdefault(symbol, shell["atom"]) != shell["atom"]:
            continue
        primitives = [
            list(pair) for pair in zip(shell["exponents"], shell["coefficients"])
        ]
        shells_of.setdefault(symbol, []).append(
            [shell["angular_momentum"], *primitives]
        )

    return gto.M(
        atom=list(zip(molecule.symbols, molecule.coordinates.tolist())),
        unit="Bohr",
        charge=molecule.charge,
        spin=molecule.multiplicity - 1,  # PySCF's spin is 2S; multiplicity is 2S + 1
        basis=shells_of,
        cart=False,
        symmetry=False,
        verbose=0,
    )
