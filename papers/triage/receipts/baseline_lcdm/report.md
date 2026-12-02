# Plumb Receipt: `papers/baseline_lcdm.plumb`

- Attempt: `attempt-e956fdb0d8daad677a3c5adb8971fdfc54d48035275f4ce0a16ef303dab430b0`
- Target: `papers/baseline_lcdm.plumb`
- IR SHA-256: `c999854588338abbc4f2cf1f904a6b897110321df561371f14f2d8e6a2b0260c`
- Inputs SHA-256: `00889ff029cbb88de414bbbc68af265eb79cb78653fee63aee85bcfa1afdd0f1`
- Body SHA-256: `da084fe0ad9366e4a66c7e6d6b30dfc7a3417e5cf270cfd5b9ad4dd5d4dc9b49`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=0, price=0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 10 |
| `compared` | 8 |
| `conflict` | 1 |
| `unresolved` | 1 |

## Findings

  - hubble.backbone_t1::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=11, ontology=1]
  - hubble.backbone_t1::bbn_deuterium COMPARED(chi2.hi=130780676152973071648654721662122366998291015625/22835963083295358096932575511191922182123945984 dimensionless (~5.726961))  [assumptions=4, ontology=1]
  - hubble.backbone_t1::bbn_helium   COMPARED(chi2=81/289 dimensionless)  [assumptions=4, ontology=0]
  - hubble.backbone_t1::chronometers COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=5, ontology=0]
  - hubble.backbone_t1::cmb_ladder   CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [early_cmb_gaussian,r22_projection]; joint chi2 >= 0  [assumptions=20, ontology=1]
  - hubble.backbone_t1::cosmic_age   COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=6, ontology=0]
  - hubble.backbone_t1::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget  [assumptions=59, ontology=2]
  - hubble.backbone_t1::growth_desi  COMPARED(chi2.hi=8189533430067568751773842296253765218953125/15293650698894658301897908356413390495678464 dimensionless (~0.535486))  [assumptions=6, ontology=0]
  - hubble.backbone_t1::shear_s8     COMPARED(chi2.hi=96692230929501694628790364923845245736355924701449/52614058943912505055332653977786188707613571547136 dimensionless (~1.837764))  [assumptions=5, ontology=0]
  - hubble.backbone_t1::sn_shape     COMPARED(chi2=[8426370076063103/281474976710656, 8426370076064893/281474976710656] (~[29.93648, 29.93648]))  [assumptions=5, ontology=0]
