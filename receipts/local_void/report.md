# Plumb Receipt: `ladder/local_void.plumb`

- Attempt: `attempt-2b8c6528ea92`
- Target: `ladder/local_void.plumb`
- IR SHA-256: `2b8c6528ea92a8a795240e7c62c8215efbbc8a3c9f86c536927f967d0aa05aff`
- Inputs SHA-256: `b13fa2f11eabbe4d389bca42b1e1a2db9f7903dc24318003c2a68ca978d4c3c5`
- Body SHA-256: `cd17c57103983119f009d4c12b31c6f83d29dae6c17dffdc19418098b9b2046c`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 13 |
| `blocked` | 2 |
| `compared` | 2 |
| `conditional_result` | 5 |
| `conflict` | 1 |
| `unassessed` | 3 |

## Findings

  - cf4_joint_needs_dependence       BLOCKED(UnknownDatasetDependence): `cf4_field_reduction` and `cf4_bulk_reduction` both read the shared lineage origin `cf4_catalogue`, so the joint comparison would count it twice  [assumptions=0, ontology=0]
  - clocks                           UNASSESSED(NoCatalogueEntry): Observer proper time and stellar formation history require a clock solution  [assumptions=0, ontology=0]
  - cmb                              UNASSESSED(NoCatalogueEntry): Matched early expansion, sound ruler and last-scattering ray  [assumptions=0, ontology=0]
  - hbk_comoving_limit               CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=0, ontology=0]
  - illustrative_core_shift          CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - kenworthy_no_step                COMPARED(chi2=1/36)  [assumptions=5, ontology=1]
  - kenworthy_tuned_step             CONFLICT(DeclaredBudgetExceeded): chi2 = [837326710855562190115/9223372036854775808, 1674653421711124380231/18446744073709551616] lies outside the declared acceptance budget  [assumptions=5, ontology=1]
  - planted_linear_core              COMPARED(chi2=0)  [assumptions=3, ontology=1]
  - radial_outflow_is_not_vector_bulk BLOCKED(MissingBridge): no prediction maps theory `kbc_ltb` onto role `void.bulk_amplitude`, and no chain of at most 6 rules reaches it  [assumptions=2, ontology=1]
  - tuned_contrast_reaches_target    CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - tuned_delta_lower                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - tuned_delta_upper                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - velocity_field                   UNASSESSED(NoCatalogueEntry): CF4 galaxy distance and velocity likelihood, with selection and observer offset  [assumptions=0, ontology=0]
