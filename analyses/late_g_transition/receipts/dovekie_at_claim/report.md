# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-8bfcc2724ce8d1e7d1a41dc47a0db11f0e07d10022d8042296c0b91d9873d9f6`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `8aa546107ca9f5e205bd9b719592c6943d2944077ee681a362ebe684adefdfb1`
- Inputs SHA-256: `faaf18147947db14bb6ff4f0b9cf40f6df253791cf302d8ae7808dec1751a431`
- Body SHA-256: `c195a06e88cc7477cccb38d10ab2afdd29ea228a656eb7fd818f4522682bdcdf`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=5, numeric_literals=2, dropped_assumptions=10, candidate_assumptions=4, price=17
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
