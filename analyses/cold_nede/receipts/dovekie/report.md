# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-1d731107f2f3f57b19fc465213277563cb105c48ef7e3abc9281b7e6b6b37b44`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `a81c0ba2914fae873f599363e791da2ad0f6c46c7323efe7c2e6435610e0288b`
- Inputs SHA-256: `ec4d347db544a52b3b31d4ee38f73360741879e882644e2a4a414e0014705f20`
- Body SHA-256: `47ca6cc5319102ffe8bcb56af537e4f166b19ca380996f4171aace85a4efe762`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=6, price=24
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
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 6563353599720075/281474976710656] (~[23.317716, 23.317716]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint BLOCKED(UnknownDatasetDependence): `des_dovekie_split_sn` and `shoes_2022_mb_marginal` both read the opaque lineage tag `benchmark.sn2001ah_event`, so the joint comparison would count it twice  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=10, ontology=1]
