# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-cf923591c6a8500a12ad17672e4dcc391f1a81cb97e38bf136f2e66295b8d370`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `d6424492669ce9ffc966f5b5ac35064d8602c65b96ec15dec7bf54fc6ba87b65`
- Inputs SHA-256: `3299d27a5e8c01bf023a009da050cd02532160a6f30d3e48d8ffcbdf35ee0a78`
- Body SHA-256: `ff527e3994bf39f611ccb1169fc6b1058751fdb61e77237574ac5eae20eb1cb3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=15, candidate_assumptions=8, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: boundary_redshift, central_contrast
- Unsatisfied Conditioning: calibration.cc_bc03, calibration.pantheon_disjoint, ontology.cold_dark_matter, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 5 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=364503713983731240563979503968220155145/340282366920938463463374607431768211456 dimensionless (~1.07118))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::clocks  BLOCKED(IncompatibleConditioning): `moresco_2020_cc15` is conditioned on `differential_clock` requiring `calibration.cc_bc03`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[9252441482063592155/18446744073709551616, 25689813029291045249/18446744073709551616] (~[0.501576, 1.392648]))  [assumptions=27, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=3, ontology=1]
