# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-49e2d37776ce21964e84436778d86f941d4a7b267d2b8fced6a7a59174c88872`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `c73315c5f759d49c54271f412206ebee343c62d275f3859479e91dd13ab6e6f5`
- Inputs SHA-256: `2626f178f6f5a91ba2ca789132b43ec01b77411237ee58a474eab0e6d3b28f34`
- Body SHA-256: `c9831ac878930fee4a651c3b07c81d06e3a0e731fdd25439d7530724f17bfc44`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=6, candidate_assumptions=5, price=14
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 2 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6529559205537521/281474976710656, 1632389801384833/70368744177664] (~[23.197654, 23.197654]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint BLOCKED(UnknownDatasetDependence): `des_dovekie_split_sn` and `shoes_2022_mb_marginal` both read the opaque lineage tag `benchmark.sn2001ah_event`, so the joint comparison would count it twice  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
