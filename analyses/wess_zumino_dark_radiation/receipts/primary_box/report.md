# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-1c3ed1f11a51e4ca5f9d412e445ac9080263ae77dc721d368cbce27d0e513de8`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `2556253a89f8b36cc014d9afe0f8f19efeea10017c96954cad33432ee065db34`
- Inputs SHA-256: `d639a50dd8991978d645a407040621d89e0a3143ad6755ed2be70ed1ab645e25`
- Body SHA-256: `f9693a2bd232d445008696428b8b43f96e917621b3db18a3e532aa4043c24c61`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=10, candidate_assumptions=15, price=36
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 7 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=453403325656999562930592823889775210341/170141183460469231731687303715884105728 dimensionless (~2.664865))  [assumptions=10, ontology=2]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1117838039098422512406222549010555335758877/174224571863520493293247799005065324265472 dimensionless (~6.416076))  [assumptions=9, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=6, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=3]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[125260853082528737213/2305843009213693952, 1002086824660229897707/18446744073709551616] (~[54.323236, 54.323236]))  [assumptions=40, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=11, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4146533783908897/140737488355328, 8293067567819565/281474976710656] (~[29.462895, 29.462895]))  [assumptions=9, ontology=2]
