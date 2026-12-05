# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-7e1b623d76f1067e3821b92e41f7087ce97a405ebf08a2fa4f0c7fca8ba64635`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `956647e05701383fdeb874817257292ec1265f426477c055e8caedc873411247`
- Inputs SHA-256: `cb737d6b2787b9f37ca13b94aa0513f98acde4bc9767149116ecca5af26398c3`
- Body SHA-256: `e148015664f7798dc281d00d13d7e69afd6baed1df7944b08da38748ada121bb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=2, candidate_assumptions=14, price=13
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
