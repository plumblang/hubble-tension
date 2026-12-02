# Plumb Receipt: `ladder/fifth_force_ladder.plumb`

- Attempt: `attempt-08fb1187b35e3d1ec25d92b4de0e371fe12d06ac19ee48efa0f1b60ef892dfb8`
- Target: `ladder/fifth_force_ladder.plumb`
- IR SHA-256: `f63158da4978617e3af107177b47066aa909d41f4765a995d1c4eb5a0544a389`
- Inputs SHA-256: `0d575b6a981d6c7bcdc41a192de326dd3f245772e7abde0d5bb85190e39164bb`
- Body SHA-256: `1c818dd980351a7e3a9e080578f1b7d154e40f57d80cdd75c88980dee1304527`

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
