# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-87b113f8cc2bc78a8197a35b04e3aa86320f5a670316d780234ebed5b28a0f98`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `f057db350fe84d5ae968425581256c2339b86c4f1b5a468be1a510f4b8818771`
- Inputs SHA-256: `226e16b9235c5ee9530864f6336642c8f85a2ec8888ca14a8c5db4d59cd02a88`
- Body SHA-256: `c2bdc0d5e5ede19bd46ec3a99fe4c11f7a7b158c3a511d59664f4f4e10cc47b0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=9, candidate_assumptions=12, price=22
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250507592314507776382515180576128733537/42535295865117307932921825928971026432 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4609868523207564389592020670740608505242459/696898287454081973172991196020261297061888 dimensionless (~6.614837))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=19748284738069751583637149531405437077/340282366920938463463374607431768211456 dimensionless (~0.058035))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[487392183258870610525/9223372036854775808, 974784366517741221053/18446744073709551616] (~[52.843166, 52.843166]))  [assumptions=79, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=361906088321436637277535141518474168159/1361129467683753853853498429727072845824 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[567698988082667/70368744177664, 4541591904661733/562949953421312] (~[8.067488, 8.067488]))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
