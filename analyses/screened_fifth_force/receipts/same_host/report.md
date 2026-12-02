# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-ebc7ff1299ac759a36472b4ccf2ce91ae37a1734196a87d41e056940ee7993f8`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `72cf103e1c56e4c1c78239ff41036ee86db3079a41178dfb5c0fb9f421c64f34`
- Inputs SHA-256: `f57568f39db826574cea7e4824f2b8136d334df6890df8c0afa05ae32e2e7ebf`
- Body SHA-256: `cfca73dd10c5b51ce45f6315be267eccc4941901b29d2f26d83115c9f1399e09`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=6, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=12
- Limits Exceeded: limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, delay, little_h

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.hubble_companion_same_host::paired_hosts COMPARED(chi2.hi=231539787415767045798150818429585438013073930952168153345/29489131494388404973037067218102458250732969024624263168 dimensionless (~7.851699))  [assumptions=5, ontology=1]
