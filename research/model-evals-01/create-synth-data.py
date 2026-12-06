"""Fill the data folder with simulated examples of every kind of file.

    python create-synth-data.py             # writes under data/
    python create-synth-data.py --root /some/folder --seed 1

**Everything this writes is simulated.** Nothing is a real calculation. Every
name starts with `synth`, and every row's `meta` says `"simulated": true`.

The geometries are real small molecules from ASE's G2 set, some moved at
random. The energies and forces come from a toy model, a Morse potential
between every pair of atoms plus a constant for each atom. Each "level of
theory" and "method" is that model with its own parameters, and methods also
get random noise. So the files disagree with each other the way real ones
would, and forces are exactly minus the gradient of the energy before noise.

It writes two datasets:

- `synth_distorted`: molecules, and copies of them with the atoms moved.
  Reactions: each moved copy against the original.
- `synth_dimers`: pairs of molecules, apart and together. Reactions: the
  dimer against its two molecules.

The original molecules are in both datasets, so they share `structure_id`s.
"""

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import pyarrow as pa
from ase.build import molecule
from ase.data import covalent_radii
from orbitall.molsim import AtomState, codec

import datamodel
import kinds

DISTORTED = "synth_distorted"
DIMERS = "synth_dimers"

# Closed-shell molecules from ASE's G2 set. All are neutral singlets.
MOLECULES = ["H2O", "NH3", "CH4", "CH3OH", "C2H6", "HCN", "H2CO", "C2H4"]
PAIRS = [("H2O", "H2O"), ("H2O", "NH3"), ("CH4", "CH4"), ("CH3OH", "H2O")]

# How many moved copies of each molecule, and how far atoms move (Å, one
# standard deviation in each direction).
COPIES = 4
DISPLACEMENT = 0.05
# The gap between the two molecules of a dimer, in Å.
GAP = 3.0


@dataclass(frozen=True)
class ToyModel:
    """A made-up energy model: a Morse potential between every pair of atoms,
    plus a constant for each atom."""

    name: str
    # The depth of each pair's well, in eV.
    depth: float
    # How narrow the well is, in 1/Å.
    stiffness: float
    # Each atom adds this times its atomic number squared, in eV. It differs
    # between models, as the zero of energy does between real methods.
    atom_energy: float
    # Random noise added to predictions, one standard deviation.
    energy_noise: float = 0.0  # eV
    forces_noise: float = 0.0  # eV/Å
    # Which properties a method gives.
    gives_forces: bool = True
    # The fraction of structures it fails on.
    failures: float = 0.0

    def compute(self, state):
        """The energy (eV) and forces (eV/Å) of a state, without noise."""
        numbers = np.asarray(state.atomicnos)
        positions = np.asarray(state.positions)
        energy = self.atom_energy * float(np.sum(numbers.astype(float) ** 2))
        forces = np.zeros_like(positions)
        for i in range(len(numbers)):
            for j in range(i):
                apart = positions[i] - positions[j]
                distance = np.linalg.norm(apart)
                # ASE's covalent radii are in Å.
                rest = covalent_radii[numbers[i]] + covalent_radii[numbers[j]]
                decay = np.exp(-self.stiffness * (distance - rest))
                energy += self.depth * (decay**2 - 2 * decay)
                slope = self.depth * self.stiffness * (-2 * decay**2 + 2 * decay)
                push = -slope * apart / distance
                forces[i] += push
                forces[j] -= push
        return energy, forces


# The levels of theory that benchmark files are written at.
LEVELS = [
    ToyModel("synth-exact", depth=4.0, stiffness=1.9, atom_energy=-10.0),
    ToyModel("synth-approx", depth=3.8, stiffness=1.95, atom_energy=-9.7),
]
REFERENCE = LEVELS[0]

# The methods that prediction files are written for.
METHODS = [
    ToyModel(
        "synth-method-a",
        depth=4.1,
        stiffness=1.9,
        # The same zero of energy as synth-exact, as if it were fitted to it,
        # so its absolute energies can be set against that level's.
        atom_energy=-10.0,
        energy_noise=0.002,
        forces_noise=0.01,
    ),
    # Gives no forces, and fails on some structures.
    ToyModel(
        "synth-method-b",
        depth=3.6,
        stiffness=2.0,
        atom_energy=-9.1,
        energy_noise=0.01,
        gives_forces=False,
        failures=0.15,
    ),
]


@dataclass(frozen=True)
class Structure:
    name: str
    dataset: str
    state: AtomState


@dataclass(frozen=True)
class Reaction:
    name: str
    dataset: str
    # (structure, coefficient)
    terms: tuple


def state_of(numbers, positions):
    return AtomState(atomicnos=numbers, positions=positions, charge=0, multiplicity=1)


def build(rng):
    """Every structure and reaction, of both datasets."""
    atoms = {name: molecule(name) for name in MOLECULES}
    originals = {
        name: state_of(a.get_atomic_numbers(), a.get_positions())
        for name, a in atoms.items()
    }
    structures, reactions = [], []

    for name, original in originals.items():
        first = Structure(name, DISTORTED, original)
        structures.append(first)
        for copy in range(1, COPIES + 1):
            moved = original.positions + rng.normal(
                0.0, DISPLACEMENT, original.positions.shape
            )
            other = Structure(
                f"{name}_moved{copy}", DISTORTED, state_of(original.atomicnos, moved)
            )
            structures.append(other)
            reactions.append(
                Reaction(
                    f"{other.name}_vs_{name}", DISTORTED, ((other, 1), (first, -1))
                )
            )

    alone = {}
    for left, right in PAIRS:
        for name in (left, right):
            if name not in alone:
                alone[name] = Structure(name, DIMERS, originals[name])
                structures.append(alone[name])
        a, b = originals[left], originals[right]
        # Put the second molecule beside the first, along x.
        shift = a.positions[:, 0].max() - b.positions[:, 0].min() + GAP
        together = Structure(
            f"{left}_{right}",
            DIMERS,
            state_of(
                np.concatenate([a.atomicnos, b.atomicnos]),
                np.concatenate([a.positions, b.positions + [shift, 0.0, 0.0]]),
            ),
        )
        structures.append(together)
        reactions.append(
            Reaction(
                f"{together.name}_binding",
                DIMERS,
                ((together, 1), (alone[left], -1), (alone[right], -1)),
            )
        )
    return structures, reactions


def meta(**extra):
    return json.dumps({"simulated": True, "generator": Path(__file__).name, **extra})


def write_dataset(structures, dataset, root):
    rows = [s for s in structures if s.dataset == dataset]
    table = codec.table(
        datamodel.dataset,
        {
            "structure_id": [datamodel.structure_id(s.state) for s in rows],
            "name": [s.name for s in rows],
            "dataset": [dataset] * len(rows),
            **codec.to_arrow(s.state for s in rows),
            "meta": [meta()] * len(rows),
        },
    )
    return datamodel.write(table, datamodel.dataset_path(dataset, root))


def write_relative_energy(reactions, dataset, level, root):
    rows = [r for r in reactions if r.dataset == dataset]
    terms = [
        [
            {"structure_id": datamodel.structure_id(s.state), "coefficient": c}
            for s, c in r.terms
        ]
        for r in rows
    ]
    references = [sum(c * level.compute(s.state)[0] for s, c in r.terms) for r in rows]
    table = codec.table(
        kinds.relative_energy.benchmark,
        {
            "name": [r.name for r in rows],
            "dataset": [dataset] * len(rows),
            "tag": [level.name] * len(rows),
            "terms": pa.array(
                terms, type=kinds.relative_energy.benchmark.field("terms").type
            ),
            "reference_energy": references,
            "meta": [meta(model=asdict(level))] * len(rows),
        },
    )
    path = datamodel.benchmark_path("relative_energy", dataset, level.name, root=root)
    return datamodel.write(table, path)


def write_absolute_energy(structures, dataset, level, root):
    rows = [s for s in structures if s.dataset == dataset]
    table = codec.table(
        kinds.absolute_energy.benchmark,
        {
            "structure_id": [datamodel.structure_id(s.state) for s in rows],
            "dataset": [dataset] * len(rows),
            "tag": [level.name] * len(rows),
            "energy": [level.compute(s.state)[0] for s in rows],
            "meta": [meta(model=asdict(level))] * len(rows),
        },
    )
    path = datamodel.benchmark_path("absolute_energy", dataset, level.name, root=root)
    return datamodel.write(table, path)


def write_forces(structures, dataset, level, root):
    rows = [s for s in structures if s.dataset == dataset]
    table = codec.table(
        kinds.forces.benchmark,
        {
            "structure_id": [datamodel.structure_id(s.state) for s in rows],
            "dataset": [dataset] * len(rows),
            "tag": [level.name] * len(rows),
            "forces": codec.vectors(level.compute(s.state)[1] for s in rows),
            "meta": [meta(model=asdict(level))] * len(rows),
        },
    )
    path = datamodel.benchmark_path("forces", dataset, level.name, root=root)
    return datamodel.write(table, path)


def write_prediction(structures, dataset, method, rng, root):
    rows = [s for s in structures if s.dataset == dataset]
    energies, forces = [], []
    for s in rows:
        energy, force = method.compute(s.state)
        failed = rng.random() < method.failures
        energies.append(
            None if failed else energy + rng.normal(0.0, method.energy_noise)
        )
        forces.append(
            None
            if failed or not method.gives_forces
            else force + rng.normal(0.0, method.forces_noise, force.shape)
        )
    table = codec.table(
        datamodel.prediction,
        {
            "structure_id": [datamodel.structure_id(s.state) for s in rows],
            "dataset": [dataset] * len(rows),
            "method": [method.name] * len(rows),
            "tag": [datamodel.DEFAULT_TAG] * len(rows),
            **codec.to_arrow(s.state for s in rows),
            "meta": [meta(model=asdict(method))] * len(rows),
            "energy": energies,
            "forces": codec.vectors(forces),
        },
    )
    return datamodel.write(
        table, datamodel.prediction_path(method.name, dataset, root=root)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=datamodel.DATA_ROOT)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    structures, reactions = build(np.random.default_rng(args.seed))
    written = []
    for dataset in (DISTORTED, DIMERS):
        written.append(write_dataset(structures, dataset, args.root))
        for level in LEVELS:
            written.append(write_relative_energy(reactions, dataset, level, args.root))
        written.append(write_absolute_energy(structures, dataset, REFERENCE, args.root))
    written.append(write_forces(structures, DISTORTED, REFERENCE, args.root))
    for number, method in enumerate(METHODS, start=1):
        # Each method has its own stream of noise, whatever the others do.
        rng = np.random.default_rng([args.seed, number])
        for dataset in (DISTORTED, DIMERS):
            written.append(
                write_prediction(structures, dataset, method, rng, args.root)
            )

    print(f"Wrote {len(written)} simulated files under {args.root}:")
    for path in written:
        print(f"  {path.relative_to(args.root)}")


if __name__ == "__main__":
    main()
