# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-ae4c05d30f2642bac7f6a89dbc60a4668872b224870dada6fa5eaeed50e09849`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `2cbc5a6804fa556bdd68cd7fa328d6cc8de33abbd1f3791bdb6c8a7b89b8c2e2`
- Inputs SHA-256: `20bf322eae1fd1d4e4a5a9dcb7ef88933602d37d28198fed9ab09c917118ebe8`
- Body SHA-256: `860ca1520b3ecbf65a351f5127be6c2d8d0ea3e7df7f9503e57b65a2d68c59ce`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=35, dropped_assumptions=10, candidate_assumptions=7, price=45
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=284455441271017780711262943165392416127/170141183460469231731687303715884105728 dimensionless (~1.671879))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=560347062961164647719015395556423901628315/87112285931760246646623899502532662132736 dimensionless (~6.432469))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2=68903681829848564266189090263049352586479673123539836609/9000000000000000000000000000000000000000000000000000000 dimensionless (~7.655965))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=64, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=11966347453778754598671398530263395935822595529769/41247458319202240562584464517090409441461377433600 dimensionless (~0.290111))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4903394846687443/140737488355328, 2451697423344185/70368744177664] (~[34.840716, 34.840716]))  [assumptions=10, ontology=1]
