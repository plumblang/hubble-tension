# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-f2b972b29c116b07ba7e970f136692991dbc8659235cd917267c844c6806af31`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `b08862c2d7dfb894b65adbdffa8be89744ee93ff2bc20c0811559eceab003604`
- Inputs SHA-256: `2b0175985aa876e547264190a7c87f550d53a757771c7bcce22a45876a576080`
- Body SHA-256: `842b9eddfb210ccae1df4e4d084dcf28dec2caf3dbad6e9bca950fd5c0498d59`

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
