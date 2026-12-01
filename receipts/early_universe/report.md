# Plumb Receipt: `ladder/early_universe.plumb`

- Attempt: `attempt-e80b53c324272159610cea8c060ca277fbda6d0c30af36e94f0e976b1bedf04b`
- Target: `ladder/early_universe.plumb`
- IR SHA-256: `d55e3987c35c056fea967e8fabc2e729cd7135cb552586c2816b025c62a8761f`
- Inputs SHA-256: `7d90faa653939ab9ca651955111098c3d993051d6acb9b1e0dee814e91331689`
- Body SHA-256: `ce9ca4fb8be4225ae49ce81e75829655ec314f9a243ee782626620c93e1ba526`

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
  - inverse_ladder_at_local_rate     CONFLICT(DeclaredBudgetExceeded): chi2 = [460967541568852681233/18446744073709551616, 230483770784426340617/9223372036854775808] lies outside the declared acceptance budget  [assumptions=6, ontology=2]
  - planck_joint_marginals           BLOCKED(UnknownDatasetDependence): `planck_2018_h0` and `planck_2018_rd` both read the shared lineage origin `planck_2018_base_lcdm_posterior`, the shared lineage origin `planck_2018_cmb_likelihood`, so the joint comparison would count it twice  [assumptions=8, ontology=4]
