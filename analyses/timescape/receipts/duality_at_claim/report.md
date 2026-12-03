# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-93066ea3a9e8a206e06891e60e2d5ff319ef08328c1cf1f63262831d4be0d24d`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `60bb31a5fbdcc5ad81842c722e81973fe1372c50730cf27719a9e51f7bf6fc41`
- Inputs SHA-256: `45b078884dd2f767d238720219c93e5d90c0c9cc98b53c1f564d36ae6b9b4842`
- Body SHA-256: `f1e8771ad0fcee8aa95a6240f4f070d7846ae77447c93be88a04218188d510b0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=0, candidate_assumptions=1, price=26
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: H_bare, M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
