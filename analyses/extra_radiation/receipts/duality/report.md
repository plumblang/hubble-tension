# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-0edcc8293955ff43bc9f01d52ded8142a9739e15caf2d480d820e455aeb84d5e`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `7e324ac24d8aac38bf60901345d0a88bd0ffbc8bdcaa162eeffd8052a05d534b`
- Inputs SHA-256: `b65166e70767e415acd12bafcff44450d9f6dff5e80b0416249940c12e2aaccf`
- Body SHA-256: `7cc8ec9252491694bae7fbf9bf7b4e612b57b649649327c2a264276db2e6b733`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=5, dropped_assumptions=2, candidate_assumptions=13, price=11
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
