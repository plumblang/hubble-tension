# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-9e2f0d5b3320fa5ad9e61281e307a1cca1f24ddf81105b4b16d1d8e4eb6033de`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `ff5e8e0b17102365594aebaf4d4114e344111644290e39a5ead4fe991cc44e69`
- Inputs SHA-256: `459afa59b32bb0dc0d284673359235dfb013625422e1cd8b1d2957560eacebc9`
- Body SHA-256: `d47e67797ebc7f8e3351b649acc456ddbabbc031061c3a25146b223b2ea5bb6c`

## Audit Summary

- Status: `unresolved`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `RegimeApproximation` | — |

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
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 1 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=683979457644573138454811170207926986012797/87112285931760246646623899502532662132736 dimensionless (~7.851699))  [assumptions=8, ontology=1]
