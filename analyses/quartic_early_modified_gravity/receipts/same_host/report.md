# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-b5a5cb16379f8912c2996acd698593ddd68973ed3076bb03338707bd1ef20fc6`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `b2fbd4b750fba7de32b520ae7442ebb8629b8ea7862aa62aedd7b8ef1c124f83`
- Inputs SHA-256: `feb99e00fc42d03deb12e751b94b492ba081b3c713f02d1ec86c0477f69ddc1b`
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
