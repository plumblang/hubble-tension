# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-c8ea97513c83a74d97f181c47c7a2f987e9ea16998aa74309a739105cca4a93f`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `ad7eb23da29d21a3a973770e67789fa22f48fd7273314168b8a3623de551ed20`
- Inputs SHA-256: `c36e6488e6edd891ef06749b08acd062e17c4257b0bd18fb7756d4cfd26d3703`
- Body SHA-256: `4a940732b53173b1fa3fb1d49cf802391478d6654850155e4665943491ff8f51`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=3, candidate_assumptions=1, price=32
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
