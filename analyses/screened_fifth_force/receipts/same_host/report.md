# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-24a5f245d5bc884df9ede564726ec820b18ec46240d05d21a6185b4bb0665326`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `094307348de06065b0b0141ebc0790f7603ee76df58996b9c3b63cb31bc1bf31`
- Inputs SHA-256: `26879a1ff92e54482912db702bb6701ea3de349b61b9782d76cfa28a57f0d705`
- Body SHA-256: `99b03839164b78c23ced7cc454cdad395a46cb48fbdc849a49b7b9faa55c1a1c`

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
