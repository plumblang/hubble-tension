# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-635d816741687d4f3196c131cf7c5cf951caeccc2643b178c77a6e36f3bc21ec`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `eee3b2648f8fb6fb0aea78fb499378a2b823d86cb119912a517228af76211a0e`
- Inputs SHA-256: `c55614764a5f294161bec66697b30c30ffde82163d53e6a3cdafca50532d1da4`
- Body SHA-256: `ebc96526ec87c7a26a1db8aac1b361d8656abc6ce61123b19dec54b96276d423`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=2, candidate_assumptions=13, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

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
| `tested_domain` | 5 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=11, ontology=2]
