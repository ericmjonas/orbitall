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

__all__ = ["AtomState"]
