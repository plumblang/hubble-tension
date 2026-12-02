# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-e208373f831c50788193cb013ce3c66d1c6ad021713b250c7b75216e514c0047`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `2b65b423672caf7215b008f7d201fab96ae5f80f566004193be590121a04d006`
- Inputs SHA-256: `48cbcaa220c5557f1754a6c2f668b4fa65674f96d7a55a94f529355c13db7974`
- Body SHA-256: `a8c826a1c14dcbfdbdcfa33c974233fe3a8e533a5d5d93e361ccfa126e43a3c3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=20, dropped_assumptions=6, candidate_assumptions=6, price=27
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 2 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548176600891709/281474976710656, 3774088300446805/140737488355328] (~[26.81651, 26.81651]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint BLOCKED(UnknownDatasetDependence): `des_dovekie_split_sn` and `shoes_2022_mb_marginal` both read the opaque lineage tag `benchmark.sn2001ah_event`, so the joint comparison would count it twice  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=10, ontology=1]
