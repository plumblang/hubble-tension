# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-06609a2f977e7bfb73898c0b4221eafaede23b687b1f03ab3a62e7c5885c7fb1`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `29fef3ecd4eb6053f43af3e41613c96734ea4d04e2934acdbea7291c0eca0a28`
- Inputs SHA-256: `0b77a63d3e1edb1993262ab5b5ee376e9ff4e8151436deb607cd8f43102a9033`
- Body SHA-256: `6c7553591035ace3e633e38db4bdb7bc963c9885f2c54269d0067d8865f7f2ba`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=5, numeric_literals=2, dropped_assumptions=11, candidate_assumptions=5, price=18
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[1657202743730465/70368744177664, 6628810974923641/281474976710656] (~[23.550267, 23.550267]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=1]
