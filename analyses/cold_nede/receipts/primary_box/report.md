# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-f301198fdea6c24370658923b617b5d2706e7ebda38ab830ecf45c591beb70ce`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `5eda49b11e0760ed208c28d845261337673bf6f863ec846f2e05697fe7fe178d`
- Inputs SHA-256: `e7b87f85092e742c8cb86130781c3b7e45ea04d3ff61ed94d7fff7e6fb9153ea`
- Body SHA-256: `9182e5f423430be9d9b35eb3b5ad8dffd41ece614830343470a25d8f6d395d9a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=9, candidate_assumptions=13, price=27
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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=226701662828499781465298818167568851099/85070591730234615865843651857942052864 dimensionless (~2.664865))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=8942704312787380099249780392084442685378193/1393796574908163946345982392040522594123776 dimensionless (~6.416076))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[125260853082528737213/2305843009213693952, 1002086824660229897707/18446744073709551616] (~[54.323236, 54.323236]))  [assumptions=40, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4146533783908897/140737488355328, 8293067567819565/281474976710656] (~[29.462895, 29.462895]))  [assumptions=8, ontology=1]
