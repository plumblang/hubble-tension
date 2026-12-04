# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-b369b689265136d37bd9bea582268efff8bd756ce7ea7aebbdea0df015b3b832`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `2e23a33d5754e1827f3a2fc99b577a79f9668d7cb3f5bfe0ac9e5590dbf00ea0`
- Inputs SHA-256: `9689ac54f0ee066085a9e29c757963e0f84c5c4d52beea76194ab737cd670b8b`
- Body SHA-256: `e0dc63419c52c131ac52acc48e0e73c34137cef340c1af8529465837cf2a108d`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=7, numeric_literals=11, dropped_assumptions=9, candidate_assumptions=5, price=27
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: clumping, delay
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=15, ontology=1]
