# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-9d6e30235c102cf799a7ad63871bc06ae09f8abee1ded94a48781b1916ceba3b`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `7b0bd33732f91993325b994fc2034235ceb5c431ee3ea1e93f2053473e5c51a4`
- Inputs SHA-256: `ee56af3955bcb931f09ef1665b04d8a124e76a1961bd7ba9429049bc33617741`
- Body SHA-256: `3f7dfbe01dd0efa022252c93be3438cd0a29871d65d9540bee90e9919f6d9ceb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=9, candidate_assumptions=10, price=23
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250507592314507776382515180576128733471/42535295865117307932921825928971026432 dimensionless (~5.889405))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1152467130801891097398005167685152126228369/174224571863520493293247799005065324265472 dimensionless (~6.614837))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2=17173911056309579224481628273761981030562935688796111952506614649/6103515625000000000000000000000000000000000000000000000000000000 dimensionless (~2.813774))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[470269055821421007179/9223372036854775808, 134977899606656286289/2305843009213693952] (~[50.986673, 58.537333]))  [assumptions=78, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=701897376749929579737020102347398653071984401513601/2639837332428943396005405729093786204253528155750400 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[567698988082667/70368744177664, 4541591904661733/562949953421312] (~[8.067488, 8.067488]))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
