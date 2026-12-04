# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-028bc43072b4d874680aa2c78d9f4a410e3c05dcb5762178fb4deff7131a3198`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `91724ccd03a13ada186b4cc3f80202c83730de2cbb82287b81b8e734dbd33a27`
- Inputs SHA-256: `f7a10be6cc77e3d5731ffbeb19a141360b24b7321f998ce00079eeb0c2db948d`
- Body SHA-256: `dccda306627db6b4fedefe35212605be4785deeeb1eb22ae4698db4c4300f69a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=3, candidate_assumptions=15, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=2]
