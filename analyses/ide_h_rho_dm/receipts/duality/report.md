# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-5635245efb8a955cc88e91f8ce31f88d9477a0c4b64e97ccd3c9c8586c850d3b`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `09f12061c732c8a0cb1a90f1cc679d2b00b49d40c15021ff9f3fd0324ff4149a`
- Inputs SHA-256: `4d84a09c95a4fe4db5f839a15c59a430f67ea4f30d5f0ff956f39c17d154bea5`
- Body SHA-256: `6ea761942d2431571ee1401483061f600493bf3cde0346e1b9c98d57f804bb0a`

## Experiment `duality`

Theory `ide_h_rho_dm`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `delta0`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `ide_h_rho_dm  declared_domain`
- unprobed `little_h, b, cdm, delta0, M_B, delay`
- unused `M_B, b, cdm, delay, delta0, little_h`
- missing premises `ontology.cold_dark_matter, regime.template_near_fiducial`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=9, price=91
- Study admission `rejected`
  - std.cosmology.duality  price <= 12  actual=91  exceeded
  - std.cosmology.duality  free_parameters <= 4  actual=6  exceeded

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `unproved_assumption` | `regime.cand.ide_late_dust` | `RegimeApproximation` | — |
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

Open premises: `regime.cand.ide_late_dust`, `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=2]
