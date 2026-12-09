# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-af596b256140047b03a9c7586bba8e498d8242ba8d6a9376028458d4a03b3c5f`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `97fd5aa9d53559b59de69e7db1a8ca5bd525ddaadcf296603709eade3da1b840`
- Inputs SHA-256: `313e69682d0066e1eb20c6de08992f67c0ece4f1a0c4e4a604f50c871371a015`
- Body SHA-256: `1c852a091c6dd657156aeb8fb4472ecb06e2d80d6ab5c5dd543e39711321696f`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=11, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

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
