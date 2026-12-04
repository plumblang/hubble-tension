# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-dc548f24958a14181e4e143f35e6ad866c6491942b4a21b4339d2b47229dbd65`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `dbdef0a0fdd45c441f04cb2c6b1f10d10fd33e5e4bf5aeb021a535b345a2c0fb`
- Inputs SHA-256: `0e770bb5876462b82a7daafc8827014c63d676ff36b07ba7e15b90156bd194d1`
- Body SHA-256: `5f4832e850750dd0823db6d151f57bab787e9028eba9a2354c9bbe18c089c9a9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=10, candidate_assumptions=15, price=36
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=80601242093941698838813513233207127449/10633823966279326983230456482242756608 dimensionless (~7.579704))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=15, ontology=3]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=147619839670416861965610314881073814969243/21778071482940061661655974875633165533184 dimensionless (~6.778371))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=1119497134702731017053195095319465161414571018465441/1378210585606157779965816448461971202713949624202500 dimensionless (~0.812283))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[981014155016541143321/18446744073709551616, 981014155016541143323/18446744073709551616] (~[53.180884, 53.180884]))  [assumptions=73, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=740550371490122653277433918387742671830335424029609/2639837332428943396005405729093786204253528155750400 dimensionless (~0.280529))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6060261474316473/1125899906842624, 757532684289627/140737488355328] (~[5.382593, 5.382593]))  [assumptions=17, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4641330856196741/140737488355328, 4641330856197657/140737488355328] (~[32.978639, 32.978639]))  [assumptions=13, ontology=2]
