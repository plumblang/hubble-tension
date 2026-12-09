# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-88223ea0ffb343bbc476f10a1e1abc7875e35b5f9e638997be3e842eaaf8abde`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `a0c9ffd695c30b23a4d55bcedc3bf0814dbfc18fbd7370d4f44702e189120d14`
- Inputs SHA-256: `2372febc686e59cad6b33cdbd4d419f2c5a375f9baff9576d7666b6880285ef8`
- Body SHA-256: `854d45969f67c18fb9f43a6dd9fec2d330a0f1ae10692f030c61476c99394b32`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=2, candidate_assumptions=13, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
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
