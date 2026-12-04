# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-7df26cf48b0520b8a2ff98f26cd4891f580fc3beba23d6b1520cd2eca047356f`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `45a2b8b415ee98e84cfdc52f1376eaef5ceeb040e2c4dca3ce8310604177b5b3`
- Inputs SHA-256: `8b5028cb56fe1282ab38795b39e7ad4d73ac4a880cc3ee7ab338be8c1d8b7340`
- Body SHA-256: `f98cf8b17ab8c0b62be33af30695497a44b62eba880e2fba4ae2f86bdda0c087`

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

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `quartic_early_modified_gravity` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=7, ontology=1]
