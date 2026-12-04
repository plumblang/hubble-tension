# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-472869fa0e8d6db0b5f35e8e37ef348e4f66db5a28a16f1e0ee50df7c41d4fd4`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `27e8bb926db01e92a52e315d245a08ae6b84f658d0bb52449b21ba08df5bb947`
- Inputs SHA-256: `12beb614016bd3d5edfbe0d345d461135b5b7ac2e849f6cbfca32b52a15ac78e`
- Body SHA-256: `6cda3c2b95bf34196256a987dfbbe7df063dcbadfd25edd24f300a26f67615f8`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=7, numeric_literals=11, dropped_assumptions=10, candidate_assumptions=12, price=28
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
