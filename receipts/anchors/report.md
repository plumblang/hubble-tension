# Plumb Receipt: `ladder/anchors.plumb`

- Attempt: `attempt-3d11fcbef5a3`
- Target: `ladder/anchors.plumb`
- IR SHA-256: `3d11fcbef5a3492ca486ab74ff0e059484619e5db0fc25365b31e0050ac670c2`
- Inputs SHA-256: `685588332ff7632115d0f77b2bfe87501366eb223d4df8e0e8a1aff8a52f6be3`
- Body SHA-256: `d6d1226b232cb4d5d3b85f7a1586642c8051416886a648108cf9790ecfdadcae`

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
  - shifted_disk_modulus             CONFLICT(DeclaredBudgetExceeded): chi2 = 23409/1024 lies outside the declared acceptance budget  [assumptions=3, ontology=0]
