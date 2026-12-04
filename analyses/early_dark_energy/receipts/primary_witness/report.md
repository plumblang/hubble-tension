# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-3ed54ee5fcbe6087f6562adb65b52ee68d9840d0b48e46ee1e56be938b96ebc5`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `4274d19eb8c0622c74b32664aa066a33ca7a8a98bc4ca0e0d6d03f53cbb2653c`
- Inputs SHA-256: `5ffaabb465638aaa8c4db876a47693b324c245e795e9d3b46b85c90775bf4a17`
- Body SHA-256: `7b842475b18e8167a1de6338f9fe84201c135449bf2e7e5ec7fbe1828cede9ed`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=9, candidate_assumptions=10, price=22
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.022606`, `bc = 0.149966`, `f_c = 0.09`, `little_h = 0.7087`, `log_zc = 3.54`, `theta_i = 2.76`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250507592314507776382515180576128733471/42535295865117307932921825928971026432 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1152467130801891097398005167685152126228369/174224571863520493293247799005065324265472 dimensionless (~6.614837))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=787316827160766452036100130381951418371206924241/13566243196123535293013805044511165206216490502596 dimensionless (~0.058035))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[487392183258870610525/9223372036854775808, 974784366517741221053/18446744073709551616] (~[52.843166, 52.843166]))  [assumptions=79, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=701897376749929579737020102347398653071984401513601/2639837332428943396005405729093786204253528155750400 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[567698988082667/70368744177664, 4541591904661733/562949953421312] (~[8.067488, 8.067488]))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
