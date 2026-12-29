# Contributing to Cool4All

Thanks for helping make active water-cooled bedding accessible, reproducible, and safe! Contributions of real test data, CAD refinements, wiring localization, and pump benchmarks are welcome.

## Ways to Contribute

### 1. Real Thermal & Hydraulic Benchmarks
- Follow the measurement protocol in [docs/06-benchmarks-and-test-logs.md](docs/06-benchmarks-and-test-logs.md).
- Log runs using [data/test_log_template.csv](data/test_log_template.csv) (do not invent or interpolate missing sensor readings).
- Generate plots with [tools/plot_thermal_log.py](tools/plot_thermal_log.py) and include ambient room temperature, water volume, tubing length, and pump voltage in your PR description.

### 2. CAD & CNC Improvements
- Keep [hardware/cad/parameters.csv](hardware/cad/parameters.csv) in sync with any `.f3d` or `.step` updates.
- Document tool access constraints (minimum internal corner fillets ≥ R1.5 mm, no undercut closed pockets in 3-axis CNC parts).
- Note whether any hole or thread change affects local fasteners, O-ring compression, or barb selection (`G1/8"` vs `M8x1.25`).
- Place new STEP/Fusion files and 2D PDF drawings in `hardware/cad/` and update [hardware/cad/README.md](hardware/cad/README.md).

### 3. Pump Benchmarks & Sourcing Equivalents
- If you test an alternative low-wattage DC pump (e.g., brushless 5V/12V micro pump, inline centrifugal pump), report:
  - Operating voltage and measured current (W = V × A)
  - Estimated head/flow through your actual mattress tubing length
  - Observed Delta-T impact (remember: submerged pump watts dump directly into the chilled water)
- Submit regional sourcing notes (beyond India) via PRs to [docs/02-bom-and-sourcing.md](docs/02-bom-and-sourcing.md).

### 4. Electrical Safety & Regional Wiring Localization
- Regional mains plug standards and wire colors vary (for example, India/UK/EU vs US). Clearly label the country/standard and voltage rating in any wiring update.
- Never propose bypassing fuses, earthing, insulation, or low-voltage pump regulation.

## Pull Request Checklist

- [ ] No personal data, emails, phone numbers, API keys, local machine paths, or unrelated project files are included.
- [ ] Internal relative links resolve to existing files in the repository.
- [ ] BOM changes update both [hardware/bom/DIY_Peltier_Water_Cooled_Bed_BOM.csv](hardware/bom/DIY_Peltier_Water_Cooled_Bed_BOM.csv) and [docs/02-bom-and-sourcing.md](docs/02-bom-and-sourcing.md).
- [ ] Python edits pass `python -m py_compile`.
- [ ] Unverified estimates and measured data are clearly separated.

## Issue Templates Guide

When opening an issue on GitHub, use one of these titles and checklists:

- **`[BUILD]` Build Log / Replication Report** — Build track (`v0` submerged-fin vs `v1` CNC block), ambient temp, reservoir volume, pump power method, tubing length, leaks/issues encountered, photos (if available).
- **`[CAD]` Mechanical / CNC Change Proposal** — Affected file (`WaterBlock_Base` / `WaterBlock_Lid` / `parameters.csv`), dimension change, manufacturing method (3-axis CNC / SLA / etc.), mating fastener/O-ring impact.
- **`[PUMP]` Pump or Tubing Benchmark** — Pump model, voltage/current draw, lift height relative to mattress, tubing ID & length, qualitative flow or measured L/h, thermal impact.
- **`[SAFETY]` Safety or Wiring Correction** — Affected doc/diagram, region/standard, risk description, proposed safe fix.
- **`[DOCS]` Documentation / Sourcing Update** — File path, region, supplier/generic part equivalent, price note (specify currency & date).

## License

By contributing, you agree that software contributions under `tools/` are licensed under the [MIT License](LICENSE), and hardware/CAD/documentation contributions are licensed under [CC BY-SA 4.0](LICENSE-HARDWARE).
