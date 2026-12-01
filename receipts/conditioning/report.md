# Plumb Receipt: `ladder/conditioning.plumb`

- Attempt: `attempt-d53daefc8e39`
- Target: `ladder/conditioning.plumb`
- IR SHA-256: `d53daefc8e39b9a8bfb083a72d425133897d360d3722e6f3712a2b3a2398db83`
- Inputs SHA-256: `131f1d5796790738319e14af49df24c7a48e7c72a48dc155b7e3a296b8a12cb0`
- Body SHA-256: `d81b3355ce3c7809416568f6504279408cbd305f512ef5ea1c82a7300428d204`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 3 |
| `compared` | 2 |

## Findings

  - desi_dr2_at_fiducial             COMPARED(chi2=[189467693397873196719/18446744073709551616, 94733846701892986189/9223372036854775808] (~[10.271064, 10.271064]))  [assumptions=3, ontology=1]
  - early_shift_local_and_bao        COMPARED(chi2=[24322993977524316691/18446744073709551616, 6080748494381079173/4611686018427387904] (~[1.318552, 1.318552]))  [assumptions=12, ontology=1]
  - early_shift_requires_recombination BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.standard_bbn_recombination`, which the model does not grant  [assumptions=5, ontology=3]
  - r22_blocks_cpl                   BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=10, ontology=1]
  - surveys_need_transfer            BLOCKED(MissingBridge): no bridge maps theory `flat_lcdm_baseline` onto role `sn.m_b_des_dovekie`, and no chain of at most 6 reductions reaches it  [assumptions=5, ontology=2]
