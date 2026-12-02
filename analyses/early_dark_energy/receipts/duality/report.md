# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-630fec94d66fd1dc1af08994912b712be9cf3a78ff13f1df9bc65b9d5d5a7798`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `08f0eef5b8afbea9a9244084a930d68aa2f29ca81ab6f7f0707d98bd8dbd6afa`
- Inputs SHA-256: `01bcb3ce4cc4b93bcf174426fc7b0f101d8ccdfa1f5b52d49c7d3522111f50b2`
- Body SHA-256: `0f2b5175fbda0cecff06389cb4847376dbf01e9797a3c8ed4e6e71355d7b679c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=13
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_2026_duality_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
