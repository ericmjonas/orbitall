//! Tests of Delphi's Rust code that need no reference data. Comparisons with
//! PySCF are pytest tests, in `tests/py/delphi/`.

use ndarray::{Array2, array};
use orbitall::delphi::config::ScfConfig;
use orbitall::delphi::grid::Grid;
use orbitall::delphi::linalg::{solve_linear, symmetric_generalized_eigen};
use orbitall::delphi::molecule::ANGSTROM_PER_BOHR;
use orbitall::delphi::{Basis, Config, Error, Method, Molecule, run, stream};

const WATER_XYZ: &str = "3
water
O  0.000000  0.000000  0.119262
H  0.000000  0.763239 -0.477047
H  0.000000 -0.763239 -0.477047
";

fn assert_close(actual: f64, expected: f64, tolerance: f64) {
    assert!(
        (actual - expected).abs() <= tolerance,
        "{actual} is not within {tolerance} of {expected}"
    );
}

#[test]
fn xyz_text_is_read_in_angstrom() {
    let water = Molecule::from_xyz_str(WATER_XYZ, 0, 1).unwrap();
    assert_eq!(water.symbols, ["O", "H", "H"]);
    assert_eq!(water.atomic_numbers, [8, 1, 1]);
    assert_eq!(water.n_electrons(), 10);
    assert_close(
        water.coordinates[[1, 1]] * ANGSTROM_PER_BOHR,
        0.763239,
        1e-12,
    );
}

#[test]
fn qcschema_text_carries_charge_and_multiplicity() {
    let text = r#"{"symbols": ["O", "H"], "geometry": [0, 0, 0, 0, 0, 1.8],
                   "molecular_charge": -1.0, "molecular_multiplicity": 1.0}"#;
    let anion = Molecule::from_qcschema_str(text).unwrap();
    assert_eq!((anion.charge, anion.multiplicity), (-1, 1));
    assert_eq!(anion.n_electrons(), 10);

    // Left out, they are 0 and 1, which OH's nine electrons can't have.
    let radical = r#"{"symbols": ["O", "H"], "geometry": [0, 0, 0, 0, 0, 1.8]}"#;
    assert!(matches!(
        Molecule::from_qcschema_str(radical),
        Err(Error::Input(_))
    ));
    let half = r#"{"symbols": ["H"], "geometry": [0, 0, 0], "molecular_charge": 0.5}"#;
    assert!(matches!(
        Molecule::from_qcschema_str(half),
        Err(Error::Input(_))
    ));
}

#[test]
fn impossible_molecules_are_refused() {
    let positions = array![[0.0, 0.0, 0.0], [0.0, 0.0, 1.4]];
    let hydrogens = || vec!["H".to_string(), "H".to_string()];
    assert!(Molecule::new(hydrogens(), positions.clone(), 0, 1).is_ok());
    assert!(Molecule::new(hydrogens(), positions.clone(), 0, 3).is_ok());
    for (charge, multiplicity) in [(0, 2), (0, 0), (0, 5), (1, 1), (3, 1)] {
        assert!(
            matches!(
                Molecule::new(hydrogens(), positions.clone(), charge, multiplicity),
                Err(Error::Input(_))
            ),
            "charge {charge}, multiplicity {multiplicity} should be refused"
        );
    }
    assert!(Molecule::new(hydrogens(), Array2::zeros((2, 3)), 0, 1).is_err());
    assert!(Molecule::new(vec!["Zz".to_string()], Array2::zeros((1, 3)), 0, 2).is_err());
}

#[test]
fn nuclear_repulsion_is_charge_product_over_distance() {
    let positions = array![[0.0, 0.0, 0.0], [0.0, 3.0, 4.0]];
    let molecule = Molecule::new(vec!["Li".into(), "H".into()], positions, 0, 1).unwrap();
    assert_close(molecule.nuclear_repulsion(), 3.0 / 5.0, 1e-15);
}

#[test]
fn methods_are_read_by_name() {
    assert_eq!(Method::parse("hf").unwrap(), Method::HartreeFock);
    assert_eq!(Method::parse("HF").unwrap(), Method::HartreeFock);
    assert_eq!(Method::HartreeFock.exact_exchange(), 1.0);
    assert!(!Method::HartreeFock.has_exchange_correlation());

    // libxc says how much exact exchange a functional has.
    for (name, method, exact_exchange) in [
        ("lda", Method::Lda, 0.0),
        ("PBE", Method::Pbe, 0.0),
        ("b3lyp", Method::B3lyp, 0.2),
    ] {
        assert_eq!(Method::parse(name).unwrap(), method);
        assert!(method.has_exchange_correlation());
        assert_close(method.exact_exchange(), exact_exchange, 1e-15);
    }

    for planned in ["b3lyp5", "B3LYP5"] {
        assert!(
            matches!(Method::parse(planned), Err(Error::NotImplemented(_))),
            "{planned}"
        );
    }
    assert!(matches!(Method::parse("ccsd"), Err(Error::Input(_))));
}

#[test]
fn yaml_config_fills_in_defaults() {
    let config = Config::from_yaml_str(
        "molecule:\n  file: water.xyz\n  charge: 1\n  multiplicity: 2\nmethod: hf\nbasis: def2-svp\n",
    )
    .unwrap();
    assert_eq!(config.method, "hf");
    assert_eq!(config.molecule.charge, Some(1));
    assert_eq!(config.molecule.multiplicity, Some(2));
    assert_eq!(config.scf, ScfConfig::default());
    assert_eq!(config.output, None);

    let tuned = Config::from_yaml_str(
        "molecule: {file: water.xyz}\nmethod: hf\nbasis: def2-svp\nscf: {max_iterations: 7}\n",
    )
    .unwrap();
    assert_eq!(tuned.scf.max_iterations, 7);
    assert_eq!(tuned.scf.diis_vectors, ScfConfig::default().diis_vectors);
}

#[test]
fn yaml_config_refuses_misspelled_and_missing_fields() {
    let misspelled =
        "molecule: {file: w.xyz}\nmethod: hf\nbasis: def2-svp\nscf: {max_iteration: 7}\n";
    assert!(matches!(
        Config::from_yaml_str(misspelled),
        Err(Error::Input(_))
    ));
    let no_basis = "molecule: {file: w.xyz}\nmethod: hf\n";
    assert!(matches!(
        Config::from_yaml_str(no_basis),
        Err(Error::Input(_))
    ));
}

#[test]
fn basis_counts_spherical_functions() {
    let water = Molecule::from_xyz_str(WATER_XYZ, 0, 1).unwrap();
    let basis = Basis::new(&water, "def2-svp").unwrap();
    assert_eq!(basis.n_functions, 24);
    assert_eq!(basis.n_shells(), 12);
    assert!(matches!(Basis::new(&water, "sto-3g"), Err(Error::Input(_))));
}

#[test]
fn generalized_eigen_solves_a_two_by_two_problem() {
    // A = diag(2, 6) and B = diag(1, 2) have eigenvalues 2 and 3.
    let a = array![[2.0, 0.0], [0.0, 6.0]];
    let b = array![[1.0, 0.0], [0.0, 2.0]];
    let (values, vectors) = symmetric_generalized_eigen(a.view(), b.view()).unwrap();
    assert_close(values[0], 2.0, 1e-13);
    assert_close(values[1], 3.0, 1e-13);
    // Normalized so that x^T B x = 1.
    assert_close(vectors[[0, 0]].abs(), 1.0, 1e-13);
    assert_close(vectors[[1, 1]].abs(), 0.5_f64.sqrt(), 1e-13);
}

#[test]
fn solve_linear_uses_rows_as_equations() {
    // x + 2y = 5 and 3x + 4y = 11 give x = 1, y = 2.
    let a = array![[1.0, 2.0], [3.0, 4.0]];
    let solution = solve_linear(a.view(), array![5.0, 11.0].view()).unwrap();
    assert_close(solution[0], 1.0, 1e-13);
    assert_close(solution[1], 2.0, 1e-13);
    let singular = array![[1.0, 2.0], [2.0, 4.0]];
    assert!(matches!(
        solve_linear(singular.view(), array![1.0, 1.0].view()),
        Err(Error::Numerical(_))
    ));
}

#[test]
fn driver_runs_inline_hydrogen_and_refuses_what_is_not_implemented() {
    let yaml = |method: &str, multiplicity: u32| {
        format!(
            "molecule:\n  symbols: [H, H]\n  geometry: [0, 0, 0, 0, 0, 1.4]\n  \
             multiplicity: {multiplicity}\nmethod: {method}\nbasis: def2-svp\n"
        )
    };
    let result = run(&Config::from_yaml_str(&yaml("hf", 1)).unwrap()).unwrap();
    assert!(result.converged);
    assert_eq!(result.calcinfo_nbasis, 10);
    assert_eq!(result.steps.len(), result.scf_iterations);
    // Two electrons in one bond: bound, but above the exact energy of -1.174.
    assert!(result.scf_total_energy < -1.0 && result.scf_total_energy > -1.174);
    assert_close(
        result.nuclear_repulsion_energy
            + result.scf_one_electron_energy
            + result.scf_two_electron_energy,
        result.scf_total_energy,
        1e-12,
    );

    for (method, multiplicity) in [("b3lyp5", 1), ("hf", 3)] {
        let config = Config::from_yaml_str(&yaml(method, multiplicity)).unwrap();
        assert!(
            matches!(run(&config), Err(Error::NotImplemented(_))),
            "{method}, multiplicity {multiplicity}"
        );
    }
}

/// Run `emit` with the stream's layer as this thread's subscriber, and return
/// the lines it wrote.
fn stream_lines(emit: impl FnOnce()) -> Vec<serde_json::Value> {
    use tracing_subscriber::layer::SubscriberExt;
    let subscriber = tracing_subscriber::registry().with(stream::StreamLayer);
    stream::set_stderr(stream::StderrMode::Off);
    let capture = stream::start_capture();
    tracing::subscriber::with_default(subscriber, emit);
    stream::finish_capture(capture)
        .iter()
        .map(|line| serde_json::from_str(line).unwrap())
        .collect()
}

#[test]
fn stream_writes_lists_spans_and_python_events_as_json() {
    let lines = stream_lines(|| {
        let values = vec![1.5, -2.0];
        tracing::info_span!("run", run_id = "test-run").in_scope(|| {
            tracing::info!(values = tracing::field::valuable(&values), "listed");
            stream::emit_python(
                stream::Severity::Warning,
                "from python",
                r#"{"b": 1, "a": [true, null], "level": "mine"}"#,
            );
        });
        tracing::trace!("never written");
    });
    assert_eq!(lines.len(), 4, "{lines:?}");

    let opened = &lines[0];
    assert_eq!(opened["event"], "span opened");
    assert_eq!(opened["span"], "run");
    assert_eq!(opened["run_id"], "test-run");
    assert_eq!(opened["spans"], serde_json::json!([]));

    let listed = &lines[1];
    assert_eq!(listed["event"], "listed");
    assert_eq!(listed["values"], serde_json::json!([1.5, -2.0]));
    assert_eq!(listed["run_id"], "test-run");
    assert_eq!(listed["spans"], serde_json::json!(["run"]));
    assert_eq!(listed["source"], "rust");
    assert_eq!(listed["span_id"], opened["span_id"]);

    let from_python = &lines[2];
    assert_eq!(from_python["source"], "python");
    assert_eq!(from_python["level"], "warning");
    assert_eq!(from_python["a"], serde_json::json!([true, null]));
    // A field can't replace one of the keys every line starts with.
    assert_eq!(from_python["level_field"], "mine");

    let closed = &lines[3];
    assert_eq!(closed["event"], "span closed");
    assert_eq!(closed["span"], "run");
    assert_eq!(closed["run_id"], "test-run");
    assert_eq!(closed["span_id"], opened["span_id"]);
    assert!(closed["elapsed_ms"].as_f64().unwrap() >= 0.0);
}

#[test]
fn run_ids_differ() {
    assert_ne!(stream::new_run_id(), stream::new_run_id());
}

#[test]
fn qcschema_text_takes_a_given_charge_and_multiplicity() {
    // OH's nine electrons can't have the multiplicity 1 a file leaves out.
    let radical = r#"{"symbols": ["O", "H"], "geometry": [0, 0, 0, 0, 0, 1.8]}"#;
    let doublet = Molecule::from_qcschema_str_with(radical, None, Some(2)).unwrap();
    assert_eq!((doublet.charge, doublet.multiplicity), (0, 2));
    let anion = Molecule::from_qcschema_str_with(radical, Some(-1), None).unwrap();
    assert_eq!((anion.charge, anion.multiplicity), (-1, 1));
    assert!(matches!(
        Molecule::from_qcschema_str_with(radical, None, Some(3)),
        Err(Error::Input(_))
    ));
}

#[test]
fn zero_scf_steps_are_refused() {
    let text = "molecule: {symbols: [H, H], geometry: [0, 0, 0, 0, 0, 1.4]}\nmethod: hf\nbasis: def2-svp\nscf: {max_iterations: 0}\n";
    let config = Config::from_yaml_str(text).unwrap();
    assert!(matches!(run(&config), Err(Error::Input(_))));
}

#[test]
fn grid_integrates_a_gaussian_and_grows_with_its_level() {
    let positions = array![[0.0, 0.0, 0.0], [0.0, 0.0, 1.4]];
    let hydrogen = Molecule::new(vec!["H".into(), "H".into()], positions, 0, 1).unwrap();
    let grid = Grid::new(&hydrogen, 3).unwrap();
    assert_eq!(grid.n_points(), grid.points.nrows());
    assert_eq!(grid.n_points(), 19616);
    // The integral of exp(-r^2) over all space is pi^(3/2).
    let integral: f64 = grid
        .points
        .rows()
        .into_iter()
        .zip(&grid.weights)
        .map(|(point, weight)| weight * (-point.dot(&point)).exp())
        .sum();
    assert_close(integral, std::f64::consts::PI.powf(1.5), 1e-6);

    assert!(Grid::new(&hydrogen, 0).unwrap().n_points() < grid.n_points());
    assert!(matches!(
        Grid::new(&hydrogen, 5),
        Err(Error::NotImplemented(_))
    ));
}

#[test]
fn driver_runs_a_density_functional() {
    let text = "molecule: {symbols: [H, H], geometry: [0, 0, 0, 0, 0, 1.4]}\nmethod: lda\nbasis: def2-svp\ngrid: {level: 1}\n";
    let config = Config::from_yaml_str(text).unwrap();
    assert_eq!(config.grid.level, 1);
    let result = run(&config).unwrap();
    assert!(result.converged);
    assert_eq!(result.method, "lda");
    let xc_energy = result.scf_xc_energy.unwrap();
    assert!(xc_energy < 0.0);
    assert_close(
        result.nuclear_repulsion_energy
            + result.scf_one_electron_energy
            + result.scf_two_electron_energy
            + xc_energy,
        result.scf_total_energy,
        1e-12,
    );
    // Hartree-Fock has no functional, and its result says so by omission.
    let hartree_fock = run(&Config::from_yaml_str(&text.replace("lda", "hf")).unwrap()).unwrap();
    assert_eq!(hartree_fock.scf_xc_energy, None);
    assert!(!serde_json::to_string(&hartree_fock).unwrap().contains("xc"));
}
