# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-109b4d19c94f77c95edba7f05d02ec576ad0ac0b823df20676298ce8f9804d7d`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `7d88819812f877a81245feac0942b6c29fc04959e0630f1e75c4391cb4a87812`
- Inputs SHA-256: `f5452a376a21110ff4dd5a1991d94535b5e9525bf9850c110b8b548b45ed421a`
- Body SHA-256: `e415aeaef1f1014c10a674a1086346425803ea5a332b60364f8ac2779a13287c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=3, candidate_assumptions=13, price=21
- Also: `vacuous`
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
