# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-b1ae047f784f2b6ec42a2303e8a3e76e713e3db3fc95699e5341d65c4c8d5da4`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `40a4f1a91f8224051d5c6373fc6c4b67fa00fdaf7ef5556259a8769a2ff8cdad`
- Inputs SHA-256: `072a6335cbbd20f8b49b88b65eef3d628ae8e5e90393aaf0e63716ed6cb7c47d`
- Body SHA-256: `cf0e4418d196d790b03a57154f49920dda2ce27d98e731a898839fca7ca12f45`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=5

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `cepheid_crowding` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=3, ontology=0]
