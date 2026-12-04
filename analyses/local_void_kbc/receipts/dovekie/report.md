# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-0e78e403ff25c951932c66e1471572183879cb032f862b4fd4bc98e828f4cb20`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `6523065e0c98e7acc692c53fe5b15d953d48df2da9ae9c23691dd8690cee09fa`
- Inputs SHA-256: `743c07b536c13a83a19218218a92b8239b304cb8b660c041ce2204724dd63f7c`
- Body SHA-256: `0e5e76935cc38515a3c378a43c14a085b75ade0cb7863da14ab3a4a683cfab76`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=9, ontology=1]
