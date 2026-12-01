# Plumb Receipt: `ladder/conditioning.plumb`

- Attempt: `attempt-a93ad81cb470b09a9f731b8e05836a4989e4a7fa010bd2e8a898aa825fb6e15c`
- Target: `ladder/conditioning.plumb`
- IR SHA-256: `0303885af50de16c1c769aa78cbc26dccdacb7402adf9aa56ba2cb2122fb8d09`
- Inputs SHA-256: `8b6aa8a5ddf1e2f6ddcc9a46db00687d009dd6cfcd2e2afbc8068980f91dea69`
- Body SHA-256: `7425036489a60d25b8b1d2c3eb432ca129ef9e8f7dac7bcda55c07586c65da21`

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
