# Plumb Receipt: `ladder/cosmic_age.plumb`

- Attempt: `attempt-cc37d067b60b6a674440938ab00afeff91b512305e6e26aa86de0b1cea97fddb`
- Target: `ladder/cosmic_age.plumb`
- IR SHA-256: `e610241654b3527940ab53fd3946654e32778f77cb123099b7a7593ccd52bfa1`
- Inputs SHA-256: `8402cca11ace7b92a893b9a565eb82ed9431492510cdfd2b60e0cf5fc2963181`
- Body SHA-256: `798d4db0a1db433c5b376cf5e861f69426ab454fdedb0485e384dd7015340dd2`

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
  - age_fast_21                      CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [valcin21]; joint chi2 >= 6005730401743121656509990492686870134725/5444517870735015415413993718908291383296  [assumptions=6, ontology=0]
  - age_fast_26                      CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [valcin26]; joint chi2 >= 152699678100537863077211256490490629397/85070591730234615865843651857942052864  [assumptions=6, ontology=0]
  - age_local_lower                  CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - age_local_upper                  CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - age_reference_21                 SYSTEMATICS_LIMITED(valcin_stellar_scale): [0, 172992933552418245753/18446744073709551616]  [assumptions=3, ontology=0]
  - age_reference_21_witness         COMPARED(chi2.hi=6328403711228917987800955077027386154325/10889035741470030830827987437816582766592 dimensionless (~0.581172))  [assumptions=3, ontology=0]
  - age_reference_26                 COMPARED(chi2=[0, 17538145645822665621/18446744073709551616] (~[0, 0.950745]))  [assumptions=3, ontology=0]
  - age_reference_lower              CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - age_reference_upper              CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
