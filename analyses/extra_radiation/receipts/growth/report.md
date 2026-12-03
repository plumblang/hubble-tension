# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-7249a605fac5cb326f1825ab24c0fed74ca0055412fc4068f2476a5bfbf533d6`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `f53ab25478efca4210a370b3b13cf18a179af9f239b61df91986bfb22aab6144`
- Inputs SHA-256: `66232e40f5c522768086ce51ccea96c1d9881a9219aaf7ad416448965eaf0e91`
- Body SHA-256: `3a42b268dec349ebce558358dfc672b1dada06000824b6e0f1c354f5268f63b4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
