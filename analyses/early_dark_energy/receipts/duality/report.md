# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-ff107b14e618440a009f506b024beb8beba25b77626e448f725a5704e6bf1d46`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `a9746b24977a60fb82a4e3dd9d8cb46b6e1b9b888f0549866fab17d69fe3438e`
- Inputs SHA-256: `1e8380b5a279c2bd48fdead7ae0e842e82746b7d30f9d1e9cda76827714cd1f6`
- Body SHA-256: `93745aa1f389a0e8e184e7f58f1769cabdcc0e0d39839d054deaaaefcf8e4de3`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=1, candidate_assumptions=12, price=14
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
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
