# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-85ae48f957a63779c3b8489f87c2379398bfec1a52d9f6d43b99bd7e814fd611`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `8d5fd1f6f3977f8ca7e679b8637232b8e3f92e0dfdb93a76bfa86f6cf31c8711`
- Inputs SHA-256: `74fad718e6da27a991e5d10433a8d895ade7853f21e446fec0cfada638fead5b`
- Body SHA-256: `3a0df8ac77e3e05918f5eb825aff7eb482e60629b60b9215f9b9ef3679fcd63f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=11, candidate_assumptions=1, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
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
