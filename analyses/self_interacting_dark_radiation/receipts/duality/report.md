# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-716c1d1aa97f38e942841a6b5a933cf01da016b107992e744dfcf4e2654fbf75`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `de2a46b360812ae5f090bf59650de5e7ea7a6510deba6c200cabcd7f914dfa32`
- Inputs SHA-256: `9cba4c05e376d22b43b11b0f34ff90eed084388b7d499fad28905b87c112fbbf`
- Body SHA-256: `aa4861ae2d34a735c82c74f9d3a63d895d6ca9385cc171634b238b5d602ace2e`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=7, dropped_assumptions=2, candidate_assumptions=14, price=12
- Unsatisfied Conditioning: ontology.cold_dark_matter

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
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
