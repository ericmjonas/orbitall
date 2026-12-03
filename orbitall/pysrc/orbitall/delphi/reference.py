"""Set up PySCF, our reference program, with Delphi's own molecule and basis.

Both the script that makes the reference results and the tests use this, so
PySCF always computes with exactly the basis functions Delphi has.
"""

# What PySCF calls each of Delphi's functionals. The names are spelled out in
# full because the short ones don't all mean the same: PySCF's "lda" is
# exchange only.
PYSCF_FUNCTIONALS = {"lda": "lda,vwn", "pbe": "pbe,pbe", "b3lyp": "b3lyp"}


def pyscf_calculation(mol, method, grid_level=3):
    """Return PySCF's calculation object for one of Delphi's methods, set up
    to do what Delphi does. It hasn't been run."""
    from pyscf import dft, scf

    if method == "hf":
        return scf.RHF(mol)
    calculation = dft.RKS(mol, xc=PYSCF_FUNCTIONALS[method])
    calculation.grids.level = grid_level
    # Never drop grid points where the density is small. This is PySCF's
    # default; we set it so the reference can't change if the default does.
    calculation.small_rho_cutoff = 0
    return calculation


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
