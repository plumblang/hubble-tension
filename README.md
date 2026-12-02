# Standardized reanalysis of Hubble-tension proposals

Each directory in `analyses/` represents one proposed mechanism. Its README identifies the source papers, equations, test point and limits. Its candidate predicts observables under stated assumptions. The [triage report](triage_report.md) links each verdict to the receipt. [Flat ΛCDM](baseline/README.md) is the reference control.

The installed Plumb standard library owns the data, axis manifests, covariance, shared errors, model conditioning and scope budgets. This study uses Plumb commit **8474c34d72935722e4d0811c7613d9867b0014d4**, with embedded standard-library lock SHA-256 **57ef1abc6de34c804c4cbf44df94a9f63a417cf089142770a5878342aec96bf6**. The workspace lock pins the local candidates. Each witness audit also binds the supplied point to its receipt.

## Reproduce the audits

Run from the repository root with the pinned Plumb build on PATH.

```sh
plumb doc std.cosmology.hubble_backbone
plumb lock --check .
plumb validate .
scripts/triage.py --check
```

For one result, run `plumb audit baseline/candidate.plumb --theory baseline_lcdm --scope std.cosmology.hubble_backbone`. Add `--witness baseline/witness.json` to propose a common point. A failed point can still lead to a box search. Run `scripts/triage.py` to generate the receipts and indexes, or supply `--plumb /path/to/plumb` to choose an executable.

The primary local block uses the correlated R22 magnitude and flow projection. Each companion has a separate audit because some observations recur across scopes. The baseline joint result and outstanding calibration, numerical and publication gates are described in the [study protocol](ROADMAP.md) and [open gaps](GAPS_FOR_PLUMB.md).

The Dovekie and H0DN companion totals include only the observations their candidates cover. All three encodings lack the Dovekie survey-split calibration and H0DN network-fit conditioning. The index lists those blocked blocks beside each χ². The separate growth control predicts both DESI growth and DES shear. Neither proposal supplies both responses.
