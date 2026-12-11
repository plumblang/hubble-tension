# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-e798c95173c699a0dc0f54fb61c0058b965c6265058271beed98425ac45ebfa6`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `74460970fc70b769aa44652eacb4977238e66ff2b644493a2ede95f7290a6dc9`
- Inputs SHA-256: `fc78be06e588b2c7216a820955ad9fa7c1394fadbeb789660d18d7f47ae9e576`
- Body SHA-256: `f823fe687d91370321a71659ce60c8d883f6ea97d3babbb74d10f0f421fd268d`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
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
