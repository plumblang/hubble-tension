# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-714e0343750abae9ada379dc5d718c8bf265a1f5a356bcf5e41f53712d85acbf`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `0bc545676bf4f19e564aaee9e0a23fbff8646ececddec914b88ba1592e98843c`
- Inputs SHA-256: `43299db57f2b083ac4ae6afe53350993bce82e47237817581fdfef2afc69e875`
- Body SHA-256: `cf0744182b08dc4902bdbb4cb4dd89335b3dbc081e19cdcfb560687d8e1fc241`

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

  - std.cosmology.same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=7, ontology=2]
