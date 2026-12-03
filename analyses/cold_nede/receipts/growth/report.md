# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-e8f1b4aa2d32cde41d9f99cfc077b5e1b8af3675dd7a765e03895543260ab7ce`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `955c31dda10abae26089139771c94b9962876447ca7913257e49b4ae01e29903`
- Inputs SHA-256: `cc0261c39edf504fe4f1fe590bf416283e781d63700c7020caedf3928f740021`
- Body SHA-256: `7a100c9b2bf2813456b21645f5cf6695600708fe4c7098b1406ac29dd7310a76`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=3, candidate_assumptions=1, price=20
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
