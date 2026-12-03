# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-eb639bdd1aea489af6bab1a475f4a3e74d398b92ff09e69b0e8a200c57e14ac4`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `a2533117a3e9645b06803166daf9a7774b3e6beb933f6351ee11ab83c691f68c`
- Inputs SHA-256: `36cea51972c5ebc1d8feff6a859cee4bcca7b9177695cc98ad768316c3704ce0`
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
