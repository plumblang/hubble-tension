# Plumb Receipt: `ladder/fifth_force_ladder.plumb`

- Attempt: `attempt-55007bd858f8`
- Target: `ladder/fifth_force_ladder.plumb`
- IR SHA-256: `55007bd858f870b8d315d02819b109680e6bd8b929740d104b49a8b9e45084d3`
- Inputs SHA-256: `da3315d04f29e83cc3a629a7e5cdad3f989d1dec9db3f58f0b85fadcaf4cf872`
- Body SHA-256: `d67daba8dae644c69dcbf1c35e83d808fe4305dcc8036eb290f7456194c03015`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 13 |
| `blocked` | 1 |
| `compared` | 1 |
| `conditional_result` | 10 |
| `conflict` | 1 |

## Findings

  - cepheid_sign                     CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - enhanced_local_hosts             CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [matched_delta]; joint chi2 >= 2591555533149823879382098072566400100302173181523912768493/140073374598344923621926069285986676690981602866965250048  [assumptions=7, ontology=1]
  - envelope_only                    CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - equal_enhancement                CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=0, ontology=0]
  - equal_screening_throughout       CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  [assumptions=0, ontology=0]
  - equally_screened                 CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - five_percent_lower               CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - five_percent_upper               CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - screened_local_hosts             COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=6, ontology=1]
  - trgb_bracket_positive            CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - trgb_sign                        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - unsupported_tip_response         CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - weak_field_requires_bridge       BLOCKED(IncompatibleConditioning): rule `brans_dicke_ppn` requires `regime.unscreened_solar_system` from its inputs, the theory, or the comparison  [assumptions=6, ontology=1]
