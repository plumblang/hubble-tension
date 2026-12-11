# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-7792579ed6dd41ad7eb246609596464a2f2809180532d296925c57aa219cccd6`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `2fa2fd2071c365f8aef1a2bf293352fd58f18b1f201bbcd06ed4abc62076d436`
- Inputs SHA-256: `2f97461986d5f1f7d7c9ff824f253662c493b408a39bbcf07397412b3f829d84`
- Body SHA-256: `898c9f239ad3a2858ceda61b11c40454e51cdc2c3c505e068e12ed5cc9aaf954`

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
