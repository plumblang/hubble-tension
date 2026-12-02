# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-3edd3dadc2026db105fc23e3e258bdf97158cbc5f7ca809e82ea420b5741eb3a`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `5b14b2abed513a66eade290e2c23302b88c8035717a683b568e8fc94e73fc757`
- Inputs SHA-256: `3adb8cde7c5d5e59c66338e3aa0314f291114649e2a62bf15c1b68a53c57f43c`
- Body SHA-256: `2a7c421800ad27a3c4e6e454386138f02a7e73aaf7f7140f313becf9507958ca`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=4, dropped_assumptions=3, candidate_assumptions=3, price=8
- Unsatisfied Conditioning: calibration.shoes_2022_baseline

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `conflict` | 1 |
| `unresolved` | 2 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 15674255518604573138372610031264634649509990650256163657/625217673041266174692277275085766639049411838301175808  [assumptions=13, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=0]
