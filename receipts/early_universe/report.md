# Plumb Receipt: `ladder/early_universe.plumb`

- Attempt: `attempt-55090a4681cb12e7dcf10b6d6eda03374c8e73000d1eff98abd4f76f350667e1`
- Target: `ladder/early_universe.plumb`
- IR SHA-256: `85026af7bcff6ad62ad07038cab60b68c8d9b29973e99780b2e7dd7e4e927a0d`
- Inputs SHA-256: `facce862c66af69299b9950487825e002dd9ab15d71039b41d1237e708f871fc`
- Body SHA-256: `577c881709a6444b963b0a7a51050d04f91910e66b73aae17723e6b0cc7165e5`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 6 |
| `blocked` | 3 |
| `compared` | 1 |
| `conditional_result` | 1 |
| `conflict` | 1 |

## Findings

  - bao_only_product                 CONDITIONAL(ReviewedAnalytic): every output is invariant under the declared scaling  [assumptions=2, ontology=0]
  - desi_dr1_in_act_overlaps_dr2     BLOCKED(UnknownDatasetDependence): `p_act_lb` and `desi_dr2_overlap_tagged` both read the shared lineage origin `desi_dr1_dr2_shared_tracers_sample`, so the joint comparison would count it twice  [assumptions=9, ontology=5]
  - desi_in_act_dr2                  BLOCKED(UnknownDatasetDependence): `p_act_lb2` and `desi_dr2_bao` both read `desi_dr2_values["value"]`, so the joint comparison would count it twice  [assumptions=9, ontology=5]
  - inverse_ladder_at_eq19           COMPARED(chi2=[834194953864237/4611686018427387904, 3336779815456949/18446744073709551616] (~[0.000181, 0.000181]))  [assumptions=5, ontology=2]
  - inverse_ladder_at_local_rate     CONFLICT(DeclaredBudgetExceeded): chi2 = [460967541568852681233/18446744073709551616, 230483770784426340617/9223372036854775808] lies outside the declared acceptance budget  [assumptions=6, ontology=2]
  - planck_joint_marginals           BLOCKED(UnknownDatasetDependence): `planck_2018_h0` and `planck_2018_rd` both read the opaque lineage tag `benchmark.planck_pr3_commander_tt_simall_ee_low_ell`, the shared lineage origin `planck_2018_base_lcdm_posterior`, the shared lineage origin `planck_2018_cmb_likelihood`, so the joint comparison would count it twice  [assumptions=9, ontology=5]
