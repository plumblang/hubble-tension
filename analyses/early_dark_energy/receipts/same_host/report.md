# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-2355078378908a48b6f759f38a8ba21389d5acf786ed146e0e123ae1df85998f`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `a47d87758eea36d371e6153f5dd2e7f79621f4bfe4dda7cc5855fadb4e499550`
- Inputs SHA-256: `b72039c09b2aa702d9d03176df8a2f387310aad1a9619246ec004871f96149dc`
- Body SHA-256: `03ed58f903afadfe554cc7d5b9be8680f4f2aba679b942caae1f7d0cced91d07`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=1, price=13
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.hubble_companion_same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
