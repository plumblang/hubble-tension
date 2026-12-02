# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-621de5548ac0b9aa242c8ca6d7e8449b269d9e33e5df038fa2a62a8a6ffcd01e`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `e0c8b078c9a4ea45923f63f8b209fa3cd59acc6d2c93ca57b263fdf38f4c019b`
- Inputs SHA-256: `ce34be86e32aad45d5472d20eb59cca05606ab985d5f6fd2061d7ac004659f91`
- Body SHA-256: `9722f6868e3785e6799fe873f5a064379ec52d52c4e30e0ad0c3abe66d4fe66c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=20
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
