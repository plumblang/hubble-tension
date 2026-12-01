# Plumb Receipt: `ladder/cosmic_age.plumb`

- Attempt: `attempt-0aa5316ac8d8`
- Target: `ladder/cosmic_age.plumb`
- IR SHA-256: `0aa5316ac8d893ae13717eab7f70f55478d6c77d2db94608358ccc546a18bf6b`
- Inputs SHA-256: `8b4c2bd4503037d90f80a7269444541bd708304d418beb98b073f1900fe02c5d`
- Body SHA-256: `d86ee130ab2204506fbb6cff4a96762de7f9df14cfdd49ec0a3f81b57360ca83`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 10 |
| `blocked` | 1 |
| `compared` | 2 |
| `conditional_result` | 4 |
| `conflict` | 2 |
| `systematics_limited` | 1 |

## Findings

  - age_clock_required               BLOCKED(IncompatibleConditioning): `valcin26` is conditioned on `stellar_age` requiring `calibration.cluster_clock`, which the model does not grant  [assumptions=3, ontology=0]
  - age_fast_21                      CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [valcin21]; joint chi2 >= 2922951084431476761427094064876347886825/2722258935367507707706996859454145691648  [assumptions=6, ontology=0]
  - age_fast_26                      CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [valcin26]; joint chi2 >= 150287320554620618198684839375603270063/85070591730234615865843651857942052864  [assumptions=6, ontology=0]
  - age_local_lower                  CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - age_local_upper                  CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - age_reference_21                 SYSTEMATICS_LIMITED(valcin_stellar_scale): [0, 172992933552418245753/18446744073709551616]  [assumptions=3, ontology=0]
  - age_reference_21_witness         COMPARED(chi2.hi=3164201855604547149768759647241316135425/5444517870735015415413993718908291383296 dimensionless (~0.581172))  [assumptions=3, ontology=0]
  - age_reference_26                 COMPARED(chi2=[0, 17538145645822665621/18446744073709551616] (~[0, 0.950745]))  [assumptions=3, ontology=0]
  - age_reference_lower              CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - age_reference_upper              CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
