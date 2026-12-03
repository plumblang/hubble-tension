# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-35d6bc7216ee8c63c1aa55e9e298d09625f216f9c83b0c88346c6e9843c70111`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `ff45422cf8b8fee314f4ad461e175772173b1006cc45ebd3b2fac1318e42f818`
- Inputs SHA-256: `2336d76ce49383aaa44d81bdf267b06d8a5e4093bb75c65f48c4a75ddb9b5a56`
- Body SHA-256: `d306204f4c0e68d7f343a54697b65c76ee96154c010f4be77f3898bfef2c31e1`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=4, dropped_assumptions=3, candidate_assumptions=3, price=8
- Also: `uncovered`, `unresolved`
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
