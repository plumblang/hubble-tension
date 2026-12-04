# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-695900b13efe97fc1177be7daffa4427302e93b977db6b4b6b44d522804cdf28`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `c616281135f491f5161b7a7c81af049559949df0f6a1b452e2c25306f6c5d1b5`
- Inputs SHA-256: `acac57471dba7550121e72d295d81867122d2084dce3560658122e132ff2f07c`
- Body SHA-256: `faba454e28a12d84457e326043f5913785f3248e471e5953f896ea783ea327bb`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=5
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `cepheid_crowding` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=7, ontology=0]
