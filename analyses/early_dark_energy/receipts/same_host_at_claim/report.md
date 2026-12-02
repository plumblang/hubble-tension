# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-7274c3c91a1a9380cd78c8fe852dffde9ca24b4c7cb1f8ee3e156cacc16237f1`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `9eb5ba489450718e68f6258e5dab60951ccd36c6f8cd55361ab750a69c89231c`
- Inputs SHA-256: `a7968192b1b5df74f835bba78869d086c21f1d7db527f212e044bf3e4c823541`
- Body SHA-256: `438166a8e5d94b9c78ba4474265124925f979c9d3fc709e17779d3ac7f2bff88`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=0, candidate_assumptions=1, price=14
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.hubble_companion_same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
