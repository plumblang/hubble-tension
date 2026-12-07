# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-b1f86bf6cc6aa4a1f0e2a044da14c3bf95e3840a5c7912857dfc3e9351fa9394`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `6a90ffc946c7bff0207eb904b77bb9b7238d0ad60007e71d19464d17bf6b8b17`
- Inputs SHA-256: `64c4f9612ff60230fa8e6359a92dc288301b95e8015fb56311fbef9aa37b9afa`
- Body SHA-256: `8acf538fc8467d049c1467811048acb823ffc8303b28e2853e973f6b6a516f38`

## Audit Summary

- Status: `unresolved`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7

## Open Goals

1 open: unproved_assumption=1

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.paired_stellar_reduction` |  | `regime.paired_stellar_reduction` (regime_approximation) is not discharged:  |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

- Assumptions: 0 discharged, 1 postulates, 5 calibration floor, 1 burn-down targets, 1 tested domain

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=683979457644573138454811170207926986012797/87112285931760246646623899502532662132736 dimensionless (~7.851699))  [assumptions=8, ontology=1]
