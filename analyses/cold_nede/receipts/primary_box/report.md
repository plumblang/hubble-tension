# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-e52874da3ea557a19bdfbd3ced4f6c4c44f37c7b18c205341aa38a38c494a7d3`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `622912e38178641bda418994f448a3ee8a8cb98be5331bcb68ce700cc65a9bf4`
- Inputs SHA-256: `5473c809500b85727ae6546af377c4e1a3376d9c156b8a9c9a39e726689f9424`
- Body SHA-256: `0b5f7d7342f1eb4d06dcc930557123d4f204d8ba51c969405a841b83dd9a66a0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=9, candidate_assumptions=11, price=26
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
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=8942704312787380099249780392084442685378193/1393796574908163946345982392040522594123776 dimensionless (~6.416076))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=5, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=38, ontology=1]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4146533783908897/140737488355328, 8293067567819565/281474976710656] (~[29.462895, 29.462895]))  [assumptions=8, ontology=1]
