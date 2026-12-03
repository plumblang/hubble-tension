# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-897170fe567c5d8d460f9510591563dbb043f5af56ace5cce8ebb9bad14b7f7b`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `21ecc9fd0f947710cb5f943d1a8d08c69a88fad1826c566cff645a7e44d3fda1`
- Inputs SHA-256: `8be2d6fff65aa83818dd59810da0ed071825ca59e75adcde9f986f12dd7578dd`
- Body SHA-256: `5ee80fce592ec40d580d6f2e1897aed55636e59d344a7c868d89ad7deecbc69b`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=2, price=6
- Unused Parameters: M_B, little_h, om, prior_g

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `late_g_transition` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=1]
