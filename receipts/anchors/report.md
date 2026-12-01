# Plumb Receipt: `ladder/anchors.plumb`

- Attempt: `attempt-52821a10819c66cb3fc97553233a810b0d81dd87a966fbebc8859d63975749d2`
- Target: `ladder/anchors.plumb`
- IR SHA-256: `3d11fcbef5a3492ca486ab74ff0e059484619e5db0fc25365b31e0050ac670c2`
- Inputs SHA-256: `17ad10973c4b84a74e25d2de15a632fb84757b6ae86707cab4db54c3427775cd`
- Body SHA-256: `2a4a7cdef8eb8c59ce85ecb55e6bbf60dc4b4f588ec257eab46b8ed43db5bd9b`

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
