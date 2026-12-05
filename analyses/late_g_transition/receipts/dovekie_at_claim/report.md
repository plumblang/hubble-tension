# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-2872043407d0fdd43d131299f19fc590e7e814546b461e778df3c8117546fd2f`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `ef05c97121da551cd87fcf3ea9ab17e8b17e62aa7f1bdb9e9d034db14431d137`
- Inputs SHA-256: `35e8e1c372af6f365daa5433a96e97f4cf3a973ab5ce8acb436f91a1245b3dc1`
- Body SHA-256: `ecf93752f6585bf3b94a41b53eb662e9856e04328c8f949ccec1448e8ccd77bf`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=5, numeric_literals=2, dropped_assumptions=11, candidate_assumptions=5, price=18
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6807085701088949/281474976710656, 850885712636345/35184372088832] (~[24.183626, 24.183626]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=13, ontology=1]
