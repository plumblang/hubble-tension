# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-51051bd52b58ca4f4e865c1240382be5aa5c7cd8dd02808c0af0ce83d42cbba8`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `9a48f95cc9cd8b11e2966e08c3d7f522203a7f89aed80753e682539f7d7bea1a`
- Inputs SHA-256: `4dbc544525028bf9ce6f4ce5fcb17a9c0991d74b433ae085b6b36cf78375718b`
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
