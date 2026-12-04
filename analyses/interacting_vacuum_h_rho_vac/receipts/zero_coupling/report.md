# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-13814e39b3709503bad09a6c906cac4544e0efea282163ec650ab6a694bd78ae`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `6ec79d289cc023f679709dfd3b122a3b16beedd6ae40c47df08f385fee0c34de`
- Inputs SHA-256: `5d3f098536b27981b2bec6921b0b2bd1055067d25701a27db58ccd195494503e`
- Body SHA-256: `ba7b7138de51a9e3b4b98862cfcd0cba1daecbd9575d17ad8cfe7debe1ce3559`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=6, numeric_literals=193, dropped_assumptions=11, candidate_assumptions=12, price=210
- Also: `uncovered`, `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02237`, `bc = 0.14237`, `beta = 0`, `little_h = 0.6732`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=185852266039341496084979611165314210991/1361129467683753853853498429727072845824 dimensionless (~0.136543))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=270176186969150947698491627152952953061175/43556142965880123323311949751266331066368 dimensionless (~6.202941))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=18276380476253781328848193244726071594532607808225/13153514735978126263833163494446547176903392886784 dimensionless (~1.389467))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=55, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=9973083183447349735886977444152600046024438242503209/42240106472775199221694699998461102220948276290220100 dimensionless (~0.236105))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=19, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4281642748183883/140737488355328, 1070410687046193/35184372088832] (~[30.422902, 30.422902]))  [assumptions=12, ontology=2]
