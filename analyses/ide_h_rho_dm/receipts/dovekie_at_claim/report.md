# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-f33cd9b0110a42851b8112549fce07a316c6ba1077ed5c6c775f0dff627b0905`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `789882137be66a715acc62f147332c96e9d9dd6fbb7fabfebaa7294211aba6b2`
- Inputs SHA-256: `84d883e499cb215f5d209cc38d184bfebbab01e6547a110b9d6fa27ef9b9a120`
- Body SHA-256: `514d38b654d9539a21d0026649502753c32760d358870ae321a20cc9c9092d2a`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=7, numeric_literals=82, dropped_assumptions=10, candidate_assumptions=10, price=99
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02236`, `cdm = 0.11722`, `delta0 = -0.00050`, `little_h = 0.6856`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=16, ontology=1]
