# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-ef7e08cca496677886af0eb172d9cf80e8c60668b7fb283825cbbbd1497cc420`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `93159a96478ddab25dae387f6597d6825c32dbb610f2a6c073a50315435ce3bb`
- Inputs SHA-256: `8880de9244921854622ee3954a2c1075eabe212b71efcf30867e80bca53326e0`
- Body SHA-256: `981cc383f8b4a33f4bc917361c1671236abed28f641a570df876e1871b938147`

## Experiment `duality`

Theory `sign_switching_vacuum`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `mass_coordinate`, `zt`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `sign_switching_vacuum  declared_domain`
- unprobed `little_h, b, cdm, mass_coordinate, zt, M_B, delay`
- unused `M_B, b, cdm, delay, little_h, mass_coordinate, zt`
- missing premises `regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=97, dropped_assumptions=2, candidate_assumptions=11, price=106
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=106  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=7  exceeded

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 2 |
| `open_premises` | 3 |
| `tested_domain` | 0 |

Open premises: `regime.cand.thermal_neutrinos`, `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=2]
