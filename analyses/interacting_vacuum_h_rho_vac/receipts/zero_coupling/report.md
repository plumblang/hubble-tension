# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-2b35d7f3e6317bda85f3ca6e3d6eb8042ade4e9a3e9569a855127d6530357463`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `8cdb217a0b7ac1d842cab12d97e6764a8ec62f7bf0939d6091a3d4493f4294c9`
- Inputs SHA-256: `e7a7ea812ab08524adcf11df71f5d45b16b1bba9ef4b5d49fcc2f5c2e20fba29`
- Body SHA-256: `d2c1ae07dc784bf731fcf70b9ae45504b0ef6593a16b5e34b3da9379282bba98`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=196, dropped_assumptions=11, candidate_assumptions=12, price=209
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=92926133019670748042489806054675771939/680564733841876926926749214863536422912 dimensionless (~0.136543))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=270176186969150947698491627152952953061175/43556142965880123323311949751266331066368 dimensionless (~6.202941))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=18276380476253781328848193244726071594532607808225/13153514735978126263833163494446547176903392886784 dimensionless (~1.389467))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=41, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=9973083183447349735886977444152600046024438242503209/42240106472775199221694699998461102220948276290220100 dimensionless (~0.236105))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4281642748183883/140737488355328, 1070410687046193/35184372088832] (~[30.422902, 30.422902]))  [assumptions=11, ontology=2]
