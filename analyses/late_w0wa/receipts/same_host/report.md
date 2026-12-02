# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-32ea041c45f09e8501fffaa21cad07810070e548c90a32a1e52daccbe4258acd`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `b3301900f2d15b42a479d0ac2ef49b51a57fb3151c9766fe05b9262ee6a0a3c0`
- Inputs SHA-256: `9251f84d679b0d0641481884bb8edf69fc8d77691bf84a354f4161969374464b`
- Body SHA-256: `e65ef0fec4688a8081a09c2172dcae44fc1b9828df341353f6b94bcab62eb882`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=7, numeric_literals=190, dropped_assumptions=0, candidate_assumptions=1, price=197
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, delay, little_h, w0, wa

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `late_w0wa` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=4, ontology=1]
