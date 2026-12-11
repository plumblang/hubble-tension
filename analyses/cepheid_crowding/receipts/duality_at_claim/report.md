# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-fab7974323d81f803f0a526206c2cc5ce629c6482fe02ee32e777860a8d5c060`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `066244641d4f667bc309c3bccfac3c5215f18a437d03af1c2b91e335ee622564`
- Inputs SHA-256: `43ed749cfc0881903e6496cdf37223b15265c55177bd99fec574d7dcb9163a7b`
- Body SHA-256: `e96a9b76f0dd1240615f2048f16b36ca28cc4243395ae7bc53db40dfa9cf6b77`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Fixed Parameters: `fraction = 1`

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 1 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=1]
