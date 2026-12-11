# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-9cf98e820df6561a2ec8e2d827c6b2ecc7d96536158acb8aa05f51b16720ede8`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `ab09995d5cdf361f2a28471729de33ced8d5245158bf10d0d69cf3aa2fd10aac`
- Inputs SHA-256: `f5bdabd8d1c43a4edde116c2d04bcd33ac4262290494f8e4ceff91db8bc60a0d`
- Body SHA-256: `f44f4998a4de7fbba2b15edd82621fcd0e7efddf753b64cb33393688a739524c`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=1, price=11
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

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
| `tested_domain` | 3 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
