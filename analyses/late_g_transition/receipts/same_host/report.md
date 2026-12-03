# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-0ed7bda85c47876fa5bab259ff51c411a8ee796074ea0d131cde721d9db208c5`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `21ecc9fd0f947710cb5f943d1a8d08c69a88fad1826c566cff645a7e44d3fda1`
- Inputs SHA-256: `aa3cc95301fecda3198ae8a03e6433500169dff784932f9401ca24acf815b1cb`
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
