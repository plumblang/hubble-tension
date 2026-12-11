# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-4ae95b6046e90a097c4c1bc51c1fa8f822521a0a6d7afede953c6ed723dd3484`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `c4cf49e67404afe00e3499500f8ae3f54e7f6a14b87692b24883ccc7916e39a1`
- Inputs SHA-256: `6784a789de276fcfdabcbe222740213e3ae48376a1666dab0f1b8c5ce56de6a2`
- Body SHA-256: `e8bf8813f2bb39c32b05e14fd89cca706ca2483f9f8c208276d3575f02ae0a6e`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=3, numeric_literals=7, dropped_assumptions=2, candidate_assumptions=14, price=12

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `compared` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 3 |
| `open_premises` | 1 |
| `tested_domain` | 6 |

Open premises: `regime.fields_central_rates`

## Findings

  - std.cosmology.bbn::deuterium     COMPARED(chi2.hi=354573264834800954515250554988554224117/5444517870735015415413993718908291383296 dimensionless (~0.065125))  [assumptions=6, ontology=1]
  - std.cosmology.bbn::global_joint  COMPARED(chi2.hi=564294142887350171883695481569944252191/85070591730234615865843651857942052864 dimensionless (~6.633246))  [assumptions=11, ontology=1]
  - std.cosmology.bbn::helium        COMPARED(chi2.hi=66810260673812330563465082095744688423046875/805614420296918760987977822599422059403542528 dimensionless (~0.082931))  [assumptions=6, ontology=1]
