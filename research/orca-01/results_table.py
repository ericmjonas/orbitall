"""Print the per-structure results table for README.md, from results/current.json."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    results = json.loads((HERE / "results/current.json").read_text())
    rows = {
        row["names"][0].removeprefix("OMol25_validation_"): row
        for row in json.loads((HERE / "data/reference_rows.json").read_text())
    }
    print(
        "| Structure | Formula | Atoms | Charge | Mult. | Kind | From | ΔE (meV) "
        "| Max ΔF (meV/Å) | Electrons | ⟨S²⟩, ours / dataset | SCF steps, ours / dataset |"
    )
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for name in sorted(results, key=lambda n: (rows[n]["nsites"], n)):
        r = results[name]
        kind = "UKS" if r["unrestricted"] else "RKS"
        source = r["source"].split("/")[0]
        if source == "omol":
            source = r["source"].split("/")[1]
        s2 = (
            f"{r['s_squared'][0]:.4f} / {r['s_squared'][1]:.4f}"
            if r["unrestricted"]
            else ""
        )
        print(
            f"| `{name}` | {r['formula']} | {rows[name]['nsites']} | {r['charge']:+d} "
            f"| {r['spin']} | {kind} | {source} | {r['d_energy_mev']:.3f} "
            f"| {r['max_d_force_mev_per_a']:.2f} | {r['d_electrons']:.0e} | {s2} "
            f"| {r['n_scf_steps'][0]} / {r['n_scf_steps'][1]} |"
        )


if __name__ == "__main__":
    main()
