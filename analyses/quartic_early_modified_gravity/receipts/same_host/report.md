# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-8662f8fde0854c8abd866f87c91eea59852bfcd85c6113a3e77b507231b51463`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `43dbf0f53476cd43e8a778b2514ca85d52d1d9bc4cb3812dee7a290451ef678e`
- Inputs SHA-256: `8e3af03c8cd018066faf9f0dbe397fc10368bd3bde1c8450ea10d06093357df3`
- Body SHA-256: `b9e3a62b53f382bbffb72fef00304e7b3f26c431dfc9fbe69a8bb8e5efcfcfda`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=0, candidate_assumptions=2, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass
- Unsatisfied Conditioning: calibration.n4258_only

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=7, ontology=1]
