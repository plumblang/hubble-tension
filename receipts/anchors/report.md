# Plumb Receipt: `ladder/anchors.plumb`

- Attempt: `attempt-19015abf42547b2b020b32b991bf7416891dad8dd8908f998f0dc4a518f090e5`
- Target: `ladder/anchors.plumb`
- IR SHA-256: `95de5345805288a78d0f6280f8fc3c0dcb20c83a6c6fdfe7904601f1412eb0e5`
- Inputs SHA-256: `a477ed4ecf9a166801349bcce94ffc1dabc91383fe6fb4f94b41039b3b9eb409`
- Body SHA-256: `00f2bb40d9cb431f6c643b683feb24f3237449f2e9abe4765a754703c037c9d0`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `blocked` | 1 |
| `compared` | 1 |
| `conditional_result` | 4 |
| `conflict` | 1 |

## Findings

  - differential_sbcr_cancels        CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=0, ontology=0]
  - disk_distance_reused             BLOCKED(UnknownDatasetDependence): `ngc4258_maser` and `reid_modulus` both read the literal value of `ngc4258_maser`, so the joint comparison would count it twice  [assumptions=3, ontology=0]
  - disk_modulus_distance_lower      CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - disk_modulus_distance_upper      CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - gaia_field_within_std_bound      COMPARED(chi2=0 dimensionless)  [assumptions=3, ontology=0]
  - gaia_reference_parallax          CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - shifted_disk_modulus             CONFLICT(DeclaredBudgetExceeded): chi2 = 23409/1024 lies outside the declared acceptance budget  [assumptions=4, ontology=0]
