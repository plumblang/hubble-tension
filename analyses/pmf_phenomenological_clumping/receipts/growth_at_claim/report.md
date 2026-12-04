# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-97a3275a1b07678241bc343aca36cf233868167f90326b30789fa63830a055bc`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `2020e6a76165bae38146e22777426e3d227ea42cba5ceed9b2b0be74fa4d654c`
- Inputs SHA-256: `e2cb4c649f53dc654167fac0d2f22c1332b01b23e867c41b196fb820f984e91e`
- Body SHA-256: `c4f28eaa011fafc36a6e0bd476ee6fde3d01eb7304701aec2255805cf8b4bde7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=11, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
