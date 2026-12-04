# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-5cb66e689d779bb68a1f5021fa4cd0400d0b3d3d4d71deb44dfdccb7edf3b477`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `5701bc29cdb222d4a491688cbe4bb361ce6cb699c0a5e12b6290a8eed1518bbb`
- Inputs SHA-256: `ac5b733d9ee857df5be538c591251779318ddc488fb1e32018687f64d7447f86`
- Body SHA-256: `0e282a4f0992dd57fab0827a27dcf3a27418fb6c2c2677bc713f5fd9211108fa`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=9, candidate_assumptions=10, price=20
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
  - std.cosmology.expansion::deuterium COMPARED(chi2=17173911056309579224481628273761981030562935688796111952506614649/6103515625000000000000000000000000000000000000000000000000000000 dimensionless (~2.813774))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[512809385553145921587/9223372036854775808, 128202346388286480397/2305843009213693952] (~[55.598905, 55.598905]))  [assumptions=80, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=701897376749929579737020102347398653071984401513601/2639837332428943396005405729093786204253528155750400 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[567698988082667/70368744177664, 4541591904661733/562949953421312] (~[8.067488, 8.067488]))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
