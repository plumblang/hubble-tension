# Plumb Receipt: `ladder/early_universe.plumb`

- Attempt: `attempt-d55e3987c35c`
- Target: `ladder/early_universe.plumb`
- IR SHA-256: `d55e3987c35c056fea967e8fabc2e729cd7135cb552586c2816b025c62a8761f`
- Inputs SHA-256: `291311fa8ec7e36d6ce4f8e5db3435fbafbf2c1a59962c8af0a61420fd479abb`
- Body SHA-256: `27c395d6c2545de870a6e17b7ea2291589d476952487b8dbf3b2357edcba2722`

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
  - desi_dr1_in_act_overlaps_dr2     BLOCKED(UnknownDatasetDependence): `p_act_lb` and `desi_dr2_overlap_tagged` both read the shared lineage origin `desi_dr1_dr2_shared_tracers_sample`, so the joint comparison would count it twice  [assumptions=8, ontology=4]
  - desi_in_act_dr2                  BLOCKED(UnknownDatasetDependence): `p_act_lb2` and `desi_dr2_bao` both read `desi_dr2_values["value"]`, so the joint comparison would count it twice  [assumptions=8, ontology=4]
  - inverse_ladder_at_eq19           COMPARED(chi2=[834194953864237/4611686018427387904, 3336779815456949/18446744073709551616] (~[0.000181, 0.000181]))  [assumptions=5, ontology=2]
  - inverse_ladder_at_local_rate     CONFLICT(DeclaredBudgetExceeded): chi2 = [460967541568852681233/18446744073709551616, 230483770784426340617/9223372036854775808] lies outside the declared acceptance budget  [assumptions=5, ontology=2]
  - planck_joint_marginals           BLOCKED(UnknownDatasetDependence): `planck_2018_h0` and `planck_2018_rd` both read the shared lineage origin `planck_2018_base_lcdm_posterior`, so the joint comparison would count it twice  [assumptions=8, ontology=4]
