# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-cdd8cedcf95147c76f5be61465e1e8ea1d7567120f02c31eaf0a7c82ef456b82`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `25d82a9487b86a08f0eaefb2bc813fd8f36184ef7b42224a11c67854a029dea1`
- Inputs SHA-256: `f1b515112143f02e129d62b44f0f95436f230594005d72003f4bdb122a0d10df`
- Body SHA-256: `8a301148b329a7c6253ea02ddeb756b01e23d3f06237b6cebc28fb4086200607`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=2, candidate_assumptions=14, price=13
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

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
| `tested_domain` | 4 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
