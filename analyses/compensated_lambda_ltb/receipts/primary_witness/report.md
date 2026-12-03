# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-04f9440d24a417438a7cd54e3e63443db6762c5f029a6ca7a46cdfe459c18193`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `09f2fb31bdb5c731b33e3bb23998474995a73c9b3e1ef8524a7bfccf007a3d42`
- Inputs SHA-256: `cd4cac416742e41c0d531a3b6c0bb82718ce4a703eebc8fda68727f8e0b6fa6b`
- Body SHA-256: `4f1854cb242b6f45fce056f145c06fd233396338683ab763f3cec5852c78c983`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=21, dropped_assumptions=12, candidate_assumptions=14, price=36
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: calibration.pantheon_disjoint, regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 3 |
| `compared` | 6 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=256932407703353610705584855915718080033/680564733841876926926749214863536422912 dimensionless (~0.377528))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2183105090504766015467065465387392125156067/348449143727040986586495598010130648530944 dimensionless (~6.265204))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=986236508183151292653129457979144657733154296875/274031556999544297163190906134303066185487351808 dimensionless (~3.598989))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[30099618292000747705/4611686018427387904, 144140542273127509637/18446744073709551616] (~[6.526814, 7.813874]))  [assumptions=55, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=586030722568637532464327368974646625037811975889689/2641086785383393175059623293624043730885635383364100 dimensionless (~0.22189))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=10, ontology=1]
