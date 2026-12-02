# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-4ab0f704f0a226ec3eb399bc16222b9939a9d7c63f1b3ebf6441aa7359c0d2bd`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `7b7dafc8b8fc2036e5c88ad1d8ede0a50f807cf9e91282419979a825fafe21ab`
- Inputs SHA-256: `1e77e8f5aca1f54c8ceffe021c67d691fa9b5b68d38d2e2c80357489bafda26d`
- Body SHA-256: `c12242170509b93abf2d680f792176492729c1c2da8bbe2b93b0a0c1f7519d9d`

## Audit Summary

- Status: `unresolved`
- Next Action: `supply_witness`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=3, price=7

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `compared` | 6 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=31829021313185018924447852023613393037095/12292700505018901992614407693472626638848 dimensionless (~2.589262))  [assumptions=19, ontology=2]
  - std.cosmology.hubble_backbone::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=55, ontology=3]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=43369030201468251590582923698718416261168702121611/9472713322195641492100319060956973444267987959808 dimensionless (~4.578311))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[8426370076063103/281474976710656, 8426370076064893/281474976710656] (~[29.93648, 29.93648]))  [assumptions=7, ontology=1]
