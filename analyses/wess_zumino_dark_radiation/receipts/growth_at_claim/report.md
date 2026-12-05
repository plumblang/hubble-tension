# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-a922e37b192b258874bc7241dd28f53de078914ab96a7aaa34ffb2932ed9bf54`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `14d948b1656a2ba083b8737f2f08dca82858519155fbe0f380fa2f2751110ff0`
- Inputs SHA-256: `a7674776f67ad817c8026be23b7d4dfaa615a48910284610461c01fd7f9538b3`
- Body SHA-256: `ba461554bd1aba3e5f8d0d6f0c9c6d9389b0ddcebb65df22d2615a95f86a2be9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=3, candidate_assumptions=15, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=9, ontology=2]
