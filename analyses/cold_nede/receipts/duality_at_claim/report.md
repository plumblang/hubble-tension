# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-1709e2ffa07f5dce208925393539f7699466b28d6a10c2f94bafb7d20f27ade0`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `44cbe31e32a931259b1191d17c1119b300f02dd370904126ae8d5b8cc823fd18`
- Inputs SHA-256: `9a98d210e66bddf4095bd737b456866e5f526eae923111d7acca0e02ad0d2cea`
- Body SHA-256: `6f58dbfa033ac1f62bcbb5588f99e32f09fe0be56e9d149a41d5c845610a394f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=0, candidate_assumptions=1, price=20
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
