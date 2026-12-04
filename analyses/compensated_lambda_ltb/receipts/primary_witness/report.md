# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-cfc363f6fedb0b755335ff4c485a8e9639af6a6103b2dc0e7190f4ccd45566db`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `e3b472728e74c0ba529ba82f2b40e705e4192eb4708575fa422461c2fba8b99b`
- Inputs SHA-256: `e7822a297948d9f48672bc20eea960738203d081a4abfac4a388d8bc2a531488`
- Body SHA-256: `f755646bfb665a289d198b90bb03830acc8e8c511c20d01e164a3a2fd799fb64`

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
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2183105090504766015467065465387392125156067/348449143727040986586495598010130648530944 dimensionless (~6.265204))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=986236508183151292653129457979144657733154296875/274031556999544297163190906134303066185487351808 dimensionless (~3.598989))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[30311776869915112909/4611686018427387904, 121247107479660451637/18446744073709551616] (~[6.572819, 6.572819]))  [assumptions=56, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=586030722568637532464327368974646625037811975889689/2641086785383393175059623293624043730885635383364100 dimensionless (~0.22189))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape BLOCKED(IncompatibleConditioning): `pantheon_plus_disjoint_sn` is conditioned on `pp_disjoint_20bin` requiring `calibration.pantheon_disjoint`, which the model does not grant  [assumptions=10, ontology=1]
