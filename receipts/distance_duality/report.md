# Plumb Receipt: `ladder/distance_duality.plumb`

- Attempt: `attempt-33c234ade7f0293da38707d5d45b1617c12c4f436db22371963ac7253f2588cc`
- Target: `ladder/distance_duality.plumb`
- IR SHA-256: `613b0c75deea1b2193d549ae011eb5793f90f021eada11d5931ee4c67be21353`
- Inputs SHA-256: `2b489aebfbf2dd4971193286ca301669a73701292780263f0b42d20245fdaa0e`
- Body SHA-256: `5671a7bafd46941185773b0a4e19ade1eef8df81dbd2f4b66ed7cf81191ebe1e`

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
