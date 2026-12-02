# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-2bba836d122627d27572135cf6be45f14f885ce96f60fcd03fe6872bc8772cc3`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `78605082a0af8df1d7c00eba46a3aaac761514f069b4cba154d416d0c15bfd94`
- Inputs SHA-256: `e499ace6da0ba116b670390a7ccdd3a75492702e84c15c6c7908803c60fbbc73`
- Body SHA-256: `92ecd799a4aaafc11ca752ec48b7d74ab82f81570577c63d491381e0d72bbdd7`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=7, ontology=0]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=5, ontology=0]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=31829021313185018924447852023613393037095/12292700505018901992614407693472626638848 dimensionless (~2.589262))  [assumptions=18, ontology=1]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [early_cmb_gaussian,mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=50, ontology=2]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=8, ontology=0]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=6, ontology=0]
