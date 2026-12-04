# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-cb1dc1c90ac2499d6570a009022358cdf972003d738b68fa9bb51a6933cd730c`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `aed89e9c1d7cf729ccfc1858a6005084cbaf47f627e33c9ddfc0861146ecf16c`
- Inputs SHA-256: `b7f73ce2167300ff5ad593a10c5d7643c4bcfac868f4de218b97a60db70db418`
- Body SHA-256: `69985aef0caba400e233410902c08a5bf81b770471a46315b4868057721da62a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=15
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02269756303`, `cdm = 0.1199036898`, `little_h = 0.6949951035`, `mass_ratio = 1.007901667`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
