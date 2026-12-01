# Plumb Receipt: `ladder/distance_duality.plumb`

- Attempt: `attempt-3d896ca3985f`
- Target: `ladder/distance_duality.plumb`
- IR SHA-256: `3d896ca3985f899d1d037f03ae281d055123f41bf100efc8f38e0849c94e03b7`
- Inputs SHA-256: `620f1a4c23960974d5c65159edd770c0fa58684e1e516e2c02a20cfa9ded9775`
- Body SHA-256: `26058b04bf04387d1e4f607e66d83479b506497f9959bfa68a280ec6f653f940`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 8 |
| `blocked` | 1 |
| `compared` | 1 |
| `conditional_result` | 5 |
| `conflict` | 1 |

## Findings

  - all_attenuation_increases_distance CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=0, ontology=0]
  - attenuation_one_sigma            CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [artola_dovekie_tilt]; joint chi2 >= 841/225  [assumptions=5, ontology=1]
  - loss_at_zero                     CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - metric_transparent               CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=0, ontology=0]
  - photon_loss_dims                 CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - positive_tilt_response           CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - tilt_reuses_data                 BLOCKED(UnknownDatasetDependence): `artola_union3_tilt` and `union3_shape` both read `union3_values["value"]`, so the joint comparison would count it twice  [assumptions=11, ontology=1]
  - transparent_union3_bao           COMPARED(chi2.hi=209385505028357786010245526124471662589/5316911983139663491615228241121378304 dimensionless (~39.381037))  [assumptions=4, ontology=1]
