# Plumb Receipt: `ladder/local_void.plumb`

- Attempt: `attempt-c67cf1d547b92cb49cc6466a8148b8d9f7bdc027e7476218b81f931076c753fa`
- Target: `ladder/local_void.plumb`
- IR SHA-256: `a738d66d7d5631746fa022ee672e162bc6dffac69d98711808f5a47cde033b1b`
- Inputs SHA-256: `42cb2b7ea1ea5bd966db364a5940624039c8eec98b0770b4cb1a225e58d7e2de`
- Body SHA-256: `6632f52bc331a5f8e72d12936003b0a4c34db3dc50fdf635c8cc8b508a88a3b5`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 25 |
| `blocked` | 2 |
| `compared` | 2 |
| `conditional_result` | 17 |
| `conflict` | 1 |
| `unassessed` | 3 |

## Findings

  - cf4_joint_needs_dependence       BLOCKED(UnknownDatasetDependence): `cf4_field_reduction` and `cf4_bulk_reduction` both read the shared lineage origin `cf4_catalogue`, so the joint comparison would count it twice  [assumptions=0, ontology=0]
  - clocks                           UNASSESSED(NoCatalogueEntry): Observer proper time and stellar formation history require a clock solution  [assumptions=0, ontology=0]
  - cmb                              UNASSESSED(NoCatalogueEntry): Matched early expansion, sound ruler and last-scattering ray  [assumptions=0, ontology=0]
  - hbk_comoving_limit               CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=0, ontology=0]
  - illustrative_core_shift          CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - kenworthy_no_step                COMPARED(chi2=1/36)  [assumptions=5, ontology=1]
  - kenworthy_tuned_step             CONFLICT(DeclaredBudgetExceeded): chi2 = [837326710855562190115/9223372036854775808, 1674653421711124380231/18446744073709551616] lies outside the declared acceptance budget  [assumptions=8, ontology=1]
  - ltb_exterior_t0_hi               CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_exterior_t0_lo               CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_mod_core_rate_hi             CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_mod_core_rate_lo             CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_mod_equal_bang_time          CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_p3_midpoint_hi               CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_p3_midpoint_lo               CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_sh0es_core_rate_hi           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_sh0es_core_rate_lo           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_sh0es_equal_bang_time        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - ltb_sh0es_nonlinear_contrast_hi  CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - ltb_sh0es_nonlinear_contrast_lo  CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - planted_linear_core              COMPARED(chi2=0)  [assumptions=3, ontology=1]
  - radial_outflow_is_not_vector_bulk BLOCKED(MissingBridge): no prediction maps theory `kbc_ltb` onto role `void.bulk_amplitude`, and no chain of at most 6 rules reaches it  [assumptions=2, ontology=1]
  - tuned_contrast_reaches_target    CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - tuned_delta_lower                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - tuned_delta_upper                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - velocity_field                   UNASSESSED(NoCatalogueEntry): CF4 galaxy distance and velocity likelihood, with selection and observer offset  [assumptions=0, ontology=0]
