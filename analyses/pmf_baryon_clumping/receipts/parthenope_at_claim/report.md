# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-a07d7f2651b0238a85df243593c22339a18384eaf3babefbd86bb85c61f776a3`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `8d553728975ec87177b4c40218c53ae98884d1129b446304c10df0a968225de9`
- Inputs SHA-256: `b61f640ff2b415fb5c065b321bdbb998c5923809387a097deb57eef6683d038a`
- Body SHA-256: `d60e72e68d08d0b92caf1ebe68379323d4cda9b26e48c82650351cf47fd33754`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=10, candidate_assumptions=7, price=42
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02279`, `bc = 0.14199`, `little_h = 0.6993`, `pmf = 9.6e-16 T`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=284455441271017780711262943165392416127/170141183460469231731687303715884105728 dimensionless (~1.671879))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=560347062961164647719015395556423901628315/87112285931760246646623899502532662132736 dimensionless (~6.432469))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2=68903681829848564266189090263049352586479673123539836609/9000000000000000000000000000000000000000000000000000000 dimensionless (~7.655965))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=65, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=11966347453778754598671398530263395935822595529769/41247458319202240562584464517090409441461377433600 dimensionless (~0.290111))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4903394846687443/140737488355328, 2451697423344185/70368744177664] (~[34.840716, 34.840716]))  [assumptions=10, ontology=1]
