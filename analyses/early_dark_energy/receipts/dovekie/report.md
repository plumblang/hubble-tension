# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-fa4759fa66ff70ce1f8796ebdcbe89f8f161d3712542731678b1bc1e45b56d1f`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `c6d4f20946a623b53899f459821c53fde9c1e771c6d1d1669d5c381619a78c50`
- Inputs SHA-256: `b3de3117254a2a63495bf917d9e1bdb31d8fc741e3ec6dff92334649d17d3be6`
- Body SHA-256: `89a5687e767457bf1aa3c8a931b6c8791046b7f2f7b962b16d8e6ddd59520287`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=20
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 2 |
| `compared` | 2 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint BLOCKED(UnknownDatasetDependence): `des_dovekie_split_sn` and `shoes_2022_mb_marginal` both read the opaque lineage tag `benchmark.sn2001ah_event`, so the joint comparison would count it twice  [assumptions=19, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=9, ontology=1]
