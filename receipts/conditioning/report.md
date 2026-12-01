# Plumb Receipt: `ladder/conditioning.plumb`

- Attempt: `attempt-b0a5fe51085a`
- Target: `ladder/conditioning.plumb`
- IR SHA-256: `b0a5fe51085a4f406f27bed401ec5854a7494cb87ce1cbdc9eec3e4de1cfd79e`
- Inputs SHA-256: `9528e9591b423254b483cfd64a2a3fbda6e9e7efa6196dd8fc67c44513226a21`
- Body SHA-256: `d670b2c6b47287377b206fea3e64e96b9850af50da367d725b1f412982ee3b43`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 3 |
| `compared` | 2 |

## Findings

  - desi_dr2_at_fiducial             COMPARED(chi2=[47366923349853812653/4611686018427387904, 189467693402138844125/18446744073709551616] (~[10.271064, 10.271064]))  [assumptions=3, ontology=1]
  - early_shift_local_and_bao        COMPARED(chi2=[24322993977524316691/18446744073709551616, 6080748494381079173/4611686018427387904] (~[1.318552, 1.318552]))  [assumptions=12, ontology=1]
  - early_shift_requires_recombination BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.standard_bbn_recombination`, which the model does not grant  [assumptions=5, ontology=3]
  - r22_blocks_cpl                   BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=10, ontology=1]
  - surveys_need_transfer            BLOCKED(MissingBridge): no prediction maps theory `flat_lcdm_baseline` onto role `sn.m_b_des_dovekie`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
