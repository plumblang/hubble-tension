# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-f1c9d22ed4b500b13f0fc99c59ed326727c1ef7bb2b7e75c7f4b0cc74e5ddc6e`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `9a48f95cc9cd8b11e2966e08c3d7f522203a7f89aed80753e682539f7d7bea1a`
- Inputs SHA-256: `8e105ca71ff979dda172cc020eb383b5035a9f82ad2d59b24162d10832c45909`
- Body SHA-256: `81ee2e7444f2faa357aff0b5ae79f9202c51a2cea3fe5baac854f8fd41b2609d`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=5, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=5
- Limits Exceeded: limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, delay, little_h

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.hubble_companion_same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `baseline_lcdm` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=3, ontology=0]
