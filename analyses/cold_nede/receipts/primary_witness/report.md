# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-60ace64f38806130345ec10554da689378b2b282beef07e3dc1d77571b2de1f4`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `87852689a5862df6589c08b92eb62323c58e61b8f0cf8d57dc48a986b84180f3`
- Inputs SHA-256: `0f47dfda9299e1cae130c2fc7cfa921ba2fa833a19c8a290bc93e82aca6be602`
- Body SHA-256: `939cdd3a2f31ea97cbc361c2e5aa117c2b379df685b4977d07ff40d09e0c4329`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=9, candidate_assumptions=13, price=27
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=280321986187829635327584317025213038899/42535295865117307932921825928971026432 dimensionless (~6.590338))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=297263741528691906100386041290445693165683/43556142965880123323311949751266331066368 dimensionless (~6.824841))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=96114166529986381212396901303137215245966777189729/17616243149583471749733117581098079301701118928900 dimensionless (~5.455997))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1030019304637643727279/18446744073709551616, 1030019304637643727281/18446744073709551616] (~[55.837458, 55.837458]))  [assumptions=73, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=33170363326843916749394410486697633430933416433289/105593493297157735840216229163751448170141126230016 dimensionless (~0.314133))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1382968076660467/281474976710656, 2765936153321195/562949953421312] (~[4.91329, 4.91329]))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4546304426139753/140737488355328, 2273152213070331/70368744177664] (~[32.303436, 32.303436]))  [assumptions=12, ontology=1]
