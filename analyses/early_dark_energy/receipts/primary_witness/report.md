# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-7a1e575f19ae0539725865dd8463f050b3b6cff4990fea6a30aff0f99d16e649`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `6b75eea99188559481c2071c96293447d0138a5e7448984d2c98b83df321515e`
- Inputs SHA-256: `d2fb2181c6cef38bb604cdd1c83a52661559e906ef7b2c88e71ea91d39ff3391`
- Body SHA-256: `2caf339dffd3126fabff442f64cbe017118f1cc4ed21dc7ca5ca75e65399c096`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=9, candidate_assumptions=10, price=25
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
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=787316827160766452036100130381951418371206924241/13566243196123535293013805044511165206216490502596 dimensionless (~0.058035))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[901360159858553383357/18446744073709551616, 1040645245069081459117/18446744073709551616] (~[48.862832, 56.413492]))  [assumptions=76, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=701897376749929579737020102347398653071984401513601/2639837332428943396005405729093786204253528155750400 dimensionless (~0.265887))  [assumptions=13, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=1659649743962401/208783518697500 dimensionless (~7.949142))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4601801039390675/140737488355328, 4601801039391589/140737488355328] (~[32.697763, 32.697763]))  [assumptions=12, ontology=1]
