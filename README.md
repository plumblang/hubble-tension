# Standardized reanalysis of Hubble-tension proposals

Each directory in `analyses/` represents one proposed mechanism. Its README identifies the source papers, equations, test point and limits. Its candidate predicts observables under stated assumptions. The [triage report](triage_report.md) links each verdict to the receipt. [Flat ΛCDM](baseline/README.md) is the reference control.

The installed Plumb standard library owns the data, axis manifests, covariance, shared errors, model conditioning and scope budgets. This study uses Plumb commit **a11491a59ffa1529939fb43fa508157fd0a3969c**, with embedded standard-library lock SHA-256 **baa4ad5c674332395340d0f66578b56e4342fc62fd14e14ebf2871c6c3bd0703**. The workspace lock pins the local candidates. Each witness audit also binds the supplied point to its receipt.

## Reproduce the audits

Run from the repository root with the pinned Plumb build on PATH.

```sh
plumb doc std.cosmology.hubble_backbone
plumb lock --check .
plumb validate .
scripts/triage.py --check
```

For one result, run `plumb audit baseline/candidate.plumb --theory baseline_lcdm --scope std.cosmology.hubble_backbone`. Add `--witness baseline/witness.json` to propose a common point. A failed point can still lead to a box search. Run `scripts/triage.py` to generate the receipts and indexes, or supply `--plumb /path/to/plumb` to choose an executable.

The primary local block uses the R22 full-fit absolute-magnitude marginal. Flat ΛCDM cannot meet the early CMB, R22 magnitude and disjoint Pantheon+ shape budgets simultaneously. Each pair admits a point inside the original parameter ranges. The screened proposal accommodates the conflict by shifting the inferred ladder magnitude. The CPL box remains unresolved. See the [baseline omission controls](baseline/core_controls.plumb) and the [study protocol](ROADMAP.md).

Read each companion separately because some reuse primary observations. Dovekie profiles one common survey normalization. The H0DN flow intercept and the duality reduction retain their background assumptions. The growth reference contains velocity and shear responses that the two proposals would need to supply. The [open gaps](GAPS_FOR_PLUMB.md) identify outstanding calibration, numerical and publication requirements.
