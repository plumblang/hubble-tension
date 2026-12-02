# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-0c8823020e186467ac3eb6564406ceefeaf8e22c02901e8cbb4629e8cc95596d`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `6f92f31c80a1e762c0b0191546c6834a50675019fc63b85b4bc7dbbd7147dcb8`
- Inputs SHA-256: `138402c5d9414e21cf0c49ad932187e6e362fb1cb2ebfef2d4f76a2bf19eee8e`
- Body SHA-256: `3cb1172f962120f3888222b6e27daa1482a8208fecc04c6c11e833bea4a21bb4`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `conflict` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=7, ontology=0]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=5, ontology=0]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=130780676152973071648654721662122366998291015625/22835963083295358096932575511191922182123945984 dimensionless (~5.726961))  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [early_cmb_gaussian,mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=51, ontology=2]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=4, ontology=0]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=8, ontology=0]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=6, ontology=0]
