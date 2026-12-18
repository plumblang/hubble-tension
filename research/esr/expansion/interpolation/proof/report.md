# Plumb Receipt: `pair.plumb`

- Attempt: `attempt-ab936ca1782178c621c07bc34957158985232e35de57f18043d75bfa8f5b240b`
- Target: `pair.plumb`
- IR SHA-256: `b0713eeabfcb54b323a4b6fa3c7556de09bdce8cc5d01f8a08504e59b32e71c0`
- Inputs SHA-256: `ceb465db0372f1a7ab81e505b8f303b002114aa6c5e5579fa6866be8ea35bcd3`
- Body SHA-256: `05c8ba4e9a9748827adb5ac7b90cddfa6569a99a5b127abe821bf9d1baa52014`

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.stellar_clock` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 11 |
| `compared` | 6 |
| `conditional_result` | 5 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 5 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - clocks_long                      COMPARED(chi2=[134683162050354799375/18446744073709551616, 8417697628147174961/1152921504606846976] (~[7.301189, 7.301189]))  by gaussian_ldlt  [assumptions=4, ontology=0]
  - clocks_short                     COMPARED(chi2=[134683162050354799375/18446744073709551616, 8417697628147174961/1152921504606846976] (~[7.301189, 7.301189]))  by gaussian_ldlt  [assumptions=4, ontology=0]
  - geometry_long                    COMPARED(chi2=[1176059718527553103/72057594037927936, 301071287943053594369/18446744073709551616] (~[16.321107, 16.321107]))  by gaussian_ldlt  [assumptions=4, ontology=1]
  - geometry_short                   COMPARED(chi2=[1176059718527553103/72057594037927936, 301071287943053594369/18446744073709551616] (~[16.321107, 16.321107]))  by gaussian_ldlt  [assumptions=4, ontology=1]
  - kernel                           CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  by exact_symbolic  [assumptions=0, ontology=0]
  - positive_masses                  CONDITIONAL(ReviewedAnalytic): validated enclosures meet the comparison in every family case  by interval_enclosure  [assumptions=0, ontology=0]
  - same_operators                   CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  by interval_enclosure  [assumptions=0, ontology=0]
  - separated                        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  by interval_enclosure  [assumptions=0, ontology=0]
  - shared_area                      CONDITIONAL(ReviewedAnalytic): the algebraic comparisons hold throughout the declared domains  by exact_symbolic  [assumptions=0, ontology=0]
  - sn_long                          COMPARED(chi2=[7399563922872257/281474976710656, 3699781961436197/140737488355328] (~[26.288532, 26.288532]))  by gaussian_ldlt  [assumptions=2, ontology=0]
  - sn_short                         COMPARED(chi2=[7399563922872257/281474976710656, 3699781961436197/140737488355328] (~[26.288532, 26.288532]))  by gaussian_ldlt  [assumptions=2, ontology=0]
