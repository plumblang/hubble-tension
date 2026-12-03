# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-4127db7ad637570b1b94914feaa3c08e0725762c7368032b93d432f525c31625`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `e93b2f8df777d482dfc0fc08b8509c90c8fce5290dd5ce05fa0521e401b27261`
- Inputs SHA-256: `3d6c5b3914ef57fa3a248b3edef6ad819c939b19284d8c8c13ac5d4a9d5aa0a8`
- Body SHA-256: `5ccff1c98ae74292e73d8954d58528ea5fcf3f7b305086e43ee153ae487e936e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=5, numeric_literals=2, dropped_assumptions=10, candidate_assumptions=4, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[1657202743730465/70368744177664, 6628810974923641/281474976710656] (~[23.550267, 23.550267]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=1]
