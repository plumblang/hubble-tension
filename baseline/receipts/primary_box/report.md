# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-75895ae8a1dd4b1a123c6e00746ce47082752eac165cbe006693f581475e10d0`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `51b6c59e6248cc588cbe5d1d1e1990136f2773f33b38b32edc7a09cf4e804685`
- Inputs SHA-256: `b752030a6a52ee6aede5c10fb21c1943c15cb8903ac2f1516c5a63a70c9b0316`
- Body SHA-256: `640dd37f344827466133428266bbd157d232fc499adcb92e3b9cb22a3753d7e8`

## Audit Summary

- Status: `unresolved`
- Next Action: `supply_witness`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `compared` | 6 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=7, ontology=0]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=5, ontology=0]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=31829021313185018924447852023613393037095/12292700505018901992614407693472626638848 dimensionless (~2.589262))  [assumptions=18, ontology=1]
  - std.cosmology.hubble_backbone::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=52, ontology=2]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=12419984770062795762526808085765151109318727636431813/2220167184889603474711012279911790651000309678080000 dimensionless (~5.594166))  [assumptions=10, ontology=0]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[8426370076063103/281474976710656, 8426370076064893/281474976710656] (~[29.93648, 29.93648]))  [assumptions=6, ontology=0]
