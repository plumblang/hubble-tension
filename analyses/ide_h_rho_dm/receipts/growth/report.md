# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-da2789ad2e5b1882a5c51d11a754da2acb0d3466ab41bec7669ea380136ba04d`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `695d4d419c93a4e63f803a0e58a9428254c70eb2f10ead22cced707b128f83e6`
- Inputs SHA-256: `dcd9118eb18a404de8e3f05069163964bd96ee38a1b7c153cc6734e0f8068083`
- Body SHA-256: `b3ab7cca794ff5b6e4174d29b344fc5c214411f3639d67139012f9c6fece937a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=2, price=91
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, delta0, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=1]
