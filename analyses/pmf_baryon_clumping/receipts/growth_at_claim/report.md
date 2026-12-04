# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-c149e5b1fa88ae1690cc3af2a384b366ff1e132fd929dd0f446386f6167f1fa6`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `f374774992589c0fd67e6e095823a86654d85c0ac34d036ece6b7ac8cad60cc8`
- Inputs SHA-256: `88f186733d3eb8f63c045f34f14c9b75bd6a16f123481b1286d9903e3698945a`
- Body SHA-256: `2c26c050490c7c9d84b78f05053a5b6c334adb69387198319e67d9bc710a3063`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=3, candidate_assumptions=1, price=35
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02279`, `bc = 0.14199`, `little_h = 0.6993`, `pmf = 9.6e-16 T`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
