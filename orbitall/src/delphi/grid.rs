//! The integration grid for density functionals.
//!
//! An integral over space becomes a sum over points, each with a weight. The
//! grid is PySCF's default one, rebuilt here step by step so that Delphi's
//! energies can match PySCF's:
//!
//! - Around each atom there are spherical shells of points. The shells' radii
//!   are Treutler and Ahlrichs's (J. Chem. Phys. 102, 346, 1995, their "M4"
//!   mapping), and the points on each shell are Lebedev's.
//! - Shells near the nucleus and far from it get fewer points, by NWChem's
//!   rule.
//! - Where atoms' spheres overlap, Becke's scheme (J. Chem. Phys. 88, 2547,
//!   1988) shares each point's weight between the atoms, with the atoms'
//!   sizes taken from the Bragg radii by Treutler and Ahlrichs's rule.
//!
//! The order of the points is our own. PySCF sorts its points and pads them
//! with points of weight zero, neither of which changes a sum.

use std::collections::BTreeMap;
use std::collections::btree_map::Entry;
use std::f64::consts::PI;
use std::sync::OnceLock;

use ndarray::{Array1, Array2};
use serde::Deserialize;

use super::error::{Error, Result};
use super::molecule::Molecule;

const LEBEDEV: &str = include_str!("../../../delphi/data/grid/lebedev.json");

/// The grid level used when none is given. It is PySCF's default too.
pub const DEFAULT_LEVEL: u32 = 3;

/// The highest level the built-in Lebedev table has points for.
pub const HIGHEST_LEVEL: u32 = 4;

/// The heaviest element the tables below cover: krypton, as for the basis.
const HEAVIEST_ELEMENT: u32 = 36;

/// PySCF's Ångström per bohr. It is an older value than the one we read XYZ
/// files with, and is used here only so the radii below come out as PySCF's.
const PYSCF_ANGSTROM_PER_BOHR: f64 = 0.529_177_210_92;

/// Bragg and Slater's atomic radii in Ångström (J. Chem. Phys. 41, 3199,
/// 1964), as PySCF tabulates them, for hydrogen to krypton.
#[rustfmt::skip]
const BRAGG_RADII: [f64; 36] = [
    0.35,                                                       1.40,
    1.45, 1.05, 0.85, 0.70, 0.65, 0.60, 0.50, 1.50,
    1.80, 1.50, 1.25, 1.10, 1.00, 1.00, 1.00, 1.80,
    2.20, 1.80,
    1.60, 1.40, 1.35, 1.40, 1.40, 1.40, 1.35, 1.35, 1.35, 1.35,
                1.30, 1.25, 1.15, 1.15, 1.15, 1.90,
];

/// Treutler and Ahlrichs's scale for each element's radial shells, as PySCF
/// tabulates it, for hydrogen to krypton.
#[rustfmt::skip]
const RADIAL_SCALE: [f64; 36] = [
    0.8,                                              0.9,
    1.8, 1.4, 1.3, 1.1, 0.9, 0.9, 0.9, 0.9,
    1.4, 1.3, 1.3, 1.2, 1.1, 1.0, 1.0, 1.0,
    1.5, 1.4,
    1.3, 1.2, 1.2, 1.2, 1.2, 1.2, 1.2, 1.1, 1.1, 1.1,
              1.1, 1.0, 0.9, 0.9, 0.9, 0.9,
];

/// How many radial shells an atom gets: one row per level, one column per row
/// of the periodic table (the first four).
const RADIAL_SHELLS: [[usize; 4]; 5] = [
    [10, 15, 20, 30],
    [30, 40, 50, 60],
    [40, 60, 65, 75],
    [50, 75, 80, 90],
    [60, 90, 95, 105],
];

/// The most Lebedev points a shell of an atom gets, laid out like
/// `RADIAL_SHELLS`.
const ANGULAR_POINTS: [[usize; 4]; 5] = [
    [50, 86, 110, 110],
    [110, 194, 194, 194],
    [194, 302, 302, 302],
    [302, 302, 434, 434],
    [434, 590, 590, 590],
];

/// The sizes of Lebedev grids that pruning chooses between, smallest first.
const PRUNING_SIZES: [usize; 14] = [
    38, 50, 74, 86, 110, 146, 170, 194, 230, 266, 302, 350, 434, 590,
];

/// Points in space and their weights. The integral of a function is the sum
/// of weight times value over the points.
#[derive(Debug, Clone)]
pub struct Grid {
    /// Positions in bohr, one row per point.
    pub points: Array2<f64>,
    pub weights: Array1<f64>,
    /// The level it was built at.
    pub level: u32,
}

#[derive(Deserialize)]
struct LebedevFile {
    grids: BTreeMap<String, Vec<[f64; 4]>>,
}

/// The built-in Lebedev grids, by number of points. Each point is x, y, z on
/// the unit sphere and a weight; a grid's weights sum to 1.
fn lebedev_grids() -> &'static BTreeMap<usize, Vec<[f64; 4]>> {
    static GRIDS: OnceLock<BTreeMap<usize, Vec<[f64; 4]>>> = OnceLock::new();
    GRIDS.get_or_init(|| {
        let file: LebedevFile =
            serde_json::from_str(LEBEDEV).expect("the built-in Lebedev table is valid JSON");
        file.grids
            .into_iter()
            .map(|(count, points)| {
                let count = count
                    .parse()
                    .expect("the Lebedev table is keyed by point counts");
                (count, points)
            })
            .collect()
    })
}

/// The Lebedev grid with `count` points: rows of x, y, z and a weight.
pub fn lebedev(count: usize) -> Result<&'static [[f64; 4]]> {
    lebedev_grids()
        .get(&count)
        .map(|points| points.as_slice())
        .ok_or_else(|| {
            Error::Input(format!(
                "there is no built-in Lebedev grid of {count} points"
            ))
        })
}

/// Which row of the periodic table an element is in, counting from 0.
fn period(atomic_number: u32) -> usize {
    [2, 10, 18, 36]
        .iter()
        .filter(|&&last| atomic_number > last)
        .count()
}

/// An element's Bragg radius in bohr.
fn bragg_radius(atomic_number: u32) -> f64 {
    BRAGG_RADII[atomic_number as usize - 1] / PYSCF_ANGSTROM_PER_BOHR
}

/// The radii of an atom's shells and the width of space each stands for, by
/// Treutler and Ahlrichs's M4 mapping of evenly spaced angles onto radii.
fn radial_shells(count: usize, atomic_number: u32) -> Vec<(f64, f64)> {
    let scale = RADIAL_SCALE[atomic_number as usize - 1] / 2f64.ln();
    let step = PI / (count as f64 + 1.0);
    (1..=count)
        .map(|index| {
            let angle = index as f64 * step;
            let x = angle.cos();
            let stretch = scale * (1.0 + x).powf(0.6);
            let log = ((1.0 - x) / 2.0).ln();
            let radius = -stretch * log;
            let width = step * angle.sin() * stretch * (-0.6 / (1.0 + x) * log + 1.0 / (1.0 - x));
            (radius, width)
        })
        .collect()
}

/// How many Lebedev points the shell at `radius` gets, by NWChem's pruning
/// rule: fewer close to the nucleus and far from it, where the density is
/// nearly round.
fn pruned_points(atomic_number: u32, radius: f64, most: usize) -> usize {
    // Where the regions' boundaries are, as fractions of the Bragg radius.
    let boundaries: [f64; 4] = match atomic_number {
        ..=2 => [0.25, 0.5, 1.0, 4.5],
        3..=10 => [0.1667, 0.5, 0.9, 3.5],
        _ => [0.1, 0.4, 0.8, 2.5],
    };
    let region = boundaries
        .iter()
        .filter(|&&boundary| radius / bragg_radius(atomic_number) > boundary)
        .count();
    if most < 50 {
        return most;
    }
    // Each region's grid, as an index into `PRUNING_SIZES`.
    let choices = if most == 50 {
        [1, 2, 2, 2, 1]
    } else {
        let index = PRUNING_SIZES
            .iter()
            .position(|&size| size == most)
            .expect("every level's angular grid is a pruning size");
        [1, 3, index - 1, index, index - 1]
    };
    PRUNING_SIZES[choices[region]]
}

/// One atom's own grid, as if it were alone: points relative to the nucleus,
/// and their weights.
fn atomic_grid(atomic_number: u32, level: u32) -> Result<Vec<([f64; 3], f64)>> {
    let row = period(atomic_number);
    let shells = RADIAL_SHELLS[level as usize][row];
    let most = ANGULAR_POINTS[level as usize][row];
    let mut points = Vec::new();
    for (radius, width) in radial_shells(shells, atomic_number) {
        let shell_volume = 4.0 * PI * radius * radius * width;
        for &[x, y, z, weight] in lebedev(pruned_points(atomic_number, radius, most))? {
            points.push(([radius * x, radius * y, radius * z], shell_volume * weight));
        }
    }
    Ok(points)
}

/// Becke's smoothed step: from -1 to 1 as `position` goes from -1 to 1, and
/// flat at both ends.
fn becke_step(position: f64) -> f64 {
    let mut value = position;
    for _ in 0..3 {
        value = (3.0 - value * value) * value * 0.5;
    }
    value
}

impl Grid {
    /// Build a grid around the atoms of a molecule. A higher level has more
    /// points; `DEFAULT_LEVEL` is the usual one.
    pub fn new(molecule: &Molecule, level: u32) -> Result<Grid> {
        if level > HIGHEST_LEVEL {
            return Err(Error::NotImplemented(format!(
                "grid level {level}; the levels are 0 to {HIGHEST_LEVEL}"
            )));
        }
        if let Some((symbol, _)) = molecule
            .symbols
            .iter()
            .zip(&molecule.atomic_numbers)
            .find(|&(_, &number)| number > HEAVIEST_ELEMENT)
        {
            return Err(Error::NotImplemented(format!(
                "integration grids for {symbol}: elements after krypton"
            )));
        }
        let span = tracing::info_span!("grid").entered();
        let atoms = molecule.n_atoms();
        let numbers = &molecule.atomic_numbers;

        // How much each pair of atoms' boundary is moved toward the smaller
        // one: Treutler and Ahlrichs use the square roots of the radii.
        let size: Vec<f64> = numbers
            .iter()
            .map(|&number| bragg_radius(number).sqrt())
            .collect();
        let mut shift = Array2::<f64>::zeros((atoms, atoms));
        let mut separation = Array2::<f64>::zeros((atoms, atoms));
        for first in 0..atoms {
            for second in 0..atoms {
                shift[[first, second]] = (0.25
                    * (size[second] / size[first] - size[first] / size[second]))
                    .clamp(-0.5, 0.5);
                let difference =
                    &molecule.coordinates.row(first) - &molecule.coordinates.row(second);
                separation[[first, second]] = difference.dot(&difference).sqrt();
            }
        }

        let mut atomic_grids: BTreeMap<u32, Vec<([f64; 3], f64)>> = BTreeMap::new();
        for &number in numbers {
            if let Entry::Vacant(slot) = atomic_grids.entry(number) {
                slot.insert(atomic_grid(number, level)?);
            }
        }

        let total: usize = numbers
            .iter()
            .map(|number| atomic_grids[number].len())
            .sum();
        let mut points = Array2::zeros((total, 3));
        let mut weights = Array1::zeros(total);
        let mut index = 0;
        let mut distance = vec![0.0; atoms];
        let mut share = vec![0.0; atoms];
        for (atom, number) in numbers.iter().enumerate() {
            let center = molecule.coordinates.row(atom);
            for &(offset, weight) in &atomic_grids[number] {
                let point = [
                    center[0] + offset[0],
                    center[1] + offset[1],
                    center[2] + offset[2],
                ];
                // Each atom's share of this point: the product, over the
                // other atoms, of how much nearer the point is to this one.
                for other in 0..atoms {
                    distance[other] = (0..3)
                        .map(|axis| (point[axis] - molecule.coordinates[[other, axis]]).powi(2))
                        .sum::<f64>()
                        .sqrt();
                    share[other] = 1.0;
                }
                for first in 0..atoms {
                    for second in 0..first {
                        let mut position =
                            (distance[first] - distance[second]) / separation[[first, second]];
                        position += shift[[first, second]] * (1.0 - position * position);
                        let step = becke_step(position);
                        share[first] *= 0.5 * (1.0 - step);
                        share[second] *= 0.5 * (1.0 + step);
                    }
                }
                let all: f64 = share.iter().sum();
                for axis in 0..3 {
                    points[[index, axis]] = point[axis];
                }
                weights[index] = weight * share[atom] / all;
                index += 1;
            }
        }
        tracing::info!(grid_level = level, points = total, "grid built");
        drop(span);
        Ok(Grid {
            points,
            weights,
            level,
        })
    }

    pub fn n_points(&self) -> usize {
        self.weights.len()
    }
}
