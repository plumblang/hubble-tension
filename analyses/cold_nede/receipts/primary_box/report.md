# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-09316d154bad630efbfbba85ef1184375c3ef0bb5233593563758c30da7735d7`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `fe81cfae9703549257500f4a7c41e93b9b6392c874e2f6764378e1c96e476037`
- Inputs SHA-256: `5370ac1f195edbcdbf58166d3f4c6762d5692e537e5831b68ffe69e650924740`
- Body SHA-256: `1751ba1af1c15d85d7eeb81f4030ac2003af63812a7c83238cf2d2584fe1528b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=9, candidate_assumptions=11, price=26
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=226701662828499781465298818167568851099/85070591730234615865843651857942052864 dimensionless (~2.664865))  [assumptions=9, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=8942704312787380099249780392084442685378193/1393796574908163946345982392040522594123776 dimensionless (~6.416076))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=40, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4146533783908897/140737488355328, 8293067567819565/281474976710656] (~[29.462895, 29.462895]))  [assumptions=8, ontology=1]
