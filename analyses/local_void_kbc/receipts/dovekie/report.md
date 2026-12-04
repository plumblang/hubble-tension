# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-eebfe8eeb5f13bdf2b123960574f4cd01a82c21473b6bf33ce800ffc00bddbd7`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `0235dc9686187c5c961f5f50cf6107455faa358f83b580f5f4bc12f543fedf11`
- Inputs SHA-256: `019a81221f9345f661b185e274047d8e01e7390fd88ce5ad09f6c5f0df37ad24`
- Body SHA-256: `d379b37e23343c229675fb2e7c3c5cdfd1b51df98dfa85e206a44238795408ea`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=12, candidate_assumptions=1, price=21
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=9, ontology=1]
