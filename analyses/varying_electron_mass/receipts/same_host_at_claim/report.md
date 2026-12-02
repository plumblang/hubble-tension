# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-20554ba23dc4ec66ee473e6101765e6626730d4b3fa6f1e81b17ed7acd9900fa`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `10682ffa2dabc046325cd1f4ac378eafa794db627392b9f53960988444080acc`
- Inputs SHA-256: `2e5d5f2f6c4008d395df225bbfd3b897a300962366618ac56bafa5cf7c185c19`
- Body SHA-256: `ba501c1cd2942031d097656f81708b68eeeb3b846cbe875956893ccb0e512718`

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

  - std.cosmology.same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
