# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-3592767f2f5c414557c57b7c8ceb80815df1a3bea944340301ba9ae461c961c7`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `70810d3ad4aa5d3781cf588df834e4c3aa2785fe0ee959ddc428ef2137124ec4`
- Inputs SHA-256: `fc900e7c4bb6f1fd6806c622ca3b8887f96c61003ac5a696fc14e32108ffed4a`
- Body SHA-256: `e217f0ec16192f31c9f27eef14686c67d7fadcbc8db0a944bf73fc617cf11fa1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=13
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.flat_lcdm_background

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt BLOCKED(IncompatibleConditioning): `artola_dovekie_tilt` is conditioned on `flat_duality_fit` requiring `regime.flat_lcdm_background`, which the model does not grant  [assumptions=5, ontology=2]
