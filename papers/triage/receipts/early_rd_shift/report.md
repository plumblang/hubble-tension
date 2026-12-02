# Plumb Receipt: `papers/early_rd_shift.plumb`

- Attempt: `attempt-30fb5076702c06cf1d7588c3f0041915702d9c05836633ed6e0e20bac986f5aa`
- Target: `papers/early_rd_shift.plumb`
- IR SHA-256: `855d834ed272ab2cdc836fd935c3ece146781505dfb3798a85ee4f37dbd303c6`
- Inputs SHA-256: `70332fff4d7a4725b0891b55bb5c0d112a3b7318fa416aa3d697a2762496e181`
- Body SHA-256: `ab2da2b66bb2b6f0c6fa01f042a03f0068c7ea4a3841b04f91f079a917708510`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=1, dropped_assumptions=3, candidate_assumptions=8, price=5
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 10 |
| `blocked` | 2 |
| `compared` | 8 |

## Findings

  - hubble.backbone_t1::bao_desi_dr2 COMPARED(chi2.hi=27374731043141172285239778443137397801/2658455991569831745807614120560689152 dimensionless (~10.297229))  [assumptions=16, ontology=2]
  - hubble.backbone_t1::bbn_deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=10, ontology=1]
  - hubble.backbone_t1::bbn_helium   COMPARED(chi2=81/289 dimensionless)  [assumptions=12, ontology=1]
  - hubble.backbone_t1::chronometers COMPARED(chi2.hi=9181583822459284826722105501743212762870493/1393796574908163946345982392040522594123776 dimensionless (~6.587463))  [assumptions=11, ontology=1]
  - hubble.backbone_t1::cmb_ladder   BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=19, ontology=2]
  - hubble.backbone_t1::cosmic_age   COMPARED(chi2.hi=278029616981301974846935515429015831547/85070591730234615865843651857942052864 dimensionless (~3.268222))  [assumptions=11, ontology=1]
  - hubble.backbone_t1::global_joint COMPARED(chi2=[483314120027706958697/9223372036854775808, 1089350500220633086419/18446744073709551616] (~[52.401022, 59.053809]))  [assumptions=77, ontology=2]
  - hubble.backbone_t1::growth_desi  COMPARED(chi2.hi=5391645854046176127177307523872120717359375/15293650698894658301897908356413390495678464 dimensionless (~0.352541))  [assumptions=11, ontology=1]
  - hubble.backbone_t1::shear_s8     COMPARED(chi2.hi=6286246674355307030986998218215603409781169/22300745198530623141535718272648361505980416 dimensionless (~0.281885))  [assumptions=10, ontology=1]
  - hubble.backbone_t1::sn_shape     COMPARED(chi2=[4758812564875519/140737488355328, 4758812564876433/140737488355328] (~[33.813397, 33.813397]))  [assumptions=10, ontology=1]
