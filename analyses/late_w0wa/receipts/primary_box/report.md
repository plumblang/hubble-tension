# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-eae26e0583321a52d6ab87f1284dee600e750b1ddcec0fc46592e70cc699ed36`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `4cd36f5c56c0af0b3cc8994e9c2387c4a6e16031e0e558b72ae850dbafe6dc0f`
- Inputs SHA-256: `8dedc3f934974648276c27e033c6e9aff7115b6e297c695fd863d071631df8a1`
- Body SHA-256: `de3dcc7aa71cbf9642fadd6003bc41f7a2b96e6dcd797a8ca76cc7055a7f534c`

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
| `compared` | 5 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=7475212439799221456847767275977568897/1329227995784915872903807060280344576 dimensionless (~5.623725))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=5167318989486211117916995339363176515483291/348449143727040986586495598010130648530944 dimensionless (~14.829478))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[132720231985831079783/2305843009213693952, 1061761855886648638267/18446744073709551616] (~[57.558226, 57.558226]))  [assumptions=46, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[283188124960461/8796093022208, 4531009999368407/140737488355328] (~[32.194762, 32.194762]))  [assumptions=13, ontology=2]
