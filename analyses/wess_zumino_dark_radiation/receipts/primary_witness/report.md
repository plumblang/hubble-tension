# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-7d986b97e7e3e1dd60d13d1e9b3328f5e0a2ddaad9d1e81db9ee7c31ac4e9cc2`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `0b58bfae165f4b375b2942f7a99abdb960694f1f1d77d9cdaf79cb77447ba318`
- Inputs SHA-256: `13e1882973b6382e23cff4a54825960144943fcac3ac0d12d58658ec6efe5b9c`
- Body SHA-256: `c29c33a7be7ce3d7ed675fec760a9bb0b9efa8c07051f467d8b1ad6a93b3bd28`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=23, dropped_assumptions=10, candidate_assumptions=13, price=35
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
