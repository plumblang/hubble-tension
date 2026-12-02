# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-e4ce6a63be6c57cff4bf94b1252a1e066aea50fbec94c5403e28a14d67492db0`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `6d8988248c6274e1a950976955ff36a3b922acc1339e94f23be3ef9a0e6001df`
- Inputs SHA-256: `fe51db1f1e87d81a5ae8c83a40954aea481b05d2368bb263e4628b4c088abb39`
- Body SHA-256: `a5f440c2714dec9130e00847253766e76498325ec97c679f8245783012bedee4`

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

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
