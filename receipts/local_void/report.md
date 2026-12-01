# Plumb Receipt: `ladder/local_void.plumb`

- Attempt: `attempt-5292937e532cab4e1513f910a57ceec24740348a76dcfffe797c8fe7888a8ef4`
- Target: `ladder/local_void.plumb`
- IR SHA-256: `bf97306343293c9f3ca7716285e4a148bdc11309d99098723a9f4f1e76262165`
- Inputs SHA-256: `e1df7813d2024581be4919191153498d34279aed8b790bcb00959be8b75b5772`
- Body SHA-256: `f5c29284e3e60b08a2c6527cc9145a535da16f7844c9ca2d8828d9760ad035df`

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
