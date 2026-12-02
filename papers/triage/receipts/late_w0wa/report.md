# Plumb Receipt: `papers/late_w0wa.plumb`

- Attempt: `attempt-b1768aacd99994a7bfae645e6359bc25ff30b9ee2fe2745a0e5e77d0efa71513`
- Target: `papers/late_w0wa.plumb`
- IR SHA-256: `6c4976083ae45c24ed9279aa3f4c23c5f64351e2038d75d89841bf0cf7da4cbd`
- Inputs SHA-256: `98dbc83b05497c236efd26883e6aa6b661aa660095be6d3b79442ea494f5b4fb`
- Body SHA-256: `267fecdbd015d6657a778317c18f0fef536e5f0c8897f115e8c9f58e32dc2be7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=15, price=6
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 10 |
| `blocked` | 1 |
| `compared` | 9 |

## Findings

  - hubble.backbone_t1::bao_desi_dr2 COMPARED(chi2.hi=58260014921098853937302910699870850777/5316911983139663491615228241121378304 dimensionless (~10.957491))  [assumptions=17, ontology=2]
  - hubble.backbone_t1::bbn_deuterium COMPARED(chi2.hi=233737724207159645314340842550876202617947695129/123304188262456957522364219760673973501569105636 dimensionless (~1.895619))  [assumptions=12, ontology=2]
  - hubble.backbone_t1::bbn_helium   COMPARED(chi2=81/289 dimensionless)  [assumptions=13, ontology=1]
  - hubble.backbone_t1::chronometers COMPARED(chi2.hi=573299754681551756941864088906092476968734029/89202980794122492566142873090593446023921664 dimensionless (~6.426913))  [assumptions=12, ontology=1]
  - hubble.backbone_t1::cmb_ladder   BLOCKED(IncompatibleConditioning): `r22_projection` is conditioned on `r22_projection_fit` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=25, ontology=2]
  - hubble.backbone_t1::cosmic_age   COMPARED(chi2.hi=315274408720238341705578850815689488195/680564733841876926926749214863536422912 dimensionless (~0.463254))  [assumptions=12, ontology=1]
  - hubble.backbone_t1::global_joint COMPARED(chi2=[929932449787799489485/18446744073709551616, 122149147071873189821/2305843009213693952] (~[50.411739, 52.973748]))  [assumptions=95, ontology=3]
  - hubble.backbone_t1::growth_desi  COMPARED(chi2.hi=6616521304050764709902883848441161552734375/15293650698894658301897908356413390495678464 dimensionless (~0.432632))  [assumptions=12, ontology=1]
  - hubble.backbone_t1::shear_s8     COMPARED(chi2.hi=81745652361933737096591340813043349812762280345089/52614058943912505055332653977786188707613571547136 dimensionless (~1.553685))  [assumptions=11, ontology=1]
  - hubble.backbone_t1::sn_shape     COMPARED(chi2=[8124810003744857/281474976710656, 1015601250468333/35184372088832] (~[28.865124, 28.865124]))  [assumptions=11, ontology=1]
