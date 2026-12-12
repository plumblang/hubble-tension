# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-5fb3b4fa1994b2ac1559f5754bcd433abb69ead20ece56bea9bd6709a67f1f33`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `8abe30547f560d50ed1a99f4f95290eaa9ddcae32b7211600efbad74be280bd5`
- Inputs SHA-256: `432560c1c8e9b5a5fc6782ccc7d0c84152e6e5a2e102e06b3de868b59fa6f177`
- Body SHA-256: `8f0a2c76d1567aedb099f5defa0c716b1b37bb0724e1fbe3d10afe86e439f673`

## Experiment `duality_at_claim`

Theory `early_dark_energy`.
Published fit `jhaveri`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `early_dark_energy  fixed_slice`
- fixed `b = 0.022606`
- fixed `bc = 0.149966`
- fixed `f_c = 0.09`
- fixed `little_h = 0.7087`
- fixed `log_zc = 3.54`
- fixed `theta_i = 2.76`
- unprobed `M_B, delay`
- unused `f_c, log_zc, theta_i`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=1, candidate_assumptions=12, price=14
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=14  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=3  met

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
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
| `open_premises` | 2 |
| `tested_domain` | 6 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
