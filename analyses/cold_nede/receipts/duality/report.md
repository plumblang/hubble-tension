# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-3b22c743178fe966665e8d3a9b56a75ca9ac98397e962430c52e3e1001409267`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `0bb2aa3393ba1d1364f1d6104ae7e5966c5e74c7419572fea9c582193d8fc8e1`
- Inputs SHA-256: `7cedcd88a9b3fdb649d6cd1e53c6aeb5602e13260087ddfb9d464e8385e26ea2`
- Body SHA-256: `ee4dc2322aab6feb13c1baf95f6d63b7c591dd11b40bf4b462cc5f188b2696ae`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=2, candidate_assumptions=13, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
