# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-7f96412f8a40addc1cedf1d6cb688d99d68d996d9c71e0095170a7350ce0a56e`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `cbe4b46c7bfbc0e85120097bdd10632ed5d16fc9e7ced1b009883c92f55c5713`
- Inputs SHA-256: `d1a3c3d4d8166ce2892fd7d81dc58ddd42dc48ffa8c77ca0c84b298c895ae038`
- Body SHA-256: `88ab81372a118adac146771a235a1c880e873f2dc86918e6bd72b6ec3284f3e9`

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
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=5167318989486211117916995339363176515483291/348449143727040986586495598010130648530944 dimensionless (~14.829478))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::deuterium BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.deuterium_ratio`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion::global_joint UNASSESSED(NoApplicableChecker)  [assumptions=38, ontology=2]
  - std.cosmology.expansion::helium  BLOCKED(MissingBridge): no prediction maps theory `late_w0wa_prior` onto role `bbn.helium_mass_fraction`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::sn_shape UNASSESSED(NoApplicableChecker)  [assumptions=13, ontology=2]
