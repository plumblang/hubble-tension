# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-7ae2bac8987f0613998c68a106f04b9bdd7cf99e7d67531694bbcb70df797a55`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `a510a822f15b30887df5e23edf74da72d9dc26327ec158b382cc94b1278fefab`
- Inputs SHA-256: `c74b0304dc592fbc2b93e7d158546ac14ba70f853678d1e39d34640cf67f89ec`
- Body SHA-256: `7a6a60ddeefc50f1551fbf25db59aa2e1ae843af61b07ebaa3c5226475e4fbb9`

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

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `late_g_transition` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=8, ontology=1]
