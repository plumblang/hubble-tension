# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-d8275889edec7e7b5354bb204be9d46bf324f665345abc10197ebb2a9b595ecb`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `094307348de06065b0b0141ebc0790f7603ee76df58996b9c3b63cb31bc1bf31`
- Inputs SHA-256: `26879a1ff92e54482912db702bb6701ea3de349b61b9782d76cfa28a57f0d705`
- Body SHA-256: `a84befc96a4e4129693e7486acb5dc3ab3512085e1680eb7642392e1cf9a98b8`

## Audit Summary

- Status: `unresolved`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2.hi=683979457644573138454811170207926986012797/87112285931760246646623899502532662132736 dimensionless (~7.851699))  [assumptions=8, ontology=1]
