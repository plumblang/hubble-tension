# Plumb Receipt: `ladder/conditioning.plumb`

- Attempt: `attempt-4b3375d144d4a6b0cbb203d12887ee0a3f67261de0568df4430ac4a73d289279`
- Target: `ladder/conditioning.plumb`
- IR SHA-256: `5e6d8ad08455159d3f013b877f8ad139e55b0b98c55f60dbd0d6dda15868b9b0`
- Inputs SHA-256: `c47ed1149d73262074c85809415e94684cdff408b066663338b634c04754ab52`
- Body SHA-256: `8fca3104044f630893ed44004ff7828b28b831bde9cc495df1322138f3d512a8`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 5 |
| `blocked` | 3 |
| `compared` | 2 |

## Findings

  - desi_dr2_at_fiducial             COMPARED(chi2=[47366923349853812653/4611686018427387904, 189467693402138844125/18446744073709551616] (~[10.271064, 10.271064]))  [assumptions=3, ontology=1]
  - early_shift_local_and_bao        COMPARED(chi2=[24322993977524316691/18446744073709551616, 6080748494381079173/4611686018427387904] (~[1.318552, 1.318552]))  [assumptions=12, ontology=1]
  - early_shift_requires_recombination BLOCKED(IncompatibleConditioning): `planck_2018_rd` is conditioned on `base_lcdm_recombination` requiring `ontology.standard_bbn_recombination`, which the model does not grant  [assumptions=6, ontology=4]
  - r22_blocks_cpl                   BLOCKED(IncompatibleConditioning): `r22_intercept` is conditioned on `r22_hubble_flow` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=10, ontology=1]
  - surveys_need_transfer            BLOCKED(MissingBridge): no prediction maps theory `flat_lcdm_baseline` onto role `sn.m_b_des_dovekie`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=2]
