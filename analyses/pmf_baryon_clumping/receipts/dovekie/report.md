# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-ec190a6f2289672cada5d9492e4d9e19e2e6ee1fe3c956d5051335700727f3c2`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `0d2e5d1045d3179f8f6d2fa7188dded9a738e215f416b9bfaff162943ab2eca4`
- Inputs SHA-256: `8aadc2eaf8c940e21746c6de3cb8dcbde934488cd4e29ab5ee07d3eadbbaf9ef`
- Body SHA-256: `2f96d11982e383bd4eba1749e417c1a612157b39bffc08f86d3cb924d39d5dd2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=31, dropped_assumptions=6, candidate_assumptions=5, price=39
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
