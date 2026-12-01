# Plumb Receipt: `ladder/cosmic_age.plumb`

- Attempt: `attempt-d7dda999f085aaac2365f475f36dc7a206298d78fbf80f2190638baedbf3d652`
- Target: `ladder/cosmic_age.plumb`
- IR SHA-256: `0aa5316ac8d893ae13717eab7f70f55478d6c77d2db94608358ccc546a18bf6b`
- Inputs SHA-256: `edc2e7f0b554c7632e7d766b3e5f9086d2155b51c840e90b03f99e7c5c79fee1`
- Body SHA-256: `b82a1e697c831ea63544e1f9a8286ac39c1d8134398408f5ac66de264d9672d8`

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
