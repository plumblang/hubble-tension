# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-dc6292743cf9e95964d8b06495863fffbd5985431627dc4f1dfe54abbac1033d`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `9e1f660b89b26b273e89d83146c12611d2481cf28e570c2f74bc7cccc3e4aaef`
- Inputs SHA-256: `7e868f8c833a310267f79a190c7e8613478b21949197c6abdd2826cce2722001`
- Body SHA-256: `fe37350ce376364bb3d375706a6df64c0c344319097be6e96b97aa45c47a6fe0`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=11, candidate_assumptions=12, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 3 |
| `unassessed` | 2 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=7475212439799221456847767275977568897/1329227995784915872903807060280344576 dimensionless (~5.623725))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=5167318989486211117917005713624783124930587/348449143727040986586495598010130648530944 dimensionless (~14.829478))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=37, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::sn_shape UNASSESSED(NoApplicableChecker)  [assumptions=13, ontology=2]
