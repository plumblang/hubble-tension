# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-c851f454e4e3c94805a86bcc1c53669fd02165cca2fc9db4f1ec1daeed871dc9`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `5faf016bfa98c392ef2d8ea1265434d85e169c1d0129d6884f04fda4b85c34ce`
- Inputs SHA-256: `b9f38ba8a05e77368067de1b1890ceb7edb5c4b932de8dce3ac14deef91df9aa`
- Body SHA-256: `1f89ad7d5441b2ddbc4e175f8251c9fde4168c56c5b9f269617d439349aab949`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=86, dropped_assumptions=9, candidate_assumptions=6, price=98
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=12, ontology=1]
