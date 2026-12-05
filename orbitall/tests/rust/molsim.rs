//! Tests of molsim's Rust code.

use orbitall::molsim::AtomState;

/// Water, with rounded example positions in Ångström.
fn water() -> AtomState {
    AtomState::new(
        vec![8, 1, 1],
        vec![
            [0.0, 0.0, 0.1173],
            [0.0, 0.7572, -0.4692],
            [0.0, -0.7572, -0.4692],
        ],
        0,
        1,
    )
    .unwrap()
}

fn message(result: orbitall::molsim::Result<AtomState>) -> String {
    result.unwrap_err().to_string()
}

#[test]
fn a_new_state_has_no_velocities_or_masses() {
    let state = water();
    assert_eq!(state.atomicnos(), [8, 1, 1]);
    assert_eq!(state.positions()[1], [0.0, 0.7572, -0.4692]);
    assert_eq!((state.charge(), state.multiplicity()), (0, 1));
    assert_eq!((state.n_atoms(), state.n_electrons()), (3, 10));
    assert!(state.velocities().is_none());
    assert!(state.masses().is_none());
}

#[test]
fn velocities_and_masses_can_be_added_and_removed() {
    let velocities = vec![[0.01, 0.0, 0.0], [0.0, -0.02, 0.0], [0.0, 0.0, 0.03]];
    let state = water()
        .with_velocities(Some(velocities.clone()))
        .unwrap()
        .with_masses(Some(vec![15.999, 1.008, 2.014]))
        .unwrap();
    assert_eq!(state.velocities().unwrap(), velocities);
    assert_eq!(state.masses().unwrap(), [15.999, 1.008, 2.014]);
    let state = state.with_velocities(None).unwrap();
    assert!(state.velocities().is_none());
    assert!(state.masses().is_some());
}

#[test]
fn a_state_needs_atoms_that_are_elements() {
    assert!(message(AtomState::new(vec![], vec![], 0, 1)).contains("at least one atom"));
    for number in [0, 119] {
        let result = AtomState::new(vec![number], vec![[0.0; 3]], 0, 1);
        assert!(message(result).contains("is not an element"));
    }
    // Oganesson, the last element, has an even number of electrons.
    assert!(AtomState::new(vec![118], vec![[0.0; 3]], 0, 1).is_ok());
}

#[test]
fn arrays_need_one_finite_entry_per_atom() {
    let short = AtomState::new(vec![8, 1, 1], vec![[0.0; 3]; 2], 0, 1);
    assert!(message(short).contains("3 atoms need 3 positions, got 2"));
    let infinite = AtomState::new(vec![2], vec![[0.0, f64::INFINITY, 0.0]], 0, 1);
    assert!(message(infinite).contains("positions must be finite"));
    let result = water().with_velocities(Some(vec![[0.0; 3]; 4]));
    assert!(message(result).contains("3 atoms need 3 velocities, got 4"));
    let result = water().with_velocities(Some(vec![[f64::NAN; 3]; 3]));
    assert!(message(result).contains("velocities must be finite"));
    let result = water().with_masses(Some(vec![16.0, 1.0]));
    assert!(message(result).contains("3 atoms need 3 masses, got 2"));
    for bad in [0.0, -1.0, f64::NAN] {
        let result = water().with_masses(Some(vec![16.0, 1.0, bad]));
        assert!(message(result).contains("greater than zero"));
    }
}

#[test]
fn multiplicity_must_fit_the_electrons() {
    let hydroxyl = |charge, multiplicity| {
        AtomState::new(
            vec![8, 1],
            vec![[0.0; 3], [0.0, 0.0, 0.97]],
            charge,
            multiplicity,
        )
    };
    // OH has 9 electrons: a doublet or a quartet, never a singlet.
    assert!(message(hydroxyl(0, 1)).contains("9 electrons can't have multiplicity 1"));
    assert!(hydroxyl(0, 2).is_ok());
    assert!(hydroxyl(0, 4).is_ok());
    // The anion has 10: a singlet or a triplet.
    assert!(hydroxyl(-1, 1).is_ok());
    assert!(hydroxyl(-1, 3).is_ok());
    assert!(message(hydroxyl(-1, 2)).contains("10 electrons can't have multiplicity 2"));
    assert!(message(hydroxyl(0, 0)).contains("at least 1"));
    assert!(message(hydroxyl(10, 1)).contains("removes more electrons"));
    // A bare proton has no electrons, and is a singlet.
    let proton = AtomState::new(vec![1], vec![[0.0; 3]], 1, 1).unwrap();
    assert_eq!(proton.n_electrons(), 0);
    assert!(message(AtomState::new(vec![1], vec![[0.0; 3]], 1, 2)).contains("0 electrons"));
}

#[test]
fn a_failed_change_leaves_the_state_as_it_was() {
    let mut state = water();
    let before = state.clone();
    assert!(state.set_positions(vec![[0.0; 3]]).is_err());
    assert!(state.set_velocities(Some(vec![[f64::NAN; 3]; 3])).is_err());
    assert!(state.set_masses(Some(vec![1.0])).is_err());
    assert_eq!(state, before);
    state.set_positions(vec![[1.0; 3]; 3]).unwrap();
    assert_eq!(state.positions()[2], [1.0; 3]);
}
