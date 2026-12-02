# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-01ae836e4edad184426f97e097fa4a40f8a89752da9621d0a4e94e6c3088fb18`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5056c2c5daceb399fbc44293894a174fe0ac75609a9f89549e866965131487d5`
- Inputs SHA-256: `caf777626528ef4b73be6cc018df657004ac2fc427b66af9b99e10d35b0e4026`
- Body SHA-256: `8abffb29557fa41bb10b1e4d5e66b079de8aee29d45b9816305d4dd9c7ae0fa1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=4, price=19
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=7, ontology=2]
