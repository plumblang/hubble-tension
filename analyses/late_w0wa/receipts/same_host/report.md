# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-258ace5f151c2a714a79cde423cf33b071463de8d4372921d67c74afef75972e`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `2c7dc41617c8000ee38b1390d500638a46abb558a2c746fd979538be97b89754`
- Inputs SHA-256: `b00317929f115ba304ca02b7182bf4de304f1116f5fca1e54d3926e2c64123f1`
- Body SHA-256: `d46425b3932f475843fe6f2fef862127aa6fbdd3d1653cd3e276993647d142da`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=0, candidate_assumptions=4, price=17
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.hubble_companion_same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=7, ontology=2]
