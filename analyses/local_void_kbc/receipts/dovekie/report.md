# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-323b20f5974ab82cc60c5514c27a075596fd2390e4cc21550cad71fcd4dd1926`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `a2533117a3e9645b06803166daf9a7774b3e6beb933f6351ee11ab83c691f68c`
- Inputs SHA-256: `4cc379c663586ac9b173056a83f8e3b508494d6b56a6c3e23b54dbd722999cc8`
- Body SHA-256: `0013866817d2698b206da24929d9ebcbcd4b9b72b0102f0b538274ae27a62c84`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=11, candidate_assumptions=1, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.dovekie_split, calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=9, ontology=1]
