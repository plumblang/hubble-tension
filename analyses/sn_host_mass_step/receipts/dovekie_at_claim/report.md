# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-4e71701888441ed3e1c79f0540d5e2dabc72c4d07f80cab767271469d508c89c`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `ea197349657b400f0185d94b786608554088f93baf406d7c6beec2f5677d36cb`
- Inputs SHA-256: `9ed0443d643f02704a9ea5b0f90211125439b3f24fa5288d462fc47c5d953301`
- Body SHA-256: `442a0adda83244f6d11b16e42e0d3bee39fb7e5678f5e46311ac7ca08f4388ff`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=3, candidate_assumptions=3, price=7
- Also: `uncovered`, `unresolved`
- Unsatisfied Conditioning: calibration.shoes_2022_baseline
- Fixed Parameters: `little_h = 0.73264`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `conflict` | 1 |
| `unresolved` | 2 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 266590790974525329952912107535649041823/10633823966279326983230456482242756608  [assumptions=14, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=22, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=0]
