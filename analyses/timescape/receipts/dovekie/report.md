# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-1fb35fbbef6113b734b3999108f8964fd74f8d743e1f90e330bc5ae890286a28`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `a452120fa14430bd42a2f0559fc851f92d3582a6e2a608be8b3a5b21a4848931`
- Inputs SHA-256: `fe6db7b17f1597b2aa2b63bb4f20daedcc294873624f77dd28f9c339565d05cd`
- Body SHA-256: `15427b0e6b1ac909aaef45e313318da60b324cb677edbac29e1f7fe6d84a1bf4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=5, price=26
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7593936580811419/281474976710656, 3796968297139269/140737488355328] (~[26.979082, 26.979082]))  [assumptions=5, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
