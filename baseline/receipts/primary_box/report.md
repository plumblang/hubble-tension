# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-4e2a660458a8220f6af39f3ee5c59e1865c4fde3dabf620933a1413d33d9e92f`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `e91e7b0d17838795a21710c7c7ed6197e83c0ac8ecf7af714caf7bc10b721ed2`
- Inputs SHA-256: `4646682c2f690d5ab1757e471a9296b49d61108c82436ce6ede2c9525d3dac15`
- Body SHA-256: `ffd68f915b16c450581f327bda423906bb36af598f64981e7e0877dbda089742`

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
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [early_cmb_gaussian,mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=51, ontology=2]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=5, ontology=0]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=8, ontology=0]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=6, ontology=0]
