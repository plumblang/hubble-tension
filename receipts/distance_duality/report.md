# Plumb Receipt: `ladder/distance_duality.plumb`

- Attempt: `attempt-859f4ada0556f26fc220c0efe62e3d57b0aa5195e3f99371e356fa08ae29e273`
- Target: `ladder/distance_duality.plumb`
- IR SHA-256: `62f6fabe768312299e23cd81668466ba400bc6a412b67803d1756e37ffcab1bd`
- Inputs SHA-256: `8df2d8fe8826e7e69201d114cfac96e7478b75cbe9e9d3e8ed7d4171c0f50631`
- Body SHA-256: `829bbd234eef7b0bdacb853a48fd9912e43764162563aee357d5e24ac9917427`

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
  - transparent_union3_bao           COMPARED(chi2.hi=418769977310725757689576631889930734883/10633823966279326983230456482242756608 dimensionless (~39.380939))  [assumptions=4, ontology=1]
