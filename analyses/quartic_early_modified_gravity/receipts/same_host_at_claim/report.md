# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-22ae59fe81fbfb792c116478f883ab4580dbcfa4356412fd81c6f32ac436bcb8`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `3e54c5fec39a09306c5c5003d18fe0d616268d5c8b5cf8a1811fa7d9db779a8d`
- Inputs SHA-256: `9fa7bcbf70b9d9f1e8044bffd5cd8c939c43cea046263516fd7f5d92b1cb8dfe`
- Body SHA-256: `d8b8833c3c7ade829a653897d792509d84c76e65b7eccfdc673cdbedc669a8d7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=0, candidate_assumptions=16, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: calibration.n4258_only

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=7, ontology=1]
