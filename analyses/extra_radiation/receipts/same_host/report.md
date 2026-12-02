# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-83dd9ce5dcf5a5de4eb4d181fc80f4bb71e4ec309a55d04a659c4e5f85aa2cd7`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `fd4d720a8339befd5f86b596a6d880fdccce7c2154d21c7795161184adf9fe41`
- Inputs SHA-256: `48dd6bfd0bbcde8a6dec2074e961ec1f3fd847cf78a414fb421697414dc3ab6a`
- Body SHA-256: `9f217917e6d912f4608cfd334f52a9d5d3f94f9d9e86fd63fde44c8e2cbce607`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=1, price=7

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
