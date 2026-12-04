# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-d69085d9b10aa85b89069f164ce1f07055d012e3df2fa0d513aa0c47048c473f`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `056d7ec35102f14ed473caa28555c5fa5e7a793095d86c8b50e768994e5bd69b`
- Inputs SHA-256: `e68de286baa10fdc40258fb5489468e488afd79a4b352e7888fe709bbfea1196`
- Body SHA-256: `540a3c640c694d6705066e681b72f7368dc45eb4da59f40a6e2001bb92ef71b9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=10, candidate_assumptions=3, price=24
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, boundary_redshift, central_contrast, delay, little_h, matter_h2
- Unsatisfied Conditioning: calibration.dovekie_split, calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
