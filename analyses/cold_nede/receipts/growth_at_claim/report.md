# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-3c58eef1827a4800ccfe85250f807b34083cf2e8adb5f646b9686db79ecb63e1`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `641655643cf7b308626ed3ee51baabec69eb8fe7e3fbf753fe4c42081e090341`
- Inputs SHA-256: `797c2a5d58b0b3283936774153d4efcdb38fd73248049d12192d676072930a2b`
- Body SHA-256: `3ef40cad720b55afb72f1c24dce0e76fe055e43c1570f5573609b0bc19d45e42`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=3, candidate_assumptions=1, price=23
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
