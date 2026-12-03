# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-ec11b2470327dfec23aa0175936de931a0cf919a033b600bc15ad593cf946eff`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `b2fbd4b750fba7de32b520ae7442ebb8629b8ea7862aa62aedd7b8ef1c124f83`
- Inputs SHA-256: `ff23dcbc75f7c2aaf19dae1fc573cdec3bf920b189bc7e884ec09d32571bdc8b`
- Body SHA-256: `74af4c12d324fbad9a3b2337af5756890fa6029100ef26af4261b5be42711956`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=0, candidate_assumptions=1, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `quartic_early_modified_gravity` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=4, ontology=1]
